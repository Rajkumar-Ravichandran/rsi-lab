"""Load and validate RSI week round documents (schema_version 1)."""

from __future__ import annotations

import re
from typing import Any

from .errors import RoundError
from .eval_verdict import load_eval_verdict_block
from .retention import load_retention_block

_WEEK_RE = re.compile(r"^\d{4}-W\d{2}$")
_EVIDENCE_KINDS = frozenset({"pr", "artifact", "demo", "teach"})
_CYCLE_PHASES = frozenset({"propose", "execute", "evaluate", "retain", "full"})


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

    cycle_phase = doc.get("cycle_phase", "full")
    if cycle_phase not in _CYCLE_PHASES:
        raise RoundError(f"round.cycle_phase must be one of {_CYCLE_PHASES}")

    capability = _require_obj(doc.get("capability_delta"), "round.capability_delta")
    cap_claim = _require_str(capability, "claim", "round.capability_delta")
    cap_evidence = capability.get("evidence_url")
    if cap_evidence is not None and not isinstance(cap_evidence, str):
        raise RoundError("round.capability_delta.evidence_url must be a string when set")
    cap_kind = capability.get("evidence_kind")
    if cap_kind is not None and cap_kind not in _EVIDENCE_KINDS:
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

    eval_verdict = None
    if doc.get("eval_verdict") is not None:
        eval_verdict = load_eval_verdict_block(doc["eval_verdict"])

    retention = load_retention_block(doc.get("retention"))

    learned = doc.get("learned", [])
    if learned is not None:
        if not isinstance(learned, list):
            raise RoundError("round.learned must be an array when set")
        for index, item in enumerate(learned, start=1):
            if not isinstance(item, str) or not item.strip():
                raise RoundError(f"round.learned[{index}] must be a non-empty string")

    out: dict[str, Any] = {
        "schema_version": 1,
        "week": week,
        "run_id": run_id,
        "cycle_phase": cycle_phase,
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
    if eval_verdict is not None:
        out["eval_verdict"] = eval_verdict
    if retention is not None:
        out["retention"] = retention
    if learned:
        out["learned"] = [s.strip() for s in learned]
    return out


def load_round_file(path: str) -> dict[str, Any]:
    import json
    from pathlib import Path

    text = Path(path).read_text(encoding="utf-8")
    return load_round(json.loads(text))