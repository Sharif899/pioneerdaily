"""Pioneer Daily: a Pi-native daily learning app for Pioneers.

One short lesson plus a quiz of 3 questions every day about Pi
(KYC, migration, wallet, lockups, scams, Mainnet, Pi Browser,
mining, Security Circle, Nodes, Open Network, App Studio). A
streak counts consecutive days a user completes the quiz. Lessons
are in English, Yoruba and Nigerian Pidgin. Every fact comes from
Pi's official docs, the same sources PioneerDesk uses.

No payments and no wallet anywhere in this app. It is free. A
streak is earned by learning, never bought.

Pi Authentication is wired up: the frontend loads the Pi JS SDK
and calls Pi.authenticate, and the server verifies the access
token at POST /pi/verify and at POST /quiz/submit. Reading
today's lesson needs no sign-in. Submitting a quiz and reading
a streak need a verified Pi sign-in, so nobody can answer for
someone else or pad another user's streak.

Run:  uvicorn app.main:app --host 127.0.0.1 --port 8000
"""

from __future__ import annotations

import asyncio
import logging
from datetime import date
from pathlib import Path

from fastapi import FastAPI, Header
from fastapi.responses import HTMLResponse, JSONResponse, PlainTextResponse
from fastapi.staticfiles import StaticFiles

from .config import settings
from .lessons import LANGS, LESSONS, lesson_for_date, score_answers
from .pi import PI_STATUS, PiVerifyError, verify_pi_login
from .schemas import (
    LessonResponse,
    PiStatusResponse,
    PiVerifyRequest,
    PiVerifyResponse,
    QuizSubmitRequest,
    QuizSubmitResponse,
    StreakResponse,
)
from .store import get_streak, record_attempt

logger = logging.getLogger("pioneerdaily")

app = FastAPI(
    title="Pioneer Daily",
    description=(
        "A Pi-native daily learning app for Pioneers. One short "
        "lesson plus a quiz of 3 questions every day about Pi, in "
        "English, Yoruba and Nigerian Pidgin. Free, no payments, "
        "no wallet. Never asks for a passphrase."
    ),
    version="0.1.0",
    # FastAPI 0.165's native telemetry is on by default and crashes
    # every request in this environment (its get_logger call does not
    # match the installed OpenTelemetry API). The service has no use
    # for it, so it is off.
    telemetry={"tracing": False, "metrics": False, "logs": False},
)


# ---------------------------------------------------------------------------
# Sandbox-ready headers (Pi Sandbox embeds the app in an iframe).
#
# Do NOT send X-Frame-Options: it would block the Pi Sandbox iframe.
# frame-ancestors allows only this app, PiNet and minepi.com.
# connect-src allows this app plus socialchain.app (Pi SDK calls)
# and api.minepi.com (the Pi Platform API, used only server-side).
# script-src allows the official Pi JS SDK at sdk.minepi.com.
# No wildcards anywhere except the documented *.pinet.com / *.minepi.com
# subdomains.
# ---------------------------------------------------------------------------
CSP = (
    "default-src 'self'; "
    "frame-ancestors 'self' https://*.pinet.com https://*.minepi.com; "
    "connect-src 'self' https://socialchain.app https://api.minepi.com; "
    "script-src 'self' https://sdk.minepi.com; "
    "style-src 'self'; img-src 'self'; "
    "base-uri 'self'; form-action 'self'"
)


def _clean_path(path: str) -> str:
    """Strip Vercel's rewrite prefix from a scope path.

    Vercel invokes the function with the rewritten path (the rewrite
    destination /api/index, or that plus the original path), not the
    browser's original path. Without this the router 404s every
    route, so the prefix is stripped here, inside the app itself,
    where it runs no matter how the function entrypoint is invoked.
    """
    for prefix in ("/api/index.py", "/api/index", "/api"):
        if path == prefix:
            return "/"
        if path.startswith(prefix + "/"):
            return path[len(prefix):]
    return path


