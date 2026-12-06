"""Tests for the Pioneer Daily API, streak store and security headers.

The live Pi Platform API is never called here: the token check is
mocked, so a good token verifies and a bad token gets 401.
"""

from datetime import date

import pytest
from fastapi.testclient import TestClient

import app.store as store
from app.main import app
from app.pi import PiVerifyError

client = TestClient(app)

GOOD_TOKEN = "good-token"
BAD_TOKEN = "bad-token"


@pytest.fixture(autouse=True)
def _isolate_store(tmp_path, monkeypatch):
    """Every test gets a fresh, empty attempt store."""
    monkeypatch.setattr(store, "_data_dir", lambda: tmp_path)
    yield


@pytest.fixture(autouse=True)
def _mock_pi_verify(monkeypatch):
    """A good token verifies as one fixed user; anything else is 401."""

    def fake_verify(access_token: str) -> dict:
        if access_token == GOOD_TOKEN:
            return {"uid": "uid-test-pioneer", "username": "testpioneer"}
        raise PiVerifyError("This Pi sign-in could not be confirmed.", status=401)

    monkeypatch.setattr("app.main.verify_pi_login", fake_verify)
    yield


@pytest.fixture()
def _pin_today(monkeypatch):
    """Pin 'today' to a date; returns a setter for moving the date."""

    def _set(day: date) -> None:
        monkeypatch.setattr("app.main._today", lambda: day)

    _set(date(2026, 12, 6))
    return _set


# ---------------------------------------------------------------------------
# Health, pages, headers
# ---------------------------------------------------------------------------


def test_health() -> None:
    reply = client.get("/health")
    assert reply.status_code == 200
    body = reply.json()
    assert body["service"] == "pioneerdaily"
    assert body["status"] == "ok"
    assert body["lessons"] == 14
    assert body["languages"] == ["en", "yo", "pcm"]
    assert body["pi_payments"] == "not_configured"


def test_home_page_loads() -> None:
    reply = client.get("/")
    assert reply.status_code == 200
    assert "Pioneer Daily" in reply.text
    assert "sdk.minepi.com/pi-sdk.js" in reply.text


def test_security_headers_present() -> None:
    reply = client.get("/health")
    csp = reply.headers["content-security-policy"]
    assert "default-src 'self'" in csp
    assert "https://socialchain.app" in csp
    assert "https://sdk.minepi.com" in csp
    assert "frame-ancestors 'self' https://*.pinet.com https://*.minepi.com" in csp
    assert "x-frame-options" not in reply.headers
    assert reply.headers["x-content-type-options"] == "nosniff"
    assert (
        reply.headers["referrer-policy"]
        == "strict-origin-when-cross-origin"
    )


def test_privacy_and_terms_pages() -> None:
    for path in ("/privacy", "/terms"):
        reply = client.get(path)
        assert reply.status_code == 200
        assert "Pioneer Daily" in reply.text


def test_pi_status() -> None:
    reply = client.get("/pi/status")
    assert reply.status_code == 200
    assert reply.json()["pi_auth"] == "sdk_integrated"
    assert reply.json()["pi_payments"] == "not_configured"


# ---------------------------------------------------------------------------
# Validation key route
# ---------------------------------------------------------------------------


def test_validation_key_missing_is_404(monkeypatch) -> None:
    monkeypatch.setattr("app.main.settings.pi_validation_key", None)
    reply = client.get("/validation-key.txt")
    assert reply.status_code == 404


def test_validation_key_set_is_served_verbatim(monkeypatch) -> None:
    monkeypatch.setattr("app.main.settings.pi_validation_key", "test-key-123")
    reply = client.get("/validation-key.txt")
    assert reply.status_code == 200
    assert reply.text == "test-key-123"
    assert reply.headers["content-type"].startswith("text/plain")


# ---------------------------------------------------------------------------
# Today's lesson
# ---------------------------------------------------------------------------


def test_lesson_today_default_english(_pin_today) -> None:
    reply = client.get("/lesson/today")
    assert reply.status_code == 200
    body = reply.json()
    assert body["id"] == "kyc-basics"
    assert body["lang"] == "en"
    assert body["day"] == 1
    assert len(body["questions"]) == 3
    assert "answer" not in body["questions"][0]


def test_lesson_today_yoruba_and_pidgin(_pin_today) -> None:
    for lang in ("yo", "pcm"):
        reply = client.get(f"/lesson/today?lang={lang}")
        assert reply.status_code == 200
        assert reply.json()["lang"] == lang


def test_lesson_today_unknown_lang_falls_back(_pin_today) -> None:
    reply = client.get("/lesson/today?lang=xx")
    assert reply.status_code == 200
    assert reply.json()["lang"] == "en"


# ---------------------------------------------------------------------------
# Pi verify
# ---------------------------------------------------------------------------


def test_pi_verify_good_token() -> None:
    reply = client.post("/pi/verify", json={"access_token": GOOD_TOKEN})
    assert reply.status_code == 200
    assert reply.json() == {
        "uid": "uid-test-pioneer",
        "username": "testpioneer",
        "verified": True,
    }


def test_pi_verify_bad_token_is_401() -> None:
    reply = client.post("/pi/verify", json={"access_token": BAD_TOKEN})
    assert reply.status_code == 401


# ---------------------------------------------------------------------------
# Quiz submit: scoring and auth
# ---------------------------------------------------------------------------


def _submit(answers, token=GOOD_TOKEN, lesson_id="kyc-basics", lang="en"):
    body = {
        "lesson_id": lesson_id,
        "answers": answers,
        "lang": lang,
    }
    if token is not None:
        body["access_token"] = token
    return client.post("/quiz/submit", json=body)


