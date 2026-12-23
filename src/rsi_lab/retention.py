"""Validate multi-week retention chains (parent_run_id linkage)."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .errors import RoundError


def load_retention_block(raw: Any) -> dict[str, Any] | None:
    if raw is None:
        return None
    if not isinstance(raw, dict):
        raise RoundError("round.retention must be an object when set")
    parent = raw.get("parent_run_id")
    if parent is not None and (not isinstance(parent, str) or not parent.strip()):
        raise RoundError("round.retention.parent_run_id must be a non-empty string when set")
    promoted = raw.get("promoted_assets", [])
    if not isinstance(promoted, list):
        raise RoundError("round.retention.promoted_assets must be an array when set")
    for index, item in enumerate(promoted, start=1):
        if not isinstance(item, str) or not item.strip():
            raise RoundError(f"round.retention.promoted_assets[{index}] must be a non-empty string")
    inherited = raw.get("automation_inherited", [])
    if not isinstance(inherited, list):
        raise RoundError("round.retention.automation_inherited must be an array when set")
    for index, item in enumerate(inherited, start=1):
        if not isinstance(item, str) or not item.strip():
            raise RoundError(f"round.retention.automation_inherited[{index}] must be a non-empty string")
    return {
        "parent_run_id": (parent or "").strip() or None,
        "promoted_assets": [s.strip() for s in promoted],
        "automation_inherited": [s.strip() for s in inherited],
    }


def validate_chain(rounds: list[dict[str, Any]]) -> list[str]:
    """Return list of errors; empty means chain is valid."""
    errors: list[str] = []
    by_id: dict[str, dict[str, Any]] = {}
    for doc in rounds:
        by_id[doc["run_id"]] = doc
    for doc in rounds:
        retention = doc.get("retention")
        if not retention or not retention.get("parent_run_id"):
            continue
        parent_id = retention["parent_run_id"]
        if parent_id not in by_id:
            errors.append(f"{doc['run_id']}: parent_run_id {parent_id!r} not found in chain")
            continue
        parent = by_id[parent_id]
        if parent["week"] >= doc["week"]:
            errors.append(
                f"{doc['run_id']}: parent week {parent['week']} must precede child week {doc['week']}"
            )
    return errors


def load_rounds_from_dir(directory: Path) -> list[dict[str, Any]]:
    from .round_load import load_round

    docs: list[dict[str, Any]] = []
    for path in sorted(directory.glob("*.json")):
        raw = json.loads(path.read_text(encoding="utf-8"))
        docs.append(load_round(raw))
    return docs