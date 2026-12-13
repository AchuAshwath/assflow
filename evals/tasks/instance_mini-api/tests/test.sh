#!/bin/bash
set -uo pipefail
mkdir -p /logs/verifier
cd /app || { echo 0 > /logs/verifier/reward.txt; exit 1; }
cp /tests/test_hidden.py tests/test_hidden.py
if /app/.venv/bin/python -m pytest -q tests/test_hidden.py; then echo 1 > /logs/verifier/reward.txt; else echo 0 > /logs/verifier/reward.txt; fi
