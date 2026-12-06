# Pioneer Daily

A Pi native daily learning app for Pioneers. One short lesson
plus a quiz of 3 questions every day about Pi: KYC, migration,
wallet, lockups, scams, Mainnet, Pi Browser, mining, Security
Circle, Nodes, Open Network, App Studio. A streak counts
consecutive days you complete the quiz. Lessons are in English,
Yoruba and Nigerian Pidgin. Every fact comes from Pi's official
docs, the same sources PioneerDesk uses.

Pioneer Daily is free. It takes no payments and has no wallet,
so there is no wallet approval cycle. A streak is earned by
learning, never bought.

## How it works

14 lessons, two weeks of daily content, rotating. Day 1 is
lesson 1, day 15 wraps back to lesson 1. The rotation starts on
6 December 2026, set in `app/lessons.py` as `START_DATE`.

Today's lesson is public: anyone can read it without signing
in. The quiz needs a Pi sign in. The server verifies the Pi
access token against the Pi Platform API before it scores the
quiz, so nobody can answer for someone else or pad another
user's streak. A second submit on the same day updates that
day's score but never counts twice toward the streak.

## API

| Route | What it does |
| --- | --- |
| `GET /health` | Liveness, lesson count, Pi status |
| `GET /lesson/today?lang=en` | Today's lesson. `lang` is `en`, `yo` or `pcm`. Unknown falls back to English. Answers are never sent. |
| `POST /quiz/submit` | Body: `lesson_id`, `answers` (3 indexes), `lang`, `access_token`. Scores the quiz and records the day. |
| `GET /streak` | The signed in user's streak and total days. Token from the `Authorization: Bearer` header or the `access_token` query param. |
| `GET /pi/status` | Honest Pi integration state |
| `POST /pi/verify` | Confirm a Pi sign in with the Pi Platform API |
| `GET /validation-key.txt` | The Pi domain ownership key, from `PI_VALIDATION_KEY`. 404 when unset. |
| `GET /privacy`, `GET /terms` | Plain language policy pages |

Quiz attempts live in one JSON file, `data/attempts.json`
locally, `/tmp/pioneerdaily/attempts.json` on Vercel, or wherever
`PIONEERDAILY_DATA_DIR` points. Writes are atomic (temp file
plus rename) under a file lock, the SafeTrade pattern.

## Run it

```sh
python -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python -m pytest tests/ -q
.venv/bin/uvicorn app.main:app --host 127.0.0.1 --port 8000
```

## Tests

```sh
.venv/bin/python -m pytest tests/ -q
```

Tests cover the lesson rotation (same day gives the same lesson,
next day gives the next lesson, day 15 wraps to lesson 1), quiz
scoring (3 of 3, 1 of 3, 0 of 3), streak logic (consecutive days
increment, a missed day resets to 1, the same day twice does not
double count), auth rejection without a token, and the
validation key route. The live Pi Platform API is never called
in tests: the token check is mocked.

## Deploy

Not deployed yet. Deployment is the usual PioneerDesk route:
push to GitHub, connect the repo to Vercel, set `PI_VALIDATION_KEY`
in Vercel (Production, Secret) once the Pi Developer Web Console
issues one. Register the app in the console first (Staging on
Testnet, then Production on Mainnet for listing). The app has no
wallet, so there is no wallet step at all.

## Security

Same middleware as PioneerDesk: HTTPS with HSTS, a strict CSP
(`connect-src` includes `socialchain.app`, `script-src` includes
the Pi SDK at `sdk.minepi.com`, `frame-ancestors` allows only
this app, `*.pinet.com` and `*.minepi.com`), `X-Content-Type-Options:
nosniff` and `Referrer-Policy: strict-origin-when-cross-origin`.
No `X-Frame-Options`: it would block the Pi Sandbox iframe. The
frontend escapes all user content. The access token lives only
in page memory, never in storage, never logged.
