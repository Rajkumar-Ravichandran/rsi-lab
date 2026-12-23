#!/usr/bin/env bash
# Full local gate: rounds, chain, index, export golden path.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
export PYTHONPATH="$ROOT/src${PYTHONPATH:+:$PYTHONPATH}"
PY="${PY:-python3}"
if ! command -v pytest >/dev/null 2>&1; then
  "$PY" -m pip install -q -e ".[dev]" 2>/dev/null || true
fi
"$PY" -m rsi_lab validate-round examples/rounds/week-sketch-complete.json
"$PY" -m rsi_lab gate-round examples/rounds/week-sketch-complete.json > /tmp/rsi-round-receipt.json
"$PY" -m rsi_lab validate-receipt /tmp/rsi-round-receipt.json
"$PY" -m rsi_lab gate-round examples/rounds/week-sketch-eval-hold.json > /tmp/rsi-round-hold-receipt.json
"$PY" -m rsi_lab validate-receipt /tmp/rsi-round-hold-receipt.json
test "$(python3 -c "import json; print(json.load(open('/tmp/rsi-round-hold-receipt.json'))['decision'])")" = hold
"$PY" -m rsi_lab validate-chain examples/chain
"$PY" -m rsi_lab export-verdict examples/chain/2026-W11-continue.json --out /tmp/rsi-export.json
"$PY" -c "import json; from pathlib import Path; a=json.loads(Path('/tmp/rsi-export.json').read_text()); b=json.loads(Path('examples/exports/verdict-from-chain-golden.json').read_text()); assert a==b, (a,b)"
"$PY" -m rsi_lab export-verdict examples/rounds/week-sketch-eval-hold.json --out /tmp/rsi-export-hold.json
"$PY" -c "import json; from pathlib import Path; a=json.loads(Path('/tmp/rsi-export-hold.json').read_text()); b=json.loads(Path('examples/exports/verdict-eval-hold-golden.json').read_text()); assert a==b"
"$PY" -m rsi_lab validate-export /tmp/rsi-export.json
"$PY" -m rsi_lab validate-export /tmp/rsi-export-hold.json
"$PY" -m rsi_lab validate-index examples/capability_index/sketch.json
"$PY" -m rsi_lab gate-index examples/capability_index/sketch.json > /tmp/rsi-index-receipt.json
"$PY" -m rsi_lab validate-receipt /tmp/rsi-index-receipt.json
"$PY" -m pytest -q
echo "weekly_tick ok"