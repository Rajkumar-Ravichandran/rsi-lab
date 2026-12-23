"""Grade practice rounds: ship, hold, or abstain_review."""

from __future__ import annotations

from typing import Any, Literal

from .round_load import load_round

Decision = Literal["ship", "hold", "abstain_review"]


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
    if not weak["falsifier"]:
        reasons.append("weak_link.falsifier is required for ship")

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

    if reasons:
        return {
            "decision": "hold",
            "passed": False,
            "reasons": reasons,
            "week": doc["week"],
            "run_id": doc["run_id"],
        }

    return {
        "decision": "ship",
        "passed": True,
        "reasons": [],
        "week": doc["week"],
        "run_id": doc["run_id"],
    }