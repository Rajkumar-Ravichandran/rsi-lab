# Portfolio discover bridge (Phase 3)

**rsi-lab** exports portable harness eval verdict JSON from `round.eval_verdict`. Portfolio **TraceBench** can import that file with `harness-eval-verdict-discover-import` and grade with `discover-ship-gate` without running shell evaluators in CI.

## Local smoke

```bash
export TRACEBENCH_ROOT=../TraceBench   # sibling checkout
./scripts/tracebench_discover_smoke.sh
```

The smoke script also runs hub pinned sketches (`examples/agent-eval-contract/hold-sketch.json` → `aec-discover-import`, `examples/tool-eval-bench/hold-sketch.json` → `teb-discover-import`, `examples/waza/hold-sketch.json` → `waza-discover-import`, `examples/kitaru/hold-sketch.json` → `kitaru-discover-import`, `examples/vercel-agent-eval/hold-sketch.json` → `vercel-agent-eval-discover-import`) and expects **hold** on each.

Uses `examples/chain/2026-W11-continue.json` (all required evaluators **pass**) → discover **ship**.

For **hold** path, use a round with failing required evaluators (see `examples/rounds/week-sketch-eval-hold.json`) or the hub compose stack over row fixtures.

Gate receipt goldens for integrators: `examples/receipts/` (`validate-receipt`, schema `gate_receipt.v1.json`).

## Hub compose

Row builder + `compose_harness_eval_discover_stack` in **agent-evals-lab** produces the same portable shape from `data/fixtures/harness_eval_verdict_rows_sketch.json`, pinned to `examples/harness-eval/verdict-sketch.json` on TraceBench (**hold**).

Portfolio verifier: `agent-evals-lab/scripts/portfolio_goal_verify.sh` — **175** manifest sketches (`verify_discover_ship_sketches.py`), **13** pytest crosswalk cases (**165** trend + **4** portfolio compose guides + manifest index contract), owners [`DISCOVER_SHIP_MANIFEST_INDEX.md`](https://github.com/Rajkumar-Ravichandran/agent-evals-lab/blob/main/integrations/DISCOVER_SHIP_MANIFEST_INDEX.md). TraceBench portable-discover smoke: **173** offline `*-discover-import` rows (incl. `parsebench-discover-import`, `strands-eval-discover-import`, `roller-bench-discover-import`, `assert-eval-discover-import`, `waku-gate-discover-import`, `hindsight-session-discover-import`, `safelabs-eval-discover-import`, `clawprobench-discover-import`, `agentdojo-discover-import`, `pinchbench-discover-import`, `seclaw-discover-import`, `adr-detector-discover-import`, `kevlar-discover-import`, `agent-eval-loop-discover-import`, `adr-bench-run-discover-import`, `aicgseceval-discover-import`, `cyberplayground-discover-import`, `cyberplayground-web-discover-import`, `skillsbench-discover-import`, `nemogym-discover-import`, `agentenv-discover-import`, `clawbench-discover-import`, `pandaprobe-discover-import`, `traceroot-discover-import`, `agentstrace-discover-import`, `agentrail-discover-import`, `noca-discover-import`, `harness2-discover-import`, `shannon-discover-import`, `websitebench-discover-import`, `ifixai-discover-import`, `mlebench-discover-import`, `verifiers-discover-import`, `giskard-discover-import`, `futureagi-discover-import`, `langfuse-discover-import`, `opik-discover-import`, `langwatch-discover-import`, `phoenix-discover-import`, `deepeval-discover-import`, `trulens-discover-import`, `openlit-discover-import`, `mlflow-discover-import`, `laminar-discover-import`, `helicone-discover-import`, `autoevals-discover-import`, `langsmith-discover-import`, `ragas-discover-import`, `promptfoo-discover-import`, `judgeval-discover-import`, `openllmetry-discover-import`, `weave-discover-import`, `litellm-discover-import`, `garak-discover-import`, `portkey-discover-import`, `agenta-discover-import`, `evidently-discover-import`, `openai-evals-discover-import`, `lm-eval-harness-discover-import`, `evalscope-discover-import`, `routellm-discover-import`, `ragaai-catalyst-discover-import`, `agno-discover-import`, `pydantic-ai-discover-import`, `smolagents-discover-import`, `browserbase-discover-import, `browser-use-discover-import`, `crewai-discover-import`, `langchain-discover-import`, `langgraph-discover-import`, `autogen-discover-import`, `llama-index-discover-import`, `llamaparse-discover-import`, `pathway-discover-import`, `docling-discover-import`, `mineru-discover-import`, `marker-discover-import`, `surya-discover-import`, `olmocr-discover-import`, `paddleocr-discover-import`, `nougat-discover-import`, `deepseek-ocr-discover-import`, `fastmcp-discover-import`, `openhands-discover-import`, `camel-discover-import`, `a2a-discover-import`, `adk-discover-import`, `mastra-discover-import`, `skyvern-discover-import`, `beeai-discover-import`, `agentscope-discover-import`, `atomic-agents-discover-import`, `swarms-discover-import`, `controlflow-discover-import`, `agent-framework-discover-import`, `composio-discover-import`, `e2b-discover-import`, `daytona-discover-import`, `modal-discover-import`, `agentops-discover-import`, `runpod-discover-import`, `northflank-discover-import`, `blaxel-discover-import`, `baserun-discover-import`, `llm-graph-builder-discover-import`, `rag-anything-discover-import`, `dspy-discover-import`, `instructor-discover-import`, `semantic-kernel-discover-import`, `mirascope-discover-import`, `outlines-discover-import`, `guardrails-discover-import`, `baml-discover-import`, `marvin-discover-import`, `sglang-discover-import`, `vllm-discover-import`, `lmdeploy-discover-import`, `haystack-discover-import`, `tensorrt-llm-discover-import`, `deepspeed-discover-import`, `unstructured-discover-import`, `chroma-discover-import`, `qdrant-discover-import`, `lancedb-discover-import`, `weaviate-discover-import`, `milvus-discover-import`, `mem0-discover-import`, `zep-discover-import`, `graphiti-discover-import`, `lightrag-discover-import`, `graphrag-discover-import`, `letta-discover-import`, `cognee-discover-import`, `firecrawl-discover-import`, `llama-cpp-discover-import`, `ollama-discover-import`, `jina-reader-discover-import`, `scrapegraph-discover-import`, `crawl4ai-discover-import`, `stagehand-discover-import`; `guidance-discover-import`); integration-doc crosswalk: **475** unittest methods (`tests/test_integrations_doc_importer_count.EXPECTED_INTEGRATION_DOC_TEST_METHODS`).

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
| TraceRecheck release manifest | `tracerecheck-discover-import` | agent claimed version ≠ build manifest → **hold** on release-claim audits |
| Agent Eval Contract | `aec-discover-import` | contract `eval_failures` on hub pinned sketches → **hold** alongside harness receipts |
| Tool Eval Bench | `teb-discover-import` | serving-stack scenario rollup failures → **hold** when pairing tool-use eval claims |
| Microsoft Waza | `waza-discover-import` | grader-weighted skill eval task failures → **hold** on skill suite claims |
| EvalView golden diff | `evalview-discover-import` | `TOOLS_CHANGED` / **REGRESSION** rows → **hold** when pairing harness receipts with UI or analytics agents |