# Portfolio discover bridge (Phase 3)

**rsi-lab** exports portable harness eval verdict JSON from `round.eval_verdict`. Portfolio **TraceBench** can import that file with `harness-eval-verdict-discover-import` and grade with `discover-ship-gate` without running shell evaluators in CI.

## Local smoke

```bash
export TRACEBENCH_ROOT=../TraceBench   # sibling checkout
./scripts/tracebench_discover_smoke.sh
```

Uses `examples/chain/2026-W11-continue.json` (all required evaluators **pass**) → discover **ship**.

For **hold** path, use a round with failing required evaluators (see `examples/rounds/week-sketch-eval-hold.json`) or the hub compose stack over row fixtures.

## Hub compose

Row builder + `compose_harness_eval_discover_stack` in **agent-evals-lab** produces the same portable shape from `data/fixtures/harness_eval_verdict_rows_sketch.json`, pinned to `examples/harness-eval/verdict-sketch.json` on TraceBench (**hold**). Hub manifest: **13** pinned sketches (incl. claw-eval Pass^3 via `compose_claw_eval_discover_stack`).

## Practice vs benchmark

| Artifact | Gate |
|----------|------|
| `rsi-lab gate-round` | Human+agent weekly rhythm |
| TraceBench `discover-ship-gate` | Portfolio RELAI discover audit |

Both can run on the same exported verdict file when evidence and eval status align.