"""Structural validation for rounds and capability index."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from rsi_lab.index_load import load_capability_index
from rsi_lab.round_load import load_round

ROOT = Path(__file__).resolve().parents[1]


def test_load_complete_round() -> None:
    raw = json.loads((ROOT / "examples/rounds/week-sketch-complete.json").read_text())
    doc = load_round(raw)
    assert doc["week"] == "2026-W01"


def test_load_capability_index_sketch() -> None:
    raw = json.loads((ROOT / "examples/capability_index/sketch.json").read_text())
    doc = load_capability_index(raw)
    assert len(doc["metrics"]) == 2


def test_invalid_week_raises() -> None:
    with pytest.raises(ValueError, match="week"):
        load_round(
            {
                "schema_version": 1,
                "week": "bad",
                "run_id": "x",
                "capability_delta": {"claim": "c"},
                "durable_asset": {"uri": "u", "summary": "s"},
                "automation_delta": {"artifact": "a", "shortens": "s"},
                "weak_link": {"question": "q"},
            }
        )