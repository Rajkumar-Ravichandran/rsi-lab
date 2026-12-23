"""Gate receipts from gate-round / gate-index share a stable shape."""

from __future__ import annotations

import json
from pathlib import Path

from rsi_lab.index_gate import gate_capability_index
from rsi_lab.portable_validate import validate_gate_receipt
from rsi_lab.round_gate import gate_round

ROOT = Path(__file__).resolve().parents[1]


def test_round_gate_receipts_validate() -> None:
    complete = json.loads((ROOT / "examples/rounds/week-sketch-complete.json").read_text())
    hold = json.loads((ROOT / "examples/rounds/week-sketch-eval-hold.json").read_text())
    for receipt in (gate_round(complete), gate_round(hold)):
        validate_gate_receipt(receipt)


def test_index_gate_receipt_validates() -> None:
    raw = json.loads((ROOT / "examples/capability_index/sketch.json").read_text())
    validate_gate_receipt(gate_capability_index(raw))