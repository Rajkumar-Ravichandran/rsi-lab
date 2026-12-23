"""Capability index snapshots must satisfy schemas/capability_index.v1.json."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from rsi_lab.errors import RoundError
from rsi_lab.portable_validate import validate_capability_index_portable

ROOT = Path(__file__).resolve().parents[1]
SKETCH = ROOT / "examples" / "capability_index" / "sketch.json"


def test_sketch_index_validates() -> None:
    doc = json.loads(SKETCH.read_text(encoding="utf-8"))
    out = validate_capability_index_portable(doc)
    assert out["as_of"] == "2026-12-23"
    assert len(out["metrics"]) == 2


def test_rejects_unknown_top_level_key() -> None:
    doc = json.loads(SKETCH.read_text(encoding="utf-8"))
    doc["notes"] = "extra"
    with pytest.raises(RoundError, match="unknown keys"):
        validate_capability_index_portable(doc)


def test_rejects_duplicate_metric_id() -> None:
    doc = json.loads(SKETCH.read_text(encoding="utf-8"))
    doc["metrics"].append(dict(doc["metrics"][0]))
    with pytest.raises(RoundError, match="duplicate metric"):
        validate_capability_index_portable(doc)