# Lumi Beauty Studio

Portfolio case 01 for the "ВебПоток — Python Portfolio Pack".

Lumi Beauty Studio is a realistic demo landing page for a boutique beauty studio. The case shows how a practical Python web developer can build a polished service page with a booking form, server-side validation, progressive AJAX feedback, and Telegram admin notifications without adding unnecessary infrastructure.

## Business Problem

A small beauty studio needs a client-ready landing page that explains services, shows prices and trust details, works well on mobile, and lets visitors leave a booking request quickly. The administrator should receive new requests in Telegram and confirm appointments manually.

## What Was Implemented

- Responsive editorial landing page for a premium beauty studio.
- FastAPI application with Jinja2 templates and static CSS/JS assets.
- Booking form with server-side validation and progressive enhancement.
- AJAX submission with inline success/error feedback and normal HTML fallback.
- Telegram notification service using environment variables.
- Smoke and integration-style tests that avoid real external Telegram calls.
- Simple local developer workflow with `Makefile` commands.

## Key Features

- Sticky header, mobile menu, and anchor navigation.
- Hero, services, prices, masters, gallery, reviews, FAQ, booking, and contacts sections.
- Realistic Russian copy and pricing for a beauty studio case.
- Safe configuration through `.env` or shell environment variables.
- No database, auth, or fake production secrets.

## Tech Stack

- Python
- FastAPI
- Jinja2
- Plain CSS
- Vanilla JavaScript
- Telegram Bot API via Python standard library `urllib`
- Pytest

## Screenshots

Recommended screenshot files live under `screenshots/`:

- `screenshots/01-hero-desktop.png`
- `screenshots/02-services-prices.png`
- `screenshots/03-gallery-reviews.png`
- `screenshots/04-booking-form.png`
- `screenshots/05-mobile-home.png`

The screenshot files are captured manually during final portfolio review.

## Local Development

From this case folder:

```bash
python3 -m venv .venv
make install
make test
make run
```

Open `http://127.0.0.1:8000`.

Equivalent direct commands:

```bash
.venv/bin/pip install -r requirements.txt
.venv/bin/python -m pytest -q
.venv/bin/uvicorn app.main:app --reload
```

## Environment Variables

Create a local `.env` from the safe example:

```bash
cp .env.example .env
```

Supported variables:

```text
APP_NAME=Lumi Beauty Studio
TELEGRAM_BOT_TOKEN=
TELEGRAM_CHAT_ID=
```

Real Telegram values must stay local. Do not commit `.env`, bot tokens, chat IDs, screenshots containing secrets, or logs with secret values.

## Telegram Notification Setup

1. Create a Telegram bot with BotFather and copy the bot token into local `.env`.
2. Get the target admin chat ID and set `TELEGRAM_CHAT_ID`.
3. Start the app with `make run`.
4. Submit a valid booking form from `http://127.0.0.1:8000`.
5. Confirm the Telegram chat receives the admin message.

Tests do not send real Telegram messages. The test suite monkeypatches the notifier so no external network call is made.

## Testing

```bash
make test
```

For a fuller local check:

```bash
.venv/bin/python -m compileall app tests
.venv/bin/python -m pytest -q
```

## Deployment Notes

The app is ready for a simple Python hosting target that can run an ASGI app.

Production-style start command:

```bash
uvicorn app.main:app --host 0.0.0.0 --port $PORT
```

Deployment checklist:

- Install dependencies from `requirements.txt`.
- Set `APP_NAME`, `TELEGRAM_BOT_TOKEN`, and `TELEGRAM_CHAT_ID` in the hosting provider environment.
- Keep real secrets out of the repository.
- Serve the app with the production command above.
- Test `GET /` and a valid booking submission after deploy.

## Portfolio Note

This is a realistic demo case for "ВебПоток — Python Portfolio Pack". It is not presented as a real client project; it is built to demonstrate practical web development, clean implementation, form handling, Telegram integration, and portfolio-grade presentation.
