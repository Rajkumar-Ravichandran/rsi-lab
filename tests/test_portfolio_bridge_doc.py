"""PORTFOLIO_BRIDGE.md tracks hub + TraceBench portfolio counts."""

from __future__ import annotations

import json
import os
from pathlib import Path

import pytest

# agent-evals-lab discover_ship_sketch_manifest.json case count (verify_discover_ship_sketches.py)
EXPECTED_HUB_DISCOVER_SHIP_SKETCHES = 175
# TraceBench tests/test_portfolio_discover_smoke.EXPECTED_DISCOVER_IMPORTERS
EXPECTED_PORTABLE_DISCOVER_IMPORTERS = 173
EXPECTED_HUB_GOAL_VERIFY_PYTEST = 13
EXPECTED_TRACEBENCH_INTEGRATION_DOC_TESTS = 478

ROOT = Path(__file__).resolve().parents[1]
BRIDGE = ROOT / "docs" / "PORTFOLIO_BRIDGE.md"
HUB_ROOT = Path(os.environ.get("AGENT_EVALS_LAB_ROOT", ROOT.parent / "agent-evals-lab"))
MANIFEST = HUB_ROOT / "data" / "fixtures" / "discover_ship_sketch_manifest.json"


def test_portfolio_bridge_hub_and_importer_counts() -> None:
    text = BRIDGE.read_text(encoding="utf-8")
    assert f"**{EXPECTED_HUB_DISCOVER_SHIP_SKETCHES}**" in text
    assert f"**{EXPECTED_PORTABLE_DISCOVER_IMPORTERS}**" in text
    assert "**33** offline" not in text
    assert "examples/receipts/" in text
    assert "resolvelab-discover-import" in text
    assert "tracely-discover-import" in text
    assert "tracerecheck-discover-import" in text
    assert "evalview-discover-import" in text
    assert "aec-discover-import" in text
    assert "teb-discover-import" in text
    assert "waza-discover-import" in text
    assert "kitaru-discover-import" in text
    assert "vercel-agent-eval-discover-import" in text
    assert "parsebench-discover-import" in text
    assert "strands-eval-discover-import" in text
    assert "roller-bench-discover-import" in text
    assert "assert-eval-discover-import" in text
    assert "waku-gate-discover-import" in text
    assert "hindsight-session-discover-import" in text
    assert "safelabs-eval-discover-import" in text
    assert "clawprobench-discover-import" in text
    assert "agentdojo-discover-import" in text
    assert "pinchbench-discover-import" in text
    assert "seclaw-discover-import" in text
    assert "adr-detector-discover-import" in text
    assert "kevlar-discover-import" in text
    assert "agent-eval-loop-discover-import" in text
    assert "adr-bench-run-discover-import" in text
    assert "aicgseceval-discover-import" in text
    assert "cyberplayground-discover-import" in text
    assert "cyberplayground-web-discover-import" in text
    assert "skillsbench-discover-import" in text
    assert "nemogym-discover-import" in text
    assert "agentenv-discover-import" in text
    assert "clawbench-discover-import" in text
    assert "pandaprobe-discover-import" in text
    assert "traceroot-discover-import" in text
    assert "agentstrace-discover-import" in text
    assert "agentrail-discover-import" in text
    assert "noca-discover-import" in text
    assert "harness2-discover-import" in text
    assert "shannon-discover-import" in text
    assert "websitebench-discover-import" in text
    assert "ifixai-discover-import" in text
    assert "mlebench-discover-import" in text
    assert "verifiers-discover-import" in text
    assert "giskard-discover-import" in text
    assert "futureagi-discover-import" in text
    assert "langfuse-discover-import" in text
    assert "opik-discover-import" in text
    assert "langwatch-discover-import" in text
    assert "phoenix-discover-import" in text
    assert "deepeval-discover-import" in text
    assert "trulens-discover-import" in text
    assert "openlit-discover-import" in text
    assert "mlflow-discover-import" in text
    assert "laminar-discover-import" in text
    assert "helicone-discover-import" in text
    assert "autoevals-discover-import" in text
    assert "langsmith-discover-import" in text
    assert "ragas-discover-import" in text
    assert "promptfoo-discover-import" in text
    assert "judgeval-discover-import" in text
    assert "openllmetry-discover-import" in text
    assert "weave-discover-import" in text
    assert "litellm-discover-import" in text
    assert "garak-discover-import" in text
    assert "evidently-discover-import" in text
    assert "openai-evals-discover-import" in text
    assert "lm-eval-harness-discover-import" in text
    assert "evalscope-discover-import" in text
    assert "routellm-discover-import" in text
    assert "ragaai-catalyst-discover-import" in text
    assert "agno-discover-import" in text
    assert "pydantic-ai-discover-import" in text
    assert "smolagents-discover-import" in text
    assert "browserbase-discover-import" in text
    assert "browser-use-discover-import" in text
    assert "crewai-discover-import" in text
    assert "langgraph-discover-import" in text
    assert "autogen-discover-import" in text
    assert "llama-index-discover-import" in text
    assert "llamaparse-discover-import" in text
    assert "pathway-discover-import" in text
    assert "docling-discover-import" in text
    assert "mineru-discover-import" in text
    assert "marker-discover-import" in text
    assert "surya-discover-import" in text
    assert "olmocr-discover-import" in text
    assert "paddleocr-discover-import" in text
    assert "nougat-discover-import" in text
    assert "deepseek-ocr-discover-import" in text
    assert "fastmcp-discover-import" in text
    assert "openhands-discover-import" in text
    assert "camel-discover-import" in text
    assert "a2a-discover-import" in text
    assert "adk-discover-import" in text
    assert "mastra-discover-import" in text
    assert "skyvern-discover-import" in text
    assert "beeai-discover-import" in text
    assert "agentscope-discover-import" in text
    assert "atomic-agents-discover-import" in text
    assert "swarms-discover-import" in text
    assert "controlflow-discover-import" in text
    assert "agent-framework-discover-import" in text
    assert "composio-discover-import" in text
    assert "e2b-discover-import" in text
    assert "daytona-discover-import" in text
    assert "modal-discover-import" in text
    assert "agentops-discover-import" in text
    assert "runpod-discover-import" in text
    assert "northflank-discover-import" in text
    assert "blaxel-discover-import" in text
    assert "baserun-discover-import" in text
    assert "llm-graph-builder-discover-import" in text
    assert "rag-anything-discover-import" in text
    assert "dspy-discover-import" in text
    assert "instructor-discover-import" in text
    assert "semantic-kernel-discover-import" in text
    assert "mirascope-discover-import" in text
    assert "outlines-discover-import" in text
    assert "guardrails-discover-import" in text
    assert "baml-discover-import" in text
    assert "marvin-discover-import" in text
    assert "sglang-discover-import" in text
    assert "vllm-discover-import" in text
    assert "lmdeploy-discover-import" in text
    assert "haystack-discover-import" in text
    assert "tensorrt-llm-discover-import" in text
    assert "deepspeed-discover-import" in text
    assert "unstructured-discover-import" in text
    assert "chroma-discover-import" in text
    assert "qdrant-discover-import" in text
    assert "lancedb-discover-import" in text
    assert "weaviate-discover-import" in text
    assert "milvus-discover-import" in text
    assert "mem0-discover-import" in text
    assert "zep-discover-import" in text
    assert "letta-discover-import" in text
    assert "cognee-discover-import" in text
    assert "firecrawl-discover-import" in text
    assert "llama-cpp-discover-import" in text
    assert "ollama-discover-import" in text
    assert "jina-reader-discover-import" in text
    assert "scrapegraph-discover-import" in text
    assert "crawl4ai-discover-import" in text
    assert "stagehand-discover-import" in text
    assert "graphiti-discover-import" in text
    assert "lightrag-discover-import" in text
    assert "graphrag-discover-import" in text
    assert "guidance-discover-import" in text
    assert "agenta-discover-import" in text
    assert "portkey-discover-import" in text
    assert "portfolio_goal_verify.sh" in text
    assert f"**{EXPECTED_HUB_GOAL_VERIFY_PYTEST}**" in text
    assert f"**{EXPECTED_TRACEBENCH_INTEGRATION_DOC_TESTS}**" in text
    assert "**164** trend" in text
    assert "**4** portfolio" in text
    assert "DISCOVER_SHIP_MANIFEST_INDEX" in text


@pytest.mark.skipif(not MANIFEST.is_file(), reason="agent-evals-lab manifest missing")
def test_hub_manifest_matches_bridge_constant() -> None:
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    assert len(manifest["cases"]) == EXPECTED_HUB_DISCOVER_SHIP_SKETCHES