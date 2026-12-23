# rsi-lab

**Checkable harness RSI for builders** — weekly improvement rounds, weak-link decisions, and practice gates (`ship` / `hold` / `abstain_review`).

This repository ships **schemas, validators, and gates** for human+agent improvement cycles. It is not a paper index, benchmark runner, or model-training stack.

## Quick start

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
pytest -q
python -m rsi_lab.cli gate-round examples/rounds/week-sketch-complete.json
```

## Weekly rhythm (five deliverables)

| # | Field | Intent |
|---|--------|--------|
| 1 | `capability_delta` | One demonstrable upgrade with checkable evidence |
| 2 | `durable_asset` | Reusable note, module, or doc path |
| 3 | `automation_delta` | Template, script, or check that shortens the next cycle |
| 4 | `weak_link` | Strategy / taste / integration — requires `decision` + `falsifier` to ship |
| 5 | Monthly | Capability index snapshot (`examples/capability_index/`) with verifier commands |

Private week logs can live outside this repo; only **sketch fixtures** are checked in here.

## CLI

- `rsi-lab validate-round <path>` — structural validation  
- `rsi-lab gate-round <path>` — practice gate (exit 0 only on `ship`)  
- `rsi-lab validate-index <path>` — capability index snapshot  

## Layout

- `src/rsi_lab/` — loaders and gate logic  
- `schemas/` — JSON Schema for round and index documents  
- `examples/rounds/` — complete, incomplete, and abstain sketch rounds  
- `docs/` — phases and theory mapping  

## License

Apache-2.0 — see [LICENSE](LICENSE).