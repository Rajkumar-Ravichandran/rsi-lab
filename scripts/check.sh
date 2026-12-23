#!/usr/bin/env bash
# Repo gate: same as CI (offline + optional TraceBench when sibling exists).
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
./scripts/weekly_tick.sh
if [[ -d "${TRACEBENCH_ROOT:-$ROOT/../TraceBench}/src/tracebench" ]]; then
  TRACEBENCH_ROOT="${TRACEBENCH_ROOT:-$ROOT/../TraceBench}" ./scripts/tracebench_discover_smoke.sh
else
  echo "skip tracebench_discover_smoke (no TraceBench checkout)"
fi
echo "check ok"