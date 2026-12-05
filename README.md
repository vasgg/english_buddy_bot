# Telegram-bot for learning english.

[![CI](https://github.com/vasgg/english_buddy_bot/actions/workflows/python-app.yml/badge.svg)](https://github.com/vasgg/english_buddy_bot/actions?query=branch%3Amain++)
-----

## Development

This project uses `uv` for dependency management.
Python version: `3.13` (see `.python-version`).

### Infrastructure
Postgres and Redis are expected to be provided by external infrastructure (separate compose).
This repository does **not** include a local `compose.yml`.

### Required environment variables
Set these in `.env` (see `.env.example`):
- `DATABASE_URL` (Postgres, asyncpg)
- `REDIS_URL`
- `TASKIQ_REDIS_URL`
- `BOT_TOKEN`
- `ADMIN`, `SUB_ADMINS`, `TEACHERS`
- `MEDIA_CHAT_ID`
- `TOP_BAD_SLIDES_COUNT`
- `STAGE`
- Optional: `SENTRY_AIOGRAM_DSN`, `SENTRY_FASTAPI_DSN`
- Optional (webapp runtime): `WEBAPP_HOST`, `WEBAPP_PORT`, `WEBAPP_WORKERS`, `WEBAPP_LOG_LEVEL`, `WEBAPP_RELOAD`

Example:
```
DATABASE_URL=postgresql+asyncpg://user:pass@127.0.0.1:5432/english_buddy_bot
REDIS_URL=redis://:redis_pass@127.0.0.1:6379/1
TASKIQ_REDIS_URL=redis://:redis_pass@127.0.0.1:6379/2
STAGE=dev
WEBAPP_HOST=0.0.0.0
WEBAPP_PORT=8000
```

### Setup & checks
- Install dependencies: `uv sync --all-groups`
- Run tests (PostgreSQL only): `TEST_DATABASE_URL=postgresql+asyncpg://... uv run pytest`
- Lint: `uv run ruff check .`
- Format check: `uv run ruff format --check .`
- Typecheck (informational): `uv run ty check src`

### Database migrations
- Run migrations: `DATABASE_URL=... uv run alembic upgrade head`
- Create new migration: `DATABASE_URL=... uv run alembic revision --autogenerate -m "message"`

### Sentry

Sentry runs only in production when the corresponding bot/webapp DSN is set.
SDK 3 reports error logs as issues and INFO+ logs as breadcrumbs; the separate
Sentry Logs stream remains disabled. Data collection explicitly retains the
SDK 2 privacy policy, including scrubbing sensitive local variables.

Tracing stays at 100%. Profiles are collected while traces are active via
`profile_session_sample_rate=1.0` and `profile_lifecycle="trace"`.
SDK 3 streams individual spans and uses continuous profiles instead of the old
transaction/profile format; searches based on old span operation names may need
updating. See the [SDK migration guide](https://docs.sentry.io/platforms/python/migration/2.x-to-3.x/).

Offline reporting checks (no database or Sentry connection required):
`uv run python -m unittest discover -s tests -p test_sentry_config.py -v`.

### Run
- Run bot (polling): `uv run bot-run` (requires Redis)
- Run webapp (directly on VPS): `uv run webapp-run`

### Background Workers (Taskiq)
This project uses Taskiq for background jobs (notifications, daily routine).
Make sure you run **both** worker and scheduler in production.

Run worker (start with 1 process, increase later if needed):
```bash
uv run --env-file .env worker-run --workers 1
```

Run scheduler:
```bash
uv run --env-file .env scheduler-run --skip-first-run
```