class _SandboxMiddleware:
    """Clean Vercel's rewritten path, then apply Sandbox headers."""

    def __init__(self, wrapped_app):  # type: ignore[no-untyped-def]
        self.wrapped_app = wrapped_app

    async def __call__(self, scope, receive, send):  # type: ignore[no-untyped-def]
        if scope["type"] == "http":
            raw_path = scope.get("path", "/")
            scope["path"] = _clean_path(raw_path)
            scope["root_path"] = ""

        async def send_with_csp(message):  # type: ignore[no-untyped-def]
            if message["type"] == "http.response.start":
                kept = [
                    (name, value)
                    for name, value in message.get("headers", [])
                    if name.lower() != b"x-frame-options"
                ]
                kept.append(
                    (b"content-security-policy", CSP.encode("latin-1"))
                )
                # Hardening headers. nosniff stops browsers guessing a
                # response's type (MIME sniffing). The referrer policy
                # sends only the origin, never the full URL, to other
                # sites. X-Frame-Options stays stripped on purpose: it
                # would block the Pi Sandbox iframe; CSP frame-ancestors
                # already controls framing.
                kept.append((b"x-content-type-options", b"nosniff"))
                kept.append(
                    (b"referrer-policy", b"strict-origin-when-cross-origin")
                )
                message["headers"] = kept
            await send(message)

        await self.wrapped_app(scope, receive, send_with_csp)


app.add_middleware(_SandboxMiddleware)


_STATIC_DIR = Path(__file__).resolve().parent / "static"
app.mount("/static", StaticFiles(directory=str(_STATIC_DIR)), name="static")


def _today() -> date:
    """Today's date. One small function so tests can pin the date."""
    return date.today()


def _bearer_token(authorization: str | None, query_token: str | None) -> str | None:
    """The Pi access token from a Bearer header or a query param."""
    if authorization and authorization.startswith("Bearer "):
        token = authorization[7:].strip()
        if token:
            return token
    return query_token or None


@app.get("/", response_class=HTMLResponse)
async def index() -> HTMLResponse:
    """The daily lesson page."""
    return HTMLResponse((_STATIC_DIR / "index.html").read_text(encoding="utf-8"))


@app.get("/privacy", response_class=HTMLResponse)
async def privacy() -> HTMLResponse:
    """The privacy policy page."""
    return HTMLResponse((_STATIC_DIR / "privacy.html").read_text(encoding="utf-8"))


@app.get("/terms", response_class=HTMLResponse)
async def terms() -> HTMLResponse:
    """The terms of service page."""
    return HTMLResponse((_STATIC_DIR / "terms.html").read_text(encoding="utf-8"))


@app.get("/validation-key.txt", response_class=PlainTextResponse)
async def validation_key() -> PlainTextResponse:
    """Serve the Pi domain-ownership validation key verbatim.

    The Pi Developer Web Console issues one key per app; Pi checks
    it at this exact path to verify the app owns its domain. The
    key comes from the PI_VALIDATION_KEY env var, never from a file
    or git. Without a key set, this is a plain 404.
    """
    key = settings.pi_validation_key
    if not key:
        return PlainTextResponse("not found", status_code=404)
    return PlainTextResponse(key)


@app.get("/health")
async def health() -> dict:
    """Liveness only."""
    return {
        "service": "pioneerdaily",
        "status": "ok",
        "lessons": len(LESSONS),
        "languages": list(LANGS),
        "pi_auth": PI_STATUS["pi_auth"],
        "pi_payments": PI_STATUS["pi_payments"],
    }


@app.get("/lesson/today", response_model=LessonResponse)
async def lesson_today(lang: str = "en") -> LessonResponse:
    """Today's lesson, in the requested language.

    No sign-in needed: anyone can read today's lesson. An unknown
    language falls back to English. The answers are never sent:
    the server scores the quiz after a submit.
    """
    return LessonResponse(**lesson_for_date(_today(), lang))


