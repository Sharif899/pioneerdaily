"""Pi integration: sign-in only. Pioneer Daily takes no payments.

Pi Authentication works like this (per the official Pi docs):

1. The frontend loads the Pi JS SDK from
   https://sdk.minepi.com/pi-sdk.js and calls
   ``Pi.init({ version: "2.0", sandbox: true })`` in sandbox mode
   for a Staging app, ``sandbox: false`` for a Production app.
   The SDK is not injected by Pi Browser; the script tag must be
   on the page.
2. The frontend calls ``Pi.authenticate(["username"],
   onIncompletePaymentFound)``. Only the username scope is asked
   for: this app takes no payments and has no wallet, so it never
   asks for the payments scope. The result carries an access token
   and a user object. The user object is for presentation ONLY: a
   malicious client can tamper with it.
3. The frontend sends the access token to POST /pi/verify here.
   This module calls the Pi Platform API ``GET /v2/me`` with the
   token as a Bearer token. The Platform API is the source of
   truth: only a username it returns counts as verified.
4. Pi Authentication ONLY: email and third-party logins are
   prohibited by the Mainnet Listing Requirements.

Pi Payments do not exist in this app. There is no app wallet, no
PI_NETWORK_API_KEY and no wallet seed, and none will ever be
added: lessons and quizzes are free, and a streak is earned by
learning, never bought.
"""

from __future__ import annotations

import httpx

PI_API_BASE = "https://api.minepi.com/v2"

# App facts. The app is not registered in the Pi Developer Web
# Console yet; registration is a later step, done in the console,
# and these values are filled in then. Until then the SDK runs in
# sandbox mode and sign-in is verified against the Platform API
# exactly as below.
PI_APP_ID: str | None = None
PI_NETWORK = "Staging"
PI_STATUS = {
    "pi_auth": "sdk_integrated",
    "pi_payments": "not_configured",
    "reason": (
        "Pioneer Daily is not registered in the Pi Developer Web "
        "Console yet. Pi sign-in is integrated in the frontend (Pi "
        "SDK, sandbox mode) and the server verifies the access "
        "token at POST /pi/verify. The app takes no payments and "
        "has no wallet, by design."
    ),
    "next_steps": [
        "Register the app in the Pi Developer Web Console.",
        "Set the Development URL and test sign-in in the Pi Sandbox.",
        "Create a Production app when the app is ready to list.",
    ],
}


class PiVerifyError(Exception):
    """The Platform API could not confirm the access token."""

    def __init__(self, message: str, *, status: int = 502) -> None:
        super().__init__(message)
        self.message = message
        self.status = status


def verify_pi_login(access_token: str) -> dict:
    """Verify a Pi Login access token against the Platform API.

    Calls ``GET /v2/me`` with the token as a Bearer token and
    returns ``{"uid": ..., "username": ...}``. Raises PiVerifyError
    when the token is invalid (401), the Platform API cannot be
    reached, or it answers with anything unexpected. The token
    itself is never logged or stored.
    """
    try:
        reply = httpx.get(
            f"{PI_API_BASE}/me",
            headers={"Authorization": f"Bearer {access_token}"},
            timeout=15,
        )
    except httpx.HTTPError as exc:
        raise PiVerifyError(
            "The Pi Platform API could not be reached. Sign-in could "
            "not be confirmed; please try again.",
            status=502,
        ) from exc
    if reply.status_code == 401:
        raise PiVerifyError(
            "This Pi sign-in could not be confirmed. Please sign in "
            "again.",
            status=401,
        )
    if reply.status_code != 200:
        raise PiVerifyError(
            "The Pi Platform API answered unexpectedly. Sign-in could "
            "not be confirmed; please try again.",
            status=502,
        )
    try:
        body = reply.json()
    except ValueError as exc:
        raise PiVerifyError(
            "The Pi Platform API answered unexpectedly. Sign-in could "
            "not be confirmed; please try again.",
            status=502,
        ) from exc
    username = body.get("username")
    uid = body.get("uid")
    if not username or not uid:
        raise PiVerifyError(
            "The Pi Platform API did not return a username. Sign-in "
            "could not be confirmed; please try again.",
            status=502,
        )
    return {"uid": uid, "username": username}
