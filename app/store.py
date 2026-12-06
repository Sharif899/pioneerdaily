"""Quiz attempt store for Pioneer Daily.

One JSON file holds every user's completed quiz days, keyed by
their Pi uid. A day is recorded once: a second submit on the same
day updates that day's score but never counts twice toward the
streak.

The store is a JSON file, written atomically under a file lock,
following the SafeTrade pattern. On Vercel the deployment
filesystem is read only, so the store lives under /tmp (the only
writable directory in a serverless function). Locally it lives
under data/. An explicit PIONEERDAILY_DATA_DIR overrides both.

Streak rule: the streak is the count of consecutive days ending
on the most recent completed day. A streak is alive only while
the most recent completed day is today or yesterday. A missed day
breaks it: the next completed day starts a new streak of 1.
"""

from __future__ import annotations

import fcntl
import json
import os
from contextlib import contextmanager
from datetime import date, timedelta
from pathlib import Path


def _data_dir() -> Path:
    """The directory for the JSON store. An explicit
    PIONEERDAILY_DATA_DIR overrides everything; on Vercel the
    store lives under /tmp; locally under data/."""
    if os.environ.get("PIONEERDAILY_DATA_DIR"):
        return Path(os.environ["PIONEERDAILY_DATA_DIR"])
    if os.environ.get("VERCEL"):
        return Path("/tmp/pioneerdaily")
    return Path(__file__).resolve().parent.parent / "data"


def _attempts_path() -> Path:
    return _data_dir() / "attempts.json"


def _lock_path() -> Path:
    return _data_dir() / "attempts.lock"


@contextmanager
def _locked():
    _data_dir().mkdir(parents=True, exist_ok=True)
    with open(_lock_path(), "w", encoding="utf-8") as fh:
        fcntl.flock(fh, fcntl.LOCK_EX)
        try:
            yield
        finally:
            fcntl.flock(fh, fcntl.LOCK_UN)


def _load() -> dict:
    path = _attempts_path()
    if not path.exists():
        return {}
    return json.loads(path.read_text(encoding="utf-8"))


def _save(data: dict) -> None:
    path = _attempts_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, indent=2), encoding="utf-8")
    os.replace(tmp, path)


def compute_streak(completed: set[date], today: date) -> tuple[int, int]:
    """Streak and total completed days for a set of completed dates.

    Returns ``(streak, total)``. The streak counts consecutive days
    ending on the most recent completed day, and only while that day
    is today or yesterday. A most recent day older than yesterday
    means the streak is broken and the count is 0 until the user
    completes a new day.
    """
    total = len(completed)
    if not completed:
        return 0, 0
    latest = max(completed)
    if latest < today - timedelta(days=1):
        return 0, total
    streak = 0
    day = latest
    while day in completed:
        streak += 1
        day -= timedelta(days=1)
    return streak, total


def _user_dates(record: dict) -> set[date]:
    return {
        date.fromisoformat(day)
        for day in record.get("days", {})
        if day
    }


def record_attempt(
    uid: str,
    username: str,
    lesson_id: str,
    score: int,
    total: int,
    on: date,
) -> dict:
    """Record one completed quiz day and return the streak state.

    A second submit on the same day overwrites that day's score
    but never adds a second day. The returned dict is the same
    shape as :func:`get_streak` returns.
    """
    if not uid or not isinstance(uid, str) or len(uid) > 120:
        raise ValueError("invalid uid")
    with _locked():
        data = _load()
        record = data.get(uid, {"username": username, "days": {}})
        record["username"] = username
        record.setdefault("days", {})[on.isoformat()] = {
            "lesson_id": lesson_id,
            "score": score,
            "total": total,
        }
        data[uid] = record
        _save(data)
        streak, total_days = compute_streak(_user_dates(record), on)
    return {
        "username": username,
        "streak": streak,
        "total_days": total_days,
        "last_completed": max(_user_dates(record)).isoformat(),
    }


def get_streak(uid: str, today: date) -> dict:
    """The streak state for a user, or an empty state when they have
    never completed a quiz day."""
    data = _load()
    record = data.get(uid)
    if not record:
        return {
            "username": "",
            "streak": 0,
            "total_days": 0,
            "last_completed": None,
        }
    dates = _user_dates(record)
    streak, total_days = compute_streak(dates, today)
    return {
        "username": record.get("username", ""),
        "streak": streak,
        "total_days": total_days,
        "last_completed": max(dates).isoformat() if dates else None,
    }
