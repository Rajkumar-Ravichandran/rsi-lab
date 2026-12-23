# Practice round lifecycle

A full improvement week is modeled as a **round** document. Optional `cycle_phase` tags which slice you are emphasizing:

| Phase | Intent | Typical artifacts |
|-------|--------|-------------------|
| `propose` | Choose what to change | `weak_link`, scope notes |
| `execute` | Ship capability delta | `capability_delta`, merges |
| `evaluate` | Run declarative evaluators | `eval_verdict` |
| `retain` | Promote assets, link parents | `retention`, `learned` |
| `full` | All five weekly deliverables in one file | default for sketches |

## Retention graph

Multi-week compounding uses `retention.parent_run_id`:

1. Seed week (`examples/chain/2026-W10-seed.json`) promotes durable assets.
2. Child week points at `parent_run_id` and lists `automation_inherited`.
3. `rsi-lab validate-chain <dir>` enforces parent existence and **ISO week ordering**.

## Eval verdict block

When benchmarks or declarative evaluators run, attach `eval_verdict`:

- Exporter: `rsi-lab export-verdict <round.json> --out verdict.json`
- Portable JSON matches `schemas/harness_eval_verdict_portable.v1.json`
- **Practice ship** fails when any **required** evaluator is `fail`, `error`, or `inconclusive`

Downstream discover importers in your portfolio can consume the export without running sandboxes inside **rsi-lab**.

## Monthly index

Capability index snapshots (`examples/capability_index/`) record what you measure and how to verify it (`verifier_command`). `rsi-lab gate-index` rejects duplicate metric ids and empty metric lists.

## Commands (end-to-end)

```bash
pip install -e ".[dev]"
python -m rsi_lab validate-round examples/rounds/week-sketch-complete.json
python -m rsi_lab gate-round examples/rounds/week-sketch-complete.json
python -m rsi_lab validate-chain examples/chain
python -m rsi_lab export-verdict examples/chain/2026-W11-continue.json
python -m rsi_lab gate-index examples/capability_index/sketch.json
./scripts/weekly_tick.sh
```