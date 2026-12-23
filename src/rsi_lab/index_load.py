"""Load capability index snapshots (schema_version 1)."""

from __future__ import annotations

from typing import Any

from .errors import RoundError


def load_capability_index(raw: Any) -> dict[str, Any]:
    if not isinstance(raw, dict):
        raise RoundError("capability_index must be an object")
    if type(raw.get("schema_version")) is not int or raw["schema_version"] != 1:
        raise RoundError("capability_index.schema_version must be 1")
    as_of = raw.get("as_of")
    if not isinstance(as_of, str) or not as_of.strip():
        raise RoundError("capability_index.as_of must be a non-empty string")
    metrics = raw.get("metrics")
    if not isinstance(metrics, list):
        raise RoundError("capability_index.metrics must be an array")
    normalized: list[dict[str, Any]] = []
    for index, row in enumerate(metrics, start=1):
        where = f"capability_index.metrics[{index}]"
        if not isinstance(row, dict):
            raise RoundError(f"{where} must be an object")
        mid = row.get("id")
        if not isinstance(mid, str) or not mid.strip():
            raise RoundError(f"{where}.id must be a non-empty string")
        verifier = row.get("verifier_command")
        if not isinstance(verifier, str) or not verifier.strip():
            raise RoundError(f"{where}.verifier_command must be a non-empty string")
        value = row.get("value")
        if value is not None and not isinstance(value, (str, int, float, bool)):
            raise RoundError(f"{where}.value must be scalar when set")
        normalized.append(
            {
                "id": mid.strip(),
                "value": value,
                "verifier_command": verifier.strip(),
                "retire_after": row.get("retire_after"),
            }
        )
    return {"schema_version": 1, "as_of": as_of.strip(), "metrics": normalized}