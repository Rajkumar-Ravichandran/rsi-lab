#!/usr/bin/env bash
# Optional: round eval export → TraceBench harness-eval discover → ship gate (hold sketch).
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
TB="${TRACEBENCH_ROOT:-$ROOT/../TraceBench}"
PY="${PY:-python3}"
export PYTHONPATH="$ROOT/src${PYTHONPATH:+:$PYTHONPATH}"
if [[ ! -d "$TB/src/tracebench" ]]; then
  echo "tracebench_discover_smoke: set TRACEBENCH_ROOT to TraceBench checkout" >&2
  exit 2
fi
ROUND="$ROOT/examples/chain/2026-W11-continue.json"
OUT="/tmp/rsi-lab-discover-smoke"
mkdir -p "$OUT"
"$PY" -m rsi_lab export-verdict "$ROUND" --out "$OUT/portable.json" 2>/dev/null
export PYTHONPATH="$TB/src${PYTHONPATH:+:$PYTHONPATH}"
"$PY" -m tracebench harness-eval-verdict-discover-import "$OUT/portable.json" \
  --json-out "$OUT/discover.json"
"$PY" -m tracebench discover-ship-gate "$OUT/discover.json" --json-out "$OUT/receipt.json" || true
"$PY" -c "import json; r=json.load(open('$OUT/receipt.json')); assert r['decision']=='ship', r"
echo "tracebench_discover_smoke ok (eval pass sketch → ship)"