#!/bin/bash
set -euo pipefail
cd /app
python3 - <<'PY'
p = "app/main.py"
s = open(p).read()
s = s.replace("from fastapi import FastAPI, HTTPException", "from fastapi import FastAPI, HTTPException, Query")
s = s.replace(
    "def list_items() -> list[Item]:\n    return ITEMS",
    "def list_items(\n    limit: int = Query(20, ge=1, le=100), offset: int = Query(0, ge=0)\n) -> list[Item]:\n"
    "    return ITEMS[offset : offset + limit]",
)
open(p, "w").write(s)
PY
