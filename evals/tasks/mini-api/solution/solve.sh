#!/bin/bash
set -euo pipefail
cd /app
cat >> app/main.py <<'PY'


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
PY
