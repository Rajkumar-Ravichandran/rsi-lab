# Portfolio discover bridge (Phase 3)

**rsi-lab** exports portable harness eval verdict JSON from `round.eval_verdict`. Portfolio **TraceBench** can import that file with `harness-eval-verdict-discover-import` and grade with `discover-ship-gate` without running shell evaluators in CI.

## Local smoke

```bash
export TRACEBENCH_ROOT=../TraceBench   # sibling checkout
./scripts/tracebench_discover_smoke.sh
```

Uses `examples/chain/2026-W11-continue.json` (all required evaluators **pass**) → discover **ship**.

For **hold** path, use a round with failing required evaluators (see `examples/rounds/week-sketch-eval-hold.json`) or the hub compose stack over row fixtures.

Gate receipt goldens for integrators: `examples/receipts/` (`validate-receipt`, schema `gate_receipt.v1.json`).

## Hub compose

Row builder + `compose_harness_eval_discover_stack` in **agent-evals-lab** produces the same portable shape from `data/fixtures/harness_eval_verdict_rows_sketch.json`, pinned to `examples/harness-eval/verdict-sketch.json` on TraceBench (**hold**).

Portfolio verifier: `agent-evals-lab/scripts/verify_discover_ship_sketches.py` — **28** manifest cases (tinman, agent-crop, autofa, …). TraceBench portable-discover smoke: **26** offline `*-discover-import` rows (`tests/test_portfolio_discover_smoke.EXPECTED_DISCOVER_IMPORTERS`).

## Practice vs benchmark

| Artifact | Gate |
|----------|------|
| `rsi-lab gate-round` / `validate-receipt` | Human+agent weekly rhythm (`examples/receipts/`) |
| TraceBench `discover-ship-gate` | Portfolio RELAI discover audit |

Both can run on the same exported verdict file when evidence and eval status align.

## Related portable gates (portfolio)

| Trend | CLI | Pair with rsi-lab |
|-------|-----|-------------------|
| ResolveLab fault desks | `resolvelab-discover-import` | `failure_category=false_success` → same **hold** story as `week-sketch-eval-hold` + ds-decision abstain discover |
| Tracely regression gate | `tracely-discover-import` | promoted-case **FAIL** rows → **hold** alongside harness-eval verdict exports |
| EvalView golden diff | `evalview-discover-import` | `TOOLS_CHANGED` / **REGRESSION** rows → **hold** when pairing harness receipts with UI or analytics agents |