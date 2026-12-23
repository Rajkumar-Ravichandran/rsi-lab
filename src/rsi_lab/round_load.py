"""Load and validate RSI week round documents (schema_version 1)."""

from __future__ import annotations

import re
from typing import Any

from .errors import RoundError

_WEEK_RE = re.compile(r"^\d{4}-W\d{2}$")
_EVIDENCE_KINDS = frozenset({"pr", "artifact", "demo", "teach"})


def _require_str(obj: dict[str, Any], key: str, where: str) -> str:
    value = obj.get(key)
    if not isinstance(value, str) or not value.strip():
        raise RoundError(f"{where}.{key} must be a non-empty string")
    return value.strip()


def _require_obj(value: Any, where: str) -> dict[str, Any]:
    if not isinstance(value, dict):
        raise RoundError(f"{where} must be an object")
    return value


def load_round(raw: Any) -> dict[str, Any]:
    doc = _require_obj(raw, "round")
    if type(doc.get("schema_version")) is not int or doc["schema_version"] != 1:
        raise RoundError("round.schema_version must be 1")
    week = _require_str(doc, "week", "round")
    if not _WEEK_RE.match(week):
        raise RoundError("round.week must match YYYY-Www")
    run_id = _require_str(doc, "run_id", "round")

    capability = _require_obj(doc.get("capability_delta"), "round.capability_delta")
    cap_claim = _require_str(capability, "claim", "round.capability_delta")
    cap_evidence = capability.get("evidence_url")
    if cap_evidence is not None and not isinstance(cap_evidence, str):
        raise RoundError("round.capability_delta.evidence_url must be a string when set")
    cap_kind = capability.get("evidence_kind")
    if cap_kind is not None:
        if cap_kind not in _EVIDENCE_KINDS:
            raise RoundError(f"round.capability_delta.evidence_kind must be one of {_EVIDENCE_KINDS}")

    asset = _require_obj(doc.get("durable_asset"), "round.durable_asset")
    asset_uri = _require_str(asset, "uri", "round.durable_asset")
    asset_summary = _require_str(asset, "summary", "round.durable_asset")

    automation = _require_obj(doc.get("automation_delta"), "round.automation_delta")
    auto_artifact = _require_str(automation, "artifact", "round.automation_delta")
    auto_shortens = _require_str(automation, "shortens", "round.automation_delta")

    weak = _require_obj(doc.get("weak_link"), "round.weak_link")
    weak_q = _require_str(weak, "question", "round.weak_link")
    weak_decision = weak.get("decision")
    weak_falsifier = weak.get("falsifier")
    if weak_decision is not None and not isinstance(weak_decision, str):
        raise RoundError("round.weak_link.decision must be a string when set")
    if weak_falsifier is not None and not isinstance(weak_falsifier, str):
        raise RoundError("round.weak_link.falsifier must be a string when set")

    return {
        "schema_version": 1,
        "week": week,
        "run_id": run_id,
        "capability_delta": {
            "claim": cap_claim,
            "evidence_url": (cap_evidence or "").strip(),
            "evidence_kind": cap_kind,
        },
        "durable_asset": {"uri": asset_uri, "summary": asset_summary},
        "automation_delta": {"artifact": auto_artifact, "shortens": auto_shortens},
        "weak_link": {
            "question": weak_q,
            "decision": (weak_decision or "").strip(),
            "falsifier": (weak_falsifier or "").strip(),
        },
    }


def load_round_file(path: str) -> dict[str, Any]:
    import json
    from pathlib import Path

    text = Path(path).read_text(encoding="utf-8")
    return load_round(json.loads(text))