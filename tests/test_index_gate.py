"""Capability index gating."""

from __future__ import annotations

import json
from pathlib import Path

from rsi_lab.index_gate import gate_capability_index

ROOT = Path(__file__).resolve().parents[1]
SKETCH = ROOT / "examples" / "capability_index" / "sketch.json"


def test_sketch_index_ships() -> None:
    raw = json.loads(SKETCH.read_text(encoding="utf-8"))
    receipt = gate_capability_index(raw)
    assert receipt["decision"] == "ship"