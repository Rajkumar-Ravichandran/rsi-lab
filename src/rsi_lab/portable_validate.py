"""Validate portable export JSON (aligned with TraceBench harness-eval-verdict import)."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .errors import RoundError
from .eval_verdict import _EVAL_STATUSES, load_evaluator_row, summarize_evaluators
from .index_load import load_capability_index

_INDEX_TOP_KEYS = frozenset({"schema_version", "as_of", "metrics"})
_INDEX_METRIC_KEYS = frozenset({"id", "value", "verifier_command", "retire_after"})
_GATE_DECISIONS = frozenset({"ship", "hold", "abstain_review"})
_GATE_RECEIPT_KEYS = frozenset({
    "decision",
    "passed",
    "reasons",
    "week",
    "run_id",
    "cycle_phase",
    "as_of",
    "metric_count",
    "eval_gate",
})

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


def validate_capability_index_portable(doc: Any) -> dict[str, Any]:
    """Validate capability index against schemas/capability_index.v1.json (no jsonschema dep)."""
    if not isinstance(doc, dict):
        raise RoundError("capability_index must be a JSON object")
    extra = set(doc) - _INDEX_TOP_KEYS
    if extra:
        raise RoundError(f"capability_index has unknown keys: {sorted(extra)}")
    metrics_raw = doc.get("metrics")
    if isinstance(metrics_raw, list):
        for index, row in enumerate(metrics_raw, start=1):
            where = f"capability_index.metrics[{index}]"
            if not isinstance(row, dict):
                raise RoundError(f"{where} must be an object")
            metric_extra = set(row) - _INDEX_METRIC_KEYS
            if metric_extra:
                raise RoundError(f"{where} has unknown keys: {sorted(metric_extra)}")
            retire = row.get("retire_after")
            if retire is not None and (not isinstance(retire, str) or not retire.strip()):
                raise RoundError(f"{where}.retire_after must be a non-empty string when set")
    normalized = load_capability_index(doc)
    seen: set[str] = set()
    for row in normalized["metrics"]:
        if row["id"] in seen:
            raise RoundError(f"duplicate metric id {row['id']!r}")
        seen.add(row["id"])
    return normalized


def validate_capability_index_file(path: Path) -> dict[str, Any]:
    raw = json.loads(path.read_text(encoding="utf-8"))
    return validate_capability_index_portable(raw)


def validate_gate_receipt(doc: Any) -> dict[str, Any]:
    """Structural check for gate-round / gate-index receipts (schemas/gate_receipt.v1.json)."""
    if not isinstance(doc, dict):
        raise RoundError("gate receipt must be a JSON object")
    extra = set(doc) - _GATE_RECEIPT_KEYS
    if extra:
        raise RoundError(f"gate receipt has unknown keys: {sorted(extra)}")
    decision = doc.get("decision")
    if decision not in _GATE_DECISIONS:
        raise RoundError(f"gate receipt decision must be one of {sorted(_GATE_DECISIONS)}")
    passed = doc.get("passed")
    if type(passed) is not bool:
        raise RoundError("gate receipt passed must be a boolean")
    expected_passed = decision == "ship"
    if passed is not expected_passed:
        raise RoundError(
            f"gate receipt passed must be {expected_passed} when decision is {decision!r}"
        )
    reasons = doc.get("reasons")
    if not isinstance(reasons, list):
        raise RoundError("gate receipt reasons must be an array")
    for index, reason in enumerate(reasons, start=1):
        if not isinstance(reason, str):
            raise RoundError(f"gate receipt reasons[{index}] must be a string")
    if decision != "ship" and not reasons:
        raise RoundError("gate receipt must include reasons when decision is not ship")
    for key in ("week", "run_id", "cycle_phase", "as_of", "eval_gate"):
        val = doc.get(key)
        if val is not None and (not isinstance(val, str) or not val.strip()):
            raise RoundError(f"gate receipt {key} must be a non-empty string when set")
    metric_count = doc.get("metric_count")
    if metric_count is not None and (type(metric_count) is not int or metric_count < 0):
        raise RoundError("gate receipt metric_count must be a non-negative int when set")
    return doc


def validate_gate_receipt_file(path: Path) -> dict[str, Any]:
    raw = json.loads(path.read_text(encoding="utf-8"))
    return validate_gate_receipt(raw)