"""Portable harness eval verdict summaries (schema_version 1)."""

from __future__ import annotations

from typing import Any

from .errors import RoundError

_EVAL_STATUSES = frozenset({"pass", "fail", "inconclusive", "error", "skipped"})
_TERMINAL_FAIL = frozenset({"fail", "error"})


def load_evaluator_row(row: Any, where: str) -> dict[str, Any]:
    if not isinstance(row, dict):
        raise RoundError(f"{where} must be an object")
    eval_id = row.get("evaluator_id")
    status = row.get("status")
    if not isinstance(eval_id, str) or not eval_id.strip():
        raise RoundError(f"{where}.evaluator_id must be a non-empty string")
    if not isinstance(status, str) or status.strip() not in _EVAL_STATUSES:
        raise RoundError(f"{where}.status must be one of {_EVAL_STATUSES}")
    required = row.get("required", True)
    if type(required) is not bool:
        raise RoundError(f"{where}.required must be a boolean when provided")
    out: dict[str, Any] = {
        "evaluator_id": eval_id.strip(),
        "status": status.strip(),
        "required": required,
    }
    explain = row.get("explain")
    if explain is not None:
        if not isinstance(explain, str) or not explain.strip():
            raise RoundError(f"{where}.explain must be a non-empty string when provided")
        out["explain"] = explain.strip()
    return out


def summarize_evaluators(rows: list[dict[str, Any]]) -> dict[str, int]:
    passed = sum(1 for r in rows if r["status"] == "pass")
    failed = sum(1 for r in rows if r["status"] == "fail")
    inconclusive = sum(1 for r in rows if r["status"] in {"inconclusive", "skipped"})
    errors = sum(1 for r in rows if r["status"] == "error")
    return {
        "total_evaluators": len(rows),
        "passed": passed,
        "failed": failed,
        "inconclusive": inconclusive,
        "errors": errors,
    }


def load_eval_verdict_block(raw: Any, *, where: str = "round.eval_verdict") -> dict[str, Any]:
    block = raw
    if not isinstance(block, dict):
        raise RoundError(f"{where} must be an object")
    task_id = block.get("task_id")
    target_label = block.get("target_label")
    if not isinstance(task_id, str) or not task_id.strip():
        raise RoundError(f"{where}.task_id must be a non-empty string")
    if not isinstance(target_label, str) or not target_label.strip():
        raise RoundError(f"{where}.target_label must be a non-empty string")
    results_raw = block.get("evaluator_results")
    if not isinstance(results_raw, list) or not results_raw:
        raise RoundError(f"{where}.evaluator_results must be a non-empty array")
    seen: set[str] = set()
    normalized: list[dict[str, Any]] = []
    for index, row in enumerate(results_raw, start=1):
        loaded = load_evaluator_row(row, f"{where}.evaluator_results[{index}]")
        if loaded["evaluator_id"] in seen:
            raise RoundError(f"duplicate evaluator_id {loaded['evaluator_id']!r}")
        seen.add(loaded["evaluator_id"])
        normalized.append(loaded)
    summary = summarize_evaluators(normalized)
    return {
        "task_id": task_id.strip(),
        "target_label": target_label.strip(),
        "evaluator_results": normalized,
        "summary": summary,
    }


def portable_verdict_from_block(*, run_id: str, block: dict[str, Any]) -> dict[str, Any]:
    return {
        "schema_version": 1,
        "run_id": run_id,
        "task_id": block["task_id"],
        "target_label": block["target_label"],
        "summary": block["summary"],
        "evaluator_results": block["evaluator_results"],
    }


def eval_block_has_required_failure(block: dict[str, Any]) -> bool:
    for row in block["evaluator_results"]:
        if row["required"] and row["status"] in _TERMINAL_FAIL:
            return True
    for row in block["evaluator_results"]:
        if row["required"] and row["status"] == "inconclusive":
            return True
    return False