def test_quiz_submit_scores_3_of_3(_pin_today) -> None:
    reply = _submit([0, 1, 2])
    assert reply.status_code == 200
    body = reply.json()
    assert body["score"] == 3
    assert body["total"] == 3
    assert body["correct"] == [True, True, True]
    assert body["streak"] == 1
    assert body["total_days"] == 1


def test_quiz_submit_scores_1_of_3(_pin_today) -> None:
    reply = _submit([0, 0, 0])
    assert reply.status_code == 200
    assert reply.json()["score"] == 1
    assert reply.json()["correct"] == [True, False, False]


def test_quiz_submit_scores_0_of_3(_pin_today) -> None:
    reply = _submit([1, 0, 0])
    assert reply.status_code == 200
    assert reply.json()["score"] == 0
    assert reply.json()["correct"] == [False, False, False]


def test_quiz_submit_bad_token_is_401(_pin_today) -> None:
    reply = _submit([0, 1, 2], token=BAD_TOKEN)
    assert reply.status_code == 401


def test_quiz_submit_missing_token_is_422(_pin_today) -> None:
    reply = _submit([0, 1, 2], token=None)
    assert reply.status_code == 422


def test_quiz_submit_unknown_lesson_is_404(_pin_today) -> None:
    reply = _submit([0, 1, 2], lesson_id="no-such-lesson")
    assert reply.status_code == 404


def test_quiz_submit_wrong_answer_count_is_422(_pin_today) -> None:
    reply = client.post(
        "/quiz/submit",
        json={
            "lesson_id": "kyc-basics",
            "answers": [0, 1],
            "lang": "en",
            "access_token": GOOD_TOKEN,
        },
    )
    assert reply.status_code == 422


# ---------------------------------------------------------------------------
# Streak
# ---------------------------------------------------------------------------


def test_streak_empty_for_new_user(_pin_today) -> None:
    reply = client.get(
        "/streak", headers={"Authorization": f"Bearer {GOOD_TOKEN}"}
    )
    assert reply.status_code == 200
    body = reply.json()
    assert body["username"] == "testpioneer"
    assert body["streak"] == 0
    assert body["total_days"] == 0
    assert body["last_completed"] is None


def test_streak_needs_a_token(_pin_today) -> None:
    assert client.get("/streak").status_code == 401


def test_streak_bad_token_is_401(_pin_today) -> None:
    reply = client.get(
        "/streak", headers={"Authorization": f"Bearer {BAD_TOKEN}"}
    )
    assert reply.status_code == 401


def test_streak_consecutive_days_increment(_pin_today) -> None:
    assert _submit([0, 1, 2]).json()["streak"] == 1
    _pin_today(date(2026, 12, 7))
    assert _submit([0, 1, 2], lesson_id="migration").json()["streak"] == 2
    _pin_today(date(2026, 12, 8))
    assert _submit([0, 1, 2], lesson_id="wallet-passphrase").json()["streak"] == 3
    reply = client.get(
        "/streak", headers={"Authorization": f"Bearer {GOOD_TOKEN}"}
    )
    assert reply.json()["streak"] == 3
    assert reply.json()["total_days"] == 3
    assert reply.json()["last_completed"] == "2026-12-08"


def test_streak_missed_day_resets_to_1(_pin_today) -> None:
    assert _submit([0, 1, 2]).json()["streak"] == 1
    _pin_today(date(2026, 12, 7))
    assert _submit([0, 1, 2], lesson_id="migration").json()["streak"] == 2
    # Skip 8 December entirely, come back on 9 December.
    _pin_today(date(2026, 12, 9))
    body = _submit([0, 1, 2], lesson_id="lockups").json()
    assert body["streak"] == 1
    assert body["total_days"] == 3


def test_streak_same_day_twice_does_not_double_count(_pin_today) -> None:
    first = _submit([0, 1, 2]).json()
    assert first["streak"] == 1
    assert first["total_days"] == 1
    second = _submit([1, 0, 0]).json()
    assert second["score"] == 0  # latest score wins for the day
    assert second["streak"] == 1
    assert second["total_days"] == 1
    reply = client.get(
        "/streak", headers={"Authorization": f"Bearer {GOOD_TOKEN}"}
    )
    assert reply.json()["total_days"] == 1


def test_streak_via_query_param_token(_pin_today) -> None:
    _submit([0, 1, 2])
    reply = client.get(f"/streak?access_token={GOOD_TOKEN}")
    assert reply.status_code == 200
    assert reply.json()["streak"] == 1


# ---------------------------------------------------------------------------
# Store unit tests: streak maths
# ---------------------------------------------------------------------------


def test_compute_streak() -> None:
    from app.store import compute_streak

    assert compute_streak(set(), date(2026, 12, 6)) == (0, 0)
    assert compute_streak({date(2026, 12, 6)}, date(2026, 12, 6)) == (1, 1)
    # Last day was yesterday: streak still alive.
    assert compute_streak({date(2026, 12, 6)}, date(2026, 12, 7)) == (1, 1)
    # Last day was two days ago: streak broken.
    assert compute_streak({date(2026, 12, 6)}, date(2026, 12, 8)) == (0, 1)
    # A gap in the middle: only the run ending on the latest day counts.
    days = {date(2026, 12, 6), date(2026, 12, 7), date(2026, 12, 9)}
    assert compute_streak(days, date(2026, 12, 9)) == (1, 3)
    days = {
        date(2026, 12, 6),
        date(2026, 12, 7),
        date(2026, 12, 8),
        date(2026, 12, 9),
    }
    assert compute_streak(days, date(2026, 12, 9)) == (4, 4)
