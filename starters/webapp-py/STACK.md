# The stack of this project — read this before you change the code

Python web app: FastAPI serves HTML pages (Jinja2 templates) and a JSON API; the database is SQLite
(`sqlite3`, part of Python). Dependencies are managed with `uv`. One container on the course server
(ARM64, 512 MB). Follow this structure; do not add a JavaScript framework, a second service or a
database server.

## Structure

| Path | What it holds |
|---|---|
| `app/db.py` | the database: tables (`CREATE TABLE IF NOT EXISTS` in `SCHEMA`) and the functions that read and write them |
| `app/main.py` | the routes in `create_app`: pages (`GET /`, form `POST /items`) and the JSON API under `/api/` |
| `app/templates/` | the pages (Jinja2); `base.html` holds the layout, each page `{% extends "base.html" %}` |
| `app/static/` | CSS, images, small scripts, served under `/static/` |
| `app/settings.py` | the settings below, read from the environment |
| `app/__main__.py` | starts the server: `python -m app` |
| `tests/` | pytest; each test gets an empty database in `tmp_path` through `create_app(path)` |
| `Dockerfile` | build (tests run) and run; the course server builds it as is |

## Settings (environment variables, never hard-coded)

| Variable | Default on your laptop | In the container |
|---|---|---|
| `PORT` | 8000 | 8000 (`ARG PORT` in the Dockerfile) |
| `HOST` | 0.0.0.0 | 0.0.0.0 |
| `DATA_DIR` | `./data` (ignored by git) | `/data` — the only folder the course server keeps across deployments |
| `DB_FILE` | `app.db` | `<app name>.db` — all your apps share one `/data` folder on the course server |

## How to add…

- **A table**: one more `CREATE TABLE IF NOT EXISTS` in `SCHEMA` (`app/db.py`), plus its functions next to
  `list_items` / `add_item`. Never drop or rename a table that holds data on the server.
- **A route**: in `create_app` (`app/main.py`); validate the input and answer 400 when it is wrong; a
  test in `tests/` first.
- **A page**: a template in `app/templates/` that extends `base.html`, and a `GET` route that renders it.
- **A dependency**: `uv add <name>` (runtime) or `uv add --dev <name>` (tests only); commit
  `pyproject.toml` and `uv.lock` together. Pure Python or packages with ARM64 wheels only.

## Commands

`uv sync` · `uv run pytest` · `uv run python -m app --reload` (http://localhost:8000) ·
`uv run python -m app` (as in the container).

## Deploy

`/gse-deploy` uses this `Dockerfile` as is: keep `ARG PORT`, `DATA_DIR=/data` and the health check
(`GET /` must answer 200). The tests run during the build: a failing test stops the deployment.
After the first successful deployment, run `~/ai4se/ai4se-kit/tutor data` once so that `/data` survives
redeployments.
