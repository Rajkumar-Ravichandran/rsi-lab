#!/usr/bin/env bash
# Round eval export → TraceBench harness-eval discover → ship gate (ship + hold paths).
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
TB="${TRACEBENCH_ROOT:-$ROOT/../TraceBench}"
PY="${PY:-python3}"
export PYTHONPATH="$ROOT/src${PYTHONPATH:+:$PYTHONPATH}"
if [[ ! -d "$TB/src/tracebench" ]]; then
  echo "tracebench_discover_smoke: set TRACEBENCH_ROOT to TraceBench checkout" >&2
  exit 2
fi

run_path() {
  local round="$1"
  local expect="$2"
  local label="$3"
  local out="/tmp/rsi-lab-discover-smoke-${label}"
  mkdir -p "$out"
  "$PY" -m rsi_lab export-verdict "$round" --out "$out/portable.json" 2>/dev/null
  export PYTHONPATH="$TB/src${PYTHONPATH:+:$PYTHONPATH}"
  "$PY" -m tracebench harness-eval-verdict-discover-import "$out/portable.json" \
    --json-out "$out/discover.json"
  "$PY" -m tracebench discover-ship-gate "$out/discover.json" --json-out "$out/receipt.json" || true
  "$PY" -c "import json; r=json.load(open('$out/receipt.json')); assert r['decision']=='$expect', r"
  echo "tracebench_discover_smoke ok ($label → $expect)"
}

run_path "$ROOT/examples/chain/2026-W11-continue.json" ship chain-pass
run_path "$ROOT/examples/rounds/week-sketch-eval-hold.json" hold eval-fail