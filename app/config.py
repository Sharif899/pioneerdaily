"""Configuration for Pioneer Daily.

All values come from the environment. No secrets live here.

Pi credentials do NOT belong here. ``PI_VALIDATION_KEY`` is issued
in the Pi Developer Web Console and goes in the server's secret
manager, never in a file. See ``pi.py``. Pioneer Daily takes no
payments and has no app wallet, so there is no PI_NETWORK_API_KEY
and no wallet seed anywhere in this app.
"""

from __future__ import annotations

import os

from dotenv import load_dotenv

# ---------------------------------------------------------------------------
# Egress proxy fix (this VM only).
#
# This machine routes outbound traffic through an egress proxy, and its
# NO_PROXY list contains bracketed IPv6 entries such as ``[::1]``.
# httpx parses NO_PROXY as URL patterns when a client is built, and the
# bracketed entries make that parse fail with
# ``httpx.InvalidURL: Invalid port: ':1]'``.
#
# Fix: drop bracketed entries from NO_PROXY/no_proxy before any httpx
# client is constructed. ``localhost`` and ``127.0.0.1`` stay listed,
# so local traffic still bypasses the proxy. The proxy credentials
# themselves are untouched.
# ---------------------------------------------------------------------------
for _var in ("NO_PROXY", "no_proxy"):
    _value = os.environ.get(_var)
    if _value:
        _kept = [part for part in _value.split(",") if not part.strip().startswith("[")]
        os.environ[_var] = ",".join(_kept)

load_dotenv()


class Settings:
    """Runtime settings, read once at import time."""

    def __init__(self) -> None:
        self.host: str = os.environ.get("HOST", "127.0.0.1")
        self.port: int = int(os.environ.get("PORT", "8000"))
        # Pi domain ownership. The Pi Developer Web Console issues one
        # validation key per app; the app serves it verbatim at
        # /validation-key.txt so Pi can verify the domain. The key
        # lives in the server's secret manager (Vercel env var), never
        # in a file or in git. When unset, the route answers 404.
        self.pi_validation_key: str | None = (
            os.environ.get("PI_VALIDATION_KEY") or None
        )


settings = Settings()
