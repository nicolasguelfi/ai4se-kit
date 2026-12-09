# Multi-stage image
#   stage 1 (build): installs the locked dependencies with uv, runs the tests, then keeps only the runtime ones
#   stage 2 (run):   Python runs the app with that environment
#
#   docker build -t myapp .
#   docker run --rm -p 8000:8000 -v "$PWD/data:/data" myapp     # then open http://localhost:8000
#
# Settings (environment variables, with their defaults):
#   PORT=8000      the port the server listens on (0.0.0.0); the health check uses it too
#   DATA_DIR=/data the folder of the database — keep it: the course server keeps only /data
#   DB_FILE=<app>.db the database file inside DATA_DIR, named after the app: all the apps of one
#                  learner share the same /data folder on the course server

# ---------- stage 1: build ----------
FROM python:3.12-slim AS build
COPY --from=ghcr.io/astral-sh/uv:0.9.8 /uv /bin/uv
ENV UV_LINK_MODE=copy UV_COMPILE_BYTECODE=1 UV_PYTHON_DOWNLOADS=never
WORKDIR /app
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen
COPY . .
RUN uv run --frozen pytest -q && uv sync --frozen --no-dev

# ---------- stage 2: run ----------
FROM python:3.12-slim
ARG SOURCE_COMMIT=unknown
ARG PORT=8000
LABEL org.opencontainers.image.revision="${SOURCE_COMMIT}"
ENV PORT=${PORT} \
    DATA_DIR=/data \
    DB_FILE=webapp-placeholder.db \
    PATH="/app/.venv/bin:$PATH" \
    PYTHONUNBUFFERED=1
WORKDIR /app
COPY --from=build /app/.venv /app/.venv
COPY app ./app
RUN mkdir -p "$DATA_DIR"
EXPOSE ${PORT}
# no curl in the slim image: Python checks the page itself
HEALTHCHECK --interval=30s --timeout=3s --start-period=10s --retries=3 \
  CMD python -c "import os,urllib.request; urllib.request.urlopen(f'http://127.0.0.1:{os.environ[\"PORT\"]}/', timeout=2)" || exit 1
CMD ["python", "-m", "app"]
