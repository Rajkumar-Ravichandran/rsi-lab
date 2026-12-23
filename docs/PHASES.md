# Execution phases

## Phase 1 (complete)

Round schema v1, gates, pytest, CI, sketch examples.

## Phase 2 (complete)

Retention chains, `eval_verdict` + `export-verdict`, index gate, lifecycle docs, `weekly_tick` + export goldens (ship and hold).

## Phase 3 (complete)

`scripts/tracebench_discover_smoke.sh` + CI `tracebench-bridge` job; portfolio handoff in `docs/PORTFOLIO_BRIDGE.md`.

## Phase 4 (complete)

Harden fixtures (`tests/test_example_fixtures.py`), `./scripts/check.sh`, discover **ship** and **hold** contracts in pytest, gate rule changes always ship with tests. **v0.3.4:** golden gate receipts under `examples/receipts/` (`validate-receipt` + `tests/test_gate_receipt_golden.py`).