@app.post("/quiz/submit", response_model=QuizSubmitResponse)
async def quiz_submit(payload: QuizSubmitRequest) -> QuizSubmitResponse | JSONResponse:
    """Score a submitted quiz and record the day toward the streak.

    The access token is verified server side first: a bad token
    gets 401 and nothing is recorded. An unknown lesson id gets
    404, a bad language or a wrong answer count gets 422. A second
    submit on the same day updates that day's score but never
    counts twice toward the streak.
    """
    try:
        verified = await asyncio.to_thread(
            verify_pi_login, payload.access_token
        )
    except PiVerifyError as exc:
        logger.warning("Pi token verification failed: %s", exc.message)
        return JSONResponse(
            status_code=exc.status,
            content={"error": "pi_verify_failed", "detail": exc.message},
        )
    try:
        result = score_answers(payload.lesson_id, payload.lang, payload.answers)
    except KeyError:
        return JSONResponse(
            status_code=404,
            content={"error": "unknown_lesson", "detail": "No such lesson."},
        )
    except ValueError as exc:
        return JSONResponse(
            status_code=422,
            content={"error": "bad_quiz", "detail": str(exc)},
        )
    state = record_attempt(
        verified["uid"],
        verified["username"],
        payload.lesson_id,
        result["score"],
        result["total"],
        _today(),
    )
    return QuizSubmitResponse(
        lesson_id=payload.lesson_id,
        score=result["score"],
        total=result["total"],
        correct=result["correct"],
        streak=state["streak"],
        total_days=state["total_days"],
    )


@app.get("/streak", response_model=StreakResponse)
async def streak(
    authorization: str | None = Header(default=None),
    access_token: str | None = None,
) -> StreakResponse | JSONResponse:
    """The signed-in user's current streak and total completed days.

    The access token comes from the Authorization Bearer header or
    the access_token query param, and is verified server side. No
    token, or a bad token, gets 401.
    """
    token = _bearer_token(authorization, access_token)
    if not token:
        return JSONResponse(
            status_code=401,
            content={
                "error": "pi_verify_failed",
                "detail": "Sign in with Pi first.",
            },
        )
    try:
        verified = await asyncio.to_thread(verify_pi_login, token)
    except PiVerifyError as exc:
        logger.warning("Pi token verification failed: %s", exc.message)
        return JSONResponse(
            status_code=exc.status,
            content={"error": "pi_verify_failed", "detail": exc.message},
        )
    state = get_streak(verified["uid"], _today())
    return StreakResponse(
        username=verified["username"],
        streak=state["streak"],
        total_days=state["total_days"],
        last_completed=state["last_completed"],
    )


@app.get("/pi/status", response_model=PiStatusResponse)
async def pi_status() -> PiStatusResponse:
    """Honest Pi integration state."""
    return PiStatusResponse(**PI_STATUS)


@app.post("/pi/verify", response_model=PiVerifyResponse)
async def pi_verify(payload: PiVerifyRequest) -> PiVerifyResponse | JSONResponse:
    """Confirm a Pi sign-in with the Pi Platform API.

    The frontend sends the access token from Pi.authenticate. The
    token is checked against GET /v2/me and never stored. A bad
    token gets 401; an unreachable Platform API gets 502. The
    username returned is the one Pi itself confirmed, never a
    client-supplied name. The blocking Platform API call runs in a
    thread so a slow Pi service never stalls the other endpoints.
    """
    try:
        verified = await asyncio.to_thread(
            verify_pi_login, payload.access_token
        )
    except PiVerifyError as exc:
        logger.warning("Pi token verification failed: %s", exc.message)
        return JSONResponse(
            status_code=exc.status,
            content={"error": "pi_verify_failed", "detail": exc.message},
        )
    return PiVerifyResponse(**verified)


if __name__ == "__main__":  # pragma: no cover - manual run helper
    import uvicorn

    uvicorn.run("app.main:app", host=settings.host, port=settings.port)
