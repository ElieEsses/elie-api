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

The project uses Supabase (PostgreSQL) with SQLAlchemy as its ORM.

Database connection and sessions are in `app/shared/database.py`.

Project-specific database models are defined in `app/projects/<project>/db/db_models.py`

### Database Migrations

Alembic manages database migrations. Migration scripts are stored in `alembic/versions/`.

When modifying database models:

1. Update the relevant SQLAlchemy models.

2. Run `just alembic-check` to identify schema differences.

3. Run `just alembic-revision "<description of change">` to generate a migration.

4. Review the generated migration file.

5. Run `just alembic-upgrade` to apply pending migrations.

6. Run `just alembic-check` to verify schema consistency.

Supabase authentication tables are excluded from Alembic's automatic migration management.

Standard Alembic commands can also be executed using `uv run alembic <command>`.

## Authentication
TODO 

## Development Commands

Commands are defined in the `justfile`.

| Command | Description |
|---|---|
| `just run` | Start the development server |
| `just deploy "message"` | Regenerate environment template, lint, commit, push, and deploy |
| `just lint` | Run Ruff linter with automatic fixes |
| `just format` | Run Ruff format with automatic fixes |
| `just check` | Run Ruff formatter and check with automatic fixes |
| `just token` | Get a Supabase access token |
| `just env-example` | Duplicate .env file as .env.example without secrets |
| `just key` | Generate a secure API key |
| `just tunnel` | Start a Cloudflare tunnel |
| `just alembic-check` | Run Alembic checks to compare Python models with ground-truth Postgres |
| `just alembic-migration` | Generate Alembic migration file with optional message |
| `just alembic-upgrade` | Execute Alembic migration file to update Postgres |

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
    │   ├── services/
    │   ├── router.py
    │   └── schemas.py
```

Each project contains its own API routes, models, and business logic. Shared infrastructure lives in `app/shared/`.

New projects can be added under `app/projects/` as the backend grows.