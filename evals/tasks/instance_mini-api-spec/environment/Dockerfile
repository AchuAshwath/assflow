FROM node:22-bookworm-slim
COPY --from=ghcr.io/astral-sh/uv:0.9.18 /uv /uvx /usr/local/bin/
RUN apt-get update && apt-get install -y --no-install-recommends git curl ca-certificates procps \
    && rm -rf /var/lib/apt/lists/*
ENV UV_PYTHON_INSTALL_DIR=/opt/uv-python UV_LINK_MODE=copy
COPY repo /app
WORKDIR /app
# Sync at build time: the agent phase has no network.
RUN uv python install 3.12 && uv sync --frozen -p 3.12 \
    && git init -q -b main && git add -A \
    && git -c user.name=mini -c user.email=mini@example.com commit -qm "mini-api: items list and item by id"
ENV PATH="/app/.venv/bin:${PATH}" UV_OFFLINE=1
