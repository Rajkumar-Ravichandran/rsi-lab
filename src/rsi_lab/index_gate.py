"""Gate capability index snapshots for monthly recalibration discipline."""

from __future__ import annotations

from typing import Any, Literal

from .index_load import load_capability_index

IndexDecision = Literal["ship", "hold"]


def gate_capability_index(raw: Any) -> dict[str, Any]:
    try:
        doc = load_capability_index(raw)
    except ValueError as exc:
        return {"decision": "hold", "passed": False, "reasons": [str(exc)]}

    reasons: list[str] = []
    if not doc["metrics"]:
        reasons.append("capability_index.metrics must not be empty")
    ids_seen: set[str] = set()
    for row in doc["metrics"]:
        if row["id"] in ids_seen:
            reasons.append(f"duplicate metric id {row['id']!r}")
        ids_seen.add(row["id"])

    if reasons:
        return {
            "decision": "hold",
            "passed": False,
            "reasons": reasons,
            "as_of": doc["as_of"],
        }
    return {
        "decision": "ship",
        "passed": True,
        "reasons": [],
        "as_of": doc["as_of"],
        "metric_count": len(doc["metrics"]),
    }