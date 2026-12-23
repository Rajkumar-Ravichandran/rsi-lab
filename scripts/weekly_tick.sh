#!/usr/bin/env bash
# Validate sketch rounds and run unit tests (no network).
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
pip install -q -e ".[dev]"
python -m rsi_lab validate-round examples/rounds/week-sketch-complete.json
python -m rsi_lab gate-round examples/rounds/week-sketch-complete.json
pytest -q
echo "weekly_tick ok"