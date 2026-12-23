"""Validate portable export JSON (aligned with TraceBench harness-eval-verdict import)."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .errors import RoundError
from .eval_verdict import _EVAL_STATUSES, load_evaluator_row, summarize_evaluators

_TOP_LEVEL_KEYS = frozenset({
    "schema_version",
    "run_id",
    "task_id",
    "target_label",
    "summary",
    "evaluator_results",
})
_SUMMARY_KEYS = frozenset({"total_evaluators", "passed", "failed", "inconclusive", "errors"})


def validate_harness_eval_verdict_portable(doc: Any) -> dict[str, Any]:
    """Return validated portable verdict document (raises RoundError on failure)."""
    if not isinstance(doc, dict):
        raise RoundError("portable verdict must be a JSON object")
    extra = set(doc) - _TOP_LEVEL_KEYS
    if extra:
        raise RoundError(f"portable verdict has unknown keys: {sorted(extra)}")
    if type(doc.get("schema_version")) is not int or doc["schema_version"] != 1:
        raise RoundError("portable verdict schema_version must be 1")
    run_id = doc.get("run_id")
    task_id = doc.get("task_id")
    target_label = doc.get("target_label")
    if not isinstance(run_id, str) or not run_id.strip():
        raise RoundError("portable verdict run_id must be a non-empty string")
    if not isinstance(task_id, str) or not task_id.strip():
        raise RoundError("portable verdict task_id must be a non-empty string")
    if not isinstance(target_label, str) or not target_label.strip():
        raise RoundError("portable verdict target_label must be a non-empty string")
    summary = doc.get("summary")
    if not isinstance(summary, dict):
        raise RoundError("portable verdict summary must be an object")
    if set(summary) - _SUMMARY_KEYS:
        raise RoundError("portable verdict summary has unknown keys")
    for key in _SUMMARY_KEYS:
        if type(summary.get(key)) is not int or summary[key] < 0:
            raise RoundError(f"portable verdict summary.{key} must be a non-negative int")
    results_raw = doc.get("evaluator_results")
    if not isinstance(results_raw, list) or not results_raw:
        raise RoundError("portable verdict evaluator_results must be a non-empty array")
    seen: set[str] = set()
    normalized: list[dict[str, Any]] = []
    for index, row in enumerate(results_raw, start=1):
        loaded = load_evaluator_row(row, f"portable verdict evaluator_results[{index}]")
        if loaded["evaluator_id"] in seen:
            raise RoundError(f"duplicate evaluator_id {loaded['evaluator_id']!r}")
        seen.add(loaded["evaluator_id"])
        normalized.append(loaded)
    recomputed = summarize_evaluators(normalized)
    if recomputed != summary:
        raise RoundError(
            "portable verdict summary does not match evaluator_results "
            f"(got {summary!r}, expected {recomputed!r})"
        )
    return {
        "schema_version": 1,
        "run_id": run_id.strip(),
        "task_id": task_id.strip(),
        "target_label": target_label.strip(),
        "summary": summary,
        "evaluator_results": normalized,
    }


def validate_harness_eval_verdict_file(path: Path) -> dict[str, Any]:
    raw = json.loads(path.read_text(encoding="utf-8"))
    return validate_harness_eval_verdict_portable(raw)