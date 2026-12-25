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

run_hub_sketch() {
  local sketch="$1"
  local importer="$2"
  local expect="$3"
  local label="$4"
  local out="/tmp/rsi-lab-discover-smoke-${label}"
  mkdir -p "$out"
  if [[ ! -f "$sketch" ]]; then
    echo "tracebench_discover_smoke: missing sketch $sketch" >&2
    exit 2
  fi
  export PYTHONPATH="$TB/src${PYTHONPATH:+:$PYTHONPATH}"
  "$PY" -m tracebench "$importer" "$sketch" --json-out "$out/discover.json"
  "$PY" -m tracebench discover-ship-gate "$out/discover.json" --json-out "$out/receipt.json" || true
  "$PY" -c "import json; r=json.load(open('$out/receipt.json')); assert r['decision']=='$expect', r"
  echo "tracebench_discover_smoke ok ($label → $expect)"
}

# Hub manifest pinned sketches (Dec 2025 wave)
run_hub_sketch "$TB/examples/agent-eval-contract/hold-sketch.json" aec-discover-import hold aec-hold
run_hub_sketch "$TB/examples/tool-eval-bench/hold-sketch.json" teb-discover-import hold teb-hold
run_hub_sketch "$TB/examples/waza/hold-sketch.json" waza-discover-import hold waza-hold
run_hub_sketch "$TB/examples/kitaru/hold-sketch.json" kitaru-discover-import hold kitaru-hold
run_hub_sketch "$TB/examples/vercel-agent-eval/hold-sketch.json" vercel-agent-eval-discover-import hold vercel-agent-eval-hold
run_hub_sketch "$TB/examples/parsebench/hold-sketch.json" parsebench-discover-import hold parsebench-hold
run_hub_sketch "$TB/examples/strands-eval/hold-sketch.json" strands-eval-discover-import hold strands-eval-hold
run_hub_sketch "$TB/examples/roller/bench-hold-sketch.json" roller-bench-discover-import hold roller-bench-hold
run_hub_sketch "$TB/examples/assert-eval/hold-sketch.json" assert-eval-discover-import hold assert-eval-hold
run_hub_sketch "$TB/examples/waku-gate/hold-sketch.json" waku-gate-discover-import hold waku-gate-hold
run_hub_sketch "$TB/examples/hindsight-session/hold-sketch.json" hindsight-session-discover-import hold hindsight-session-hold
run_hub_sketch "$TB/examples/safelabs-eval/hold-sketch.json" safelabs-eval-discover-import hold safelabs-eval-hold
run_hub_sketch "$TB/examples/clawprobench/hold-sketch.json" clawprobench-discover-import hold clawprobench-hold
run_hub_sketch "$TB/examples/agentdojo/hold-sketch.json" agentdojo-discover-import hold agentdojo-hold
run_hub_sketch "$TB/examples/pinchbench/hold-sketch.json" pinchbench-discover-import hold pinchbench-hold
run_hub_sketch "$TB/examples/seclaw/hold-sketch.json" seclaw-discover-import hold seclaw-hold
run_hub_sketch "$TB/examples/adr-detector/hold-sketch.json" adr-detector-discover-import hold adr-detector-hold
run_hub_sketch "$TB/examples/kevlar/hold-sketch.json" kevlar-discover-import hold kevlar-hold
run_hub_sketch "$TB/examples/agent-eval-loop/hold-sketch.json" agent-eval-loop-discover-import hold agent-eval-loop-hold
run_hub_sketch "$TB/examples/adr-bench-run/hold-sketch.json" adr-bench-run-discover-import hold adr-bench-run-hold
run_hub_sketch "$TB/examples/aicgseceval/hold-sketch.json" aicgseceval-discover-import hold aicgseceval-hold
run_hub_sketch "$TB/examples/cyberplayground/hold-sketch.json" cyberplayground-discover-import hold cyberplayground-hold
run_hub_sketch "$TB/examples/cyberplayground-web/hold-sketch.json" cyberplayground-web-discover-import hold cyberplayground-web-hold
run_hub_sketch "$TB/examples/skillsbench/hold-sketch.json" skillsbench-discover-import hold skillsbench-hold
run_hub_sketch "$TB/examples/nemogym/hold-sketch.json" nemogym-discover-import hold nemogym-hold
run_hub_sketch "$TB/examples/agentenv/hold-sketch.json" agentenv-discover-import hold agentenv-hold
run_hub_sketch "$TB/examples/clawbench/hold-sketch.json" clawbench-discover-import hold clawbench-hold
run_hub_sketch "$TB/examples/pandaprobe/hold-sketch.json" pandaprobe-discover-import hold pandaprobe-hold
run_hub_sketch "$TB/examples/traceroot/hold-sketch.json" traceroot-discover-import hold traceroot-hold
run_hub_sketch "$TB/examples/agentstrace/hold-sketch.json" agentstrace-discover-import hold agentstrace-hold
run_hub_sketch "$TB/examples/agentrail/hold-sketch.json" agentrail-discover-import hold agentrail-hold
run_hub_sketch "$TB/examples/noca/hold-sketch.json" noca-discover-import hold noca-hold
run_hub_sketch "$TB/examples/harness2/hold-sketch.json" harness2-discover-import hold harness2-hold
run_hub_sketch "$TB/examples/shannon/hold-sketch.json" shannon-discover-import hold shannon-hold
run_hub_sketch "$TB/examples/websitebench/hold-sketch.json" websitebench-discover-import hold websitebench-hold
run_hub_sketch "$TB/examples/ifixai/hold-sketch.json" ifixai-discover-import hold ifixai-hold
run_hub_sketch "$TB/examples/mlebench/hold-sketch.json" mlebench-discover-import hold mlebench-hold
run_hub_sketch "$TB/examples/verifiers/hold-sketch.json" verifiers-discover-import hold verifiers-hold
run_hub_sketch "$TB/examples/giskard/hold-sketch.json" giskard-discover-import hold giskard-hold
run_hub_sketch "$TB/examples/futureagi/hold-sketch.json" futureagi-discover-import hold futureagi-hold
run_hub_sketch "$TB/examples/langfuse/hold-sketch.json" langfuse-discover-import hold langfuse-hold
run_hub_sketch "$TB/examples/opik/hold-sketch.json" opik-discover-import hold opik-hold
run_hub_sketch "$TB/examples/langwatch/hold-sketch.json" langwatch-discover-import hold langwatch-hold
run_hub_sketch "$TB/examples/phoenix/hold-sketch.json" phoenix-discover-import hold phoenix-hold
run_hub_sketch "$TB/examples/deepeval/hold-sketch.json" deepeval-discover-import hold deepeval-hold
run_hub_sketch "$TB/examples/trulens/hold-sketch.json" trulens-discover-import hold trulens-hold
run_hub_sketch "$TB/examples/openlit/hold-sketch.json" openlit-discover-import hold openlit-hold
run_hub_sketch "$TB/examples/mlflow/hold-sketch.json" mlflow-discover-import hold mlflow-hold
run_hub_sketch "$TB/examples/laminar/hold-sketch.json" laminar-discover-import hold laminar-hold
run_hub_sketch "$TB/examples/helicone/hold-sketch.json" helicone-discover-import hold helicone-hold
run_hub_sketch "$TB/examples/autoevals/hold-sketch.json" autoevals-discover-import hold autoevals-hold
run_hub_sketch "$TB/examples/langsmith/hold-sketch.json" langsmith-discover-import hold langsmith-hold
run_hub_sketch "$TB/examples/ragas/hold-sketch.json" ragas-discover-import hold ragas-hold
run_hub_sketch "$TB/examples/promptfoo/hold-sketch.json" promptfoo-discover-import hold promptfoo-hold
run_hub_sketch "$TB/examples/judgeval/hold-sketch.json" judgeval-discover-import hold judgeval-hold
run_hub_sketch "$TB/examples/openllmetry/hold-sketch.json" openllmetry-discover-import hold openllmetry-hold
run_hub_sketch "$TB/examples/weave/hold-sketch.json" weave-discover-import hold weave-hold
run_hub_sketch "$TB/examples/litellm/hold-sketch.json" litellm-discover-import hold litellm-hold
run_hub_sketch "$TB/examples/garak/hold-sketch.json" garak-discover-import hold garak-hold
run_hub_sketch "$TB/examples/portkey/hold-sketch.json" portkey-discover-import hold portkey-hold
run_hub_sketch "$TB/examples/agenta/hold-sketch.json" agenta-discover-import hold agenta-hold
run_hub_sketch "$TB/examples/evidently/hold-sketch.json" evidently-discover-import hold evidently-hold
run_hub_sketch "$TB/examples/openai-evals/hold-sketch.json" openai-evals-discover-import hold openai-evals-hold
run_hub_sketch "$TB/examples/lm-eval-harness/hold-sketch.json" lm-eval-harness-discover-import hold lm-eval-harness-hold
run_hub_sketch "$TB/examples/evalscope/hold-sketch.json" evalscope-discover-import hold evalscope-hold
run_hub_sketch "$TB/examples/routellm/hold-sketch.json" routellm-discover-import hold routellm-hold
run_hub_sketch "$TB/examples/ragaai-catalyst/hold-sketch.json" ragaai-catalyst-discover-import hold ragaai-catalyst-hold
run_hub_sketch "$TB/examples/agno/hold-sketch.json" agno-discover-import hold agno-hold
run_hub_sketch "$TB/examples/pydantic-ai/hold-sketch.json" pydantic-ai-discover-import hold pydantic-ai-hold
run_hub_sketch "$TB/examples/smolagents/hold-sketch.json" smolagents-discover-import hold smolagents-hold
run_hub_sketch "$TB/examples/browserbase/hold-sketch.json" browserbase-discover-import hold browserbase-hold
run_hub_sketch "$TB/examples/browser-use/hold-sketch.json" browser-use-discover-import hold browser-use-hold
run_hub_sketch "$TB/examples/crewai/hold-sketch.json" crewai-discover-import hold crewai-hold
run_hub_sketch "$TB/examples/langgraph/hold-sketch.json" langgraph-discover-import hold langgraph-hold
run_hub_sketch "$TB/examples/autogen/hold-sketch.json" autogen-discover-import hold autogen-hold
run_hub_sketch "$TB/examples/llama-index/hold-sketch.json" llama-index-discover-import hold llama-index-hold
run_hub_sketch "$TB/examples/dspy/hold-sketch.json" dspy-discover-import hold dspy-hold
run_hub_sketch "$TB/examples/instructor/hold-sketch.json" instructor-discover-import hold instructor-hold
run_hub_sketch "$TB/examples/semantic-kernel/hold-sketch.json" semantic-kernel-discover-import hold semantic-kernel-hold
run_hub_sketch "$TB/examples/mirascope/hold-sketch.json" mirascope-discover-import hold mirascope-hold
run_hub_sketch "$TB/examples/outlines/hold-sketch.json" outlines-discover-import hold outlines-hold
run_hub_sketch "$TB/examples/guardrails/hold-sketch.json" guardrails-discover-import hold guardrails-hold
run_hub_sketch "$TB/examples/baml/hold-sketch.json" baml-discover-import hold baml-hold
run_hub_sketch "$TB/examples/marvin/hold-sketch.json" marvin-discover-import hold marvin-hold
run_hub_sketch "$TB/examples/sglang/hold-sketch.json" sglang-discover-import hold sglang-hold
run_hub_sketch "$TB/examples/vllm/hold-sketch.json" vllm-discover-import hold vllm-hold
run_hub_sketch "$TB/examples/lmdeploy/hold-sketch.json" lmdeploy-discover-import hold lmdeploy-hold
run_hub_sketch "$TB/examples/haystack/hold-sketch.json" haystack-discover-import hold haystack-hold
run_hub_sketch "$TB/examples/tensorrt-llm/hold-sketch.json" tensorrt-llm-discover-import hold tensorrt-llm-hold
run_hub_sketch "$TB/examples/deepspeed/hold-sketch.json" deepspeed-discover-import hold deepspeed-hold
run_hub_sketch "$TB/examples/unstructured/hold-sketch.json" unstructured-discover-import hold unstructured-hold
run_hub_sketch "$TB/examples/chroma/hold-sketch.json" chroma-discover-import hold chroma-hold
run_hub_sketch "$TB/examples/qdrant/hold-sketch.json" qdrant-discover-import hold qdrant-hold
run_hub_sketch "$TB/examples/lancedb/hold-sketch.json" lancedb-discover-import hold lancedb-hold
run_hub_sketch "$TB/examples/weaviate/hold-sketch.json" weaviate-discover-import hold weaviate-hold
run_hub_sketch "$TB/examples/guidance/hold-sketch.json" guidance-discover-import hold guidance-hold
run_hub_sketch "$TB/examples/modal/hold-sketch.json" modal-discover-import hold modal-hold
run_hub_sketch "$TB/examples/agentops/hold-sketch.json" agentops-discover-import hold agentops-hold
run_hub_sketch "$TB/examples/runpod/hold-sketch.json" runpod-discover-import hold runpod-hold
run_hub_sketch "$TB/examples/northflank/hold-sketch.json" northflank-discover-import hold northflank-hold
run_hub_sketch "$TB/examples/blaxel/hold-sketch.json" blaxel-discover-import hold blaxel-hold
run_hub_sketch "$TB/examples/baserun/hold-sketch.json" baserun-discover-import hold baserun-hold
run_hub_sketch "$TB/examples/skyvern/hold-sketch.json" skyvern-discover-import hold skyvern-hold
