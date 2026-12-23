"""Grade practice rounds: ship, hold, or abstain_review."""

from __future__ import annotations

from typing import Any, Literal

from .eval_verdict import eval_block_has_required_failure
from .round_load import load_round

Decision = Literal["ship", "hold", "abstain_review"]
_MIN_FALSIFIER_LEN = 12


def _checkable_url(url: str) -> bool:
    u = url.strip()
    if u.startswith("https://") or u.startswith("http://"):
        return True
    if u.startswith("examples/") or u.startswith("docs/") or u.startswith("scripts/"):
        return True
    return u.startswith("/") and not u.startswith("//")


def gate_round(raw: Any) -> dict[str, Any]:
    """Return gate receipt with decision and reasons."""
    try:
        doc = load_round(raw)
    except ValueError as exc:
        return {
            "decision": "hold",
            "passed": False,
            "reasons": [str(exc)],
        }

    reasons: list[str] = []
    weak = doc["weak_link"]
    if not weak["decision"]:
        reasons.append("weak_link.decision is required for ship")
    elif len(weak["decision"]) < 8:
        reasons.append("weak_link.decision too short to be actionable (min 8 chars)")
    if not weak["falsifier"]:
        reasons.append("weak_link.falsifier is required for ship")
    elif len(weak["falsifier"]) < _MIN_FALSIFIER_LEN:
        reasons.append(f"weak_link.falsifier must be at least {_MIN_FALSIFIER_LEN} characters")

    cap = doc["capability_delta"]
    evidence = cap["evidence_url"]
    if not evidence:
        if not reasons:
            return {
                "decision": "abstain_review",
                "passed": False,
                "reasons": ["capability_delta.evidence_url missing; claim-only round"],
                "week": doc["week"],
                "run_id": doc["run_id"],
            }
        reasons.append("capability_delta.evidence_url missing")
    elif not _checkable_url(evidence):
        reasons.append("capability_delta.evidence_url must be http(s) or repo-relative path")

    if cap["evidence_kind"] is None and evidence:
        reasons.append("capability_delta.evidence_kind should be set when evidence_url is present")

    eval_gate: str | None = None
    if doc.get("eval_verdict"):
        if eval_block_has_required_failure(doc["eval_verdict"]):
            reasons.append("eval_verdict has required evaluator failure or inconclusive")
            eval_gate = "hold"

    if reasons:
        receipt: dict[str, Any] = {
            "decision": "hold",
            "passed": False,
            "reasons": reasons,
            "week": doc["week"],
            "run_id": doc["run_id"],
        }
        if eval_gate:
            receipt["eval_gate"] = eval_gate
        return receipt

    return {
        "decision": "ship",
        "passed": True,
        "reasons": [],
        "week": doc["week"],
        "run_id": doc["run_id"],
        "cycle_phase": doc["cycle_phase"],
    }