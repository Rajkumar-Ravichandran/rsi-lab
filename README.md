# rsi-lab

**Checkable harness RSI for builders** — multi-week practice rounds, retention chains, declarative eval exports, and gates (`ship` / `hold` / `abstain_review`).

This is a **practice and verification layer**, not a paper index, training stack, or sandbox runner. Design ideas from the wider RSI ecosystem are reimplemented here as original schemas and tooling (no third-party catalog code).

## What you get

| Component | Role |
|-----------|------|
| **Week rounds** | Five deliverables + optional `eval_verdict` and `retention` |
| **Retention chains** | `parent_run_id` + week ordering validation |
| **Eval export** | Portable verdict JSON for downstream discover pipelines |
| **Capability index** | Monthly metrics with verifier commands |
| **Gates** | pytest-backed rules with sketch fixtures |

## Architecture

```mermaid
flowchart LR
  subgraph week [Practice round]
    CAP[capability_delta]
    AST[durable_asset]
    AUTO[automation_delta]
    WK[weak_link]
    EV[eval_verdict optional]
    RET[retention optional]
  end
  CAP --> GATE[gate-round]
  AST --> GATE
  AUTO --> GATE
  WK --> GATE
  EV --> GATE
  EV --> EXP[export-verdict]
  RET --> CHAIN[validate-chain]
  EXP --> PORT[portable verdict JSON]
  INDEX[capability_index] --> IG[gate-index]
```

## Quick start

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
./scripts/weekly_tick.sh
# optional sibling TraceBench:
TRACEBENCH_ROOT=../TraceBench ./scripts/check.sh
```

## CLI

| Command | Purpose |
|---------|---------|
| `validate-round` | Structural validation |
| `gate-round` | Practice ship gate |
| `export-verdict` | `eval_verdict` → portable JSON |
| `validate-export` | Portable JSON vs `schemas/harness_eval_verdict_portable.v1.json` |
| `validate-chain` | Multi-week `parent_run_id` integrity |
| `validate-index` / `gate-index` | Capability snapshots |
| `validate-receipt` | Gate receipt JSON (`schemas/gate_receipt.v1.json`) |

Stable gate receipts for integrators live in `examples/receipts/` (round + index goldens).

## Docs

- [LIFECYCLE.md](docs/LIFECYCLE.md) — phases, retention, eval export
- [GATE_RULES.md](docs/GATE_RULES.md) — decision table
- [PHASES.md](docs/PHASES.md) — delivery roadmap
- [TRACE_BRIDGE.md](docs/TRACE_BRIDGE.md) — portfolio discover handoff

Private week logs stay outside this repo; **examples/** are CI fixtures only.

## License

Apache-2.0 — see [LICENSE](LICENSE).