FROM python:3.12-slim
RUN apt-get update && apt-get install -y --no-install-recommends git curl ca-certificates procps nodejs npm \
    && rm -rf /var/lib/apt/lists/* && pip install --no-cache-dir uv==0.9.18
COPY repo /app
WORKDIR /app
# Sync the environment at build time: the agent phase has no network.
RUN uv sync --frozen \
    && git init -q -b main && git add -A \
    && git -c user.name=mini -c user.email=mini@example.com commit -qm "mini-api: items list and item by id"
ENV PATH="/app/.venv/bin:${PATH}" UV_OFFLINE=1
