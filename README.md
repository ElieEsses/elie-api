# Elie's APIs

My central FastAPI backend for personal projects. A growing collection of APIs, shared infrastructure, and integrations.

## Projects

- **Digital Library** — Book management, reading progress, notes, and NFC integration.
- **Water Reminders** — Automated SMS reminders using Textbelt.

Built with Python, FastAPI, Pydantic, SQLAlchemy, Alembic, and PostgreSQL.

## How to Run
### Prerequisites

- Python 3.13+
- [uv](https://docs.astral.sh/uv/getting-started/installation/)
- [just](https://github.com/casey/just)

### Getting Started

Install dependencies:

```bash
uv sync --locked
```

Create a local environment file:

```bash
cp .env.example .env
```

Fill in the required credentials and configuration values.
See `.env.example` for descriptions of each variable.

Start the API:

```bash
just run
```

Swagger documentation is available at [localhost:8000/docs](http://localhost:8000/docs).

## Database

The project uses PostgreSQL hosted on Railway, with SQLAlchemy as its ORM.

Set `DB_CONNECTION_STRING` in the environment where FastAPI runs:

| Environment | Connection |
| --- | --- |
| Deployed API | In Railway, set `DB_CONNECTION_STRING` to `elie-db`’s private `DATABASE_URL`. |
| Local development | In your local `.env`, set `DB_CONNECTION_STRING` to `elie-db`’s `DATABASE_PUBLIC_URL`. |

Both connection strings should start with `postgresql+psycopg://`.

Database connection and sessions are in `app/shared/database.py`.

Project models are defined in `app/projects/<project>/db_models.py`, and authentication models live in `app/auth/db_models.py`

### Database Migrations

Alembic manages database migrations. Migration scripts are stored in `alembic/versions/`.

When modifying database models:

1. Update the relevant SQLAlchemy models.

2. Make sure models are imported into `alembic/env.py`.

3. Run `just alembic-check` to identify schema differences.

4. Run `just alembic-revision "<description of change">` to generate a migration.

5. Review generated migration file.

6. Run `just alembic-upgrade` to apply migration.

7. Run `just alembic-check` to verify.

Standard Alembic commands can also be executed using `uv run alembic <command>`.

## Authentication

The API uses PostgreSQL-backed sessions.

- Passwords are hashed with Argon2id.
- On login, the API sets an `HttpOnly` cookie containing a random session token. Sessions expire 30 days after login. PostgreSQL stores the token’s hash.
- Protected endpoints accept the session cookie or an `Authorization: Bearer <token>` header.
- Logout deletes the current session from PostgreSQL and clears the cookie.
- Registration is disabled by default and controlled by `REGISTRATION_ENABLED`.
- Login and registration are rate limited using SlowAPI.
- Internal service endpoints use the `X-Internal-API-Key` header.

| Method | Endpoint | Description |
|---|---|---|
| POST | `/auth/register` | Register a new user when registration is enabled |
| POST | `/auth/login` | Verify credentials and start a session |
| POST | `/auth/logout` | End the current browser session |
| GET | `/auth/me` | Retrieve the authenticated user’s information |

Authentication code lives in `app/auth/`. PostgreSQL stores user accounts in `users` and sessions in `auth_sessions`.

## Development Commands

Commands are defined in the `justfile`.

| Command | Description |
|---|---|
| `just run` | Start the development server |
| `just deploy "message"` | Regenerate environment template, lint, commit, push, and deploy |
| `just lint` | Run Ruff linter with automatic fixes |
| `just format` | Format code with Ruff |
| `just check` | Run Ruff formatter and check with automatic fixes |
| `just token` | Get an API access token |
| `just env-example` | Duplicate .env file as .env.example without secrets |
| `just key` | Generate a secure API key |
| `just tunnel` | Start a Cloudflare tunnel |
| `just alembic-check` | Run Alembic checks to compare Python models with ground-truth Postgres |
| `just alembic-migration` | Generate Alembic migration file with optional message |
| `just alembic-upgrade` | Apply pending database migrations |

Run `just --list` to see all commands.

## Project Structure

```text
app/
├── main.py
├── config.py
├── shared/
│   ├── database.py
│   ├── logging.py
│   └── rate_limit.py
├── auth/
│   ├── services/
│   ├── db_models.py
│   ├── dependencies.py
│   ├── repository.py
│   ├── router.py
│   └── schemas.py
└── projects/
    ├── library/
    │   ├── repositories/
    │   ├── services/
    │   ├── db_models.py
    │   ├── router.py
    │   └── schemas.py
    └── water/
        ├── services/
        ├── router.py
        └── schemas.py
```

Each project contains its own API routes, models, and business logic. Shared infrastructure lives in `app/shared/`.

New projects can be added under `app/projects/` as the backend grows.