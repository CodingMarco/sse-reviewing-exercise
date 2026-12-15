FROM docker.io/library/python:3.13-alpine AS base

FROM base AS dependencies
COPY --from=ghcr.io/astral-sh/uv:0.13.13 /uv /usr/local/bin/uv
WORKDIR /app
COPY pyproject.toml uv.lock README.md ./
RUN uv sync --locked --no-dev --no-cache

FROM base
WORKDIR /app
COPY --from=dependencies /app/.venv .venv
COPY heat.py .
ENTRYPOINT ["/app/.venv/bin/python", "/app/heat.py"]
