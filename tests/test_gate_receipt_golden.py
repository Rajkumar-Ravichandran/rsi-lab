"""Checked-in gate receipts are stable contracts for external integrators."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from rsi_lab.index_gate import gate_capability_index
from rsi_lab.portable_validate import validate_gate_receipt
from rsi_lab.round_gate import gate_round

ROOT = Path(__file__).resolve().parents[1]
RECEIPTS = ROOT / "examples" / "receipts"

_ROUND_GOLDENS: list[tuple[str, str]] = [
    ("week-sketch-complete.json", "round-week-sketch-complete-golden.json"),
    ("week-sketch-eval-hold.json", "round-week-sketch-eval-hold-golden.json"),
    ("week-sketch-abstain.json", "round-week-sketch-abstain-golden.json"),
    ("week-sketch-incomplete.json", "round-week-sketch-incomplete-golden.json"),
]


@pytest.mark.parametrize("round_file,golden_file", _ROUND_GOLDENS)
def test_round_gate_matches_golden(round_file: str, golden_file: str) -> None:
    raw = json.loads((ROOT / "examples" / "rounds" / round_file).read_text(encoding="utf-8"))
    receipt = gate_round(raw)
    expected = json.loads((RECEIPTS / golden_file).read_text(encoding="utf-8"))
    assert receipt == expected


def test_index_gate_matches_golden() -> None:
    raw = json.loads((ROOT / "examples" / "capability_index" / "sketch.json").read_text(encoding="utf-8"))
    receipt = gate_capability_index(raw)
    expected = json.loads((RECEIPTS / "index-capability-sketch-golden.json").read_text(encoding="utf-8"))
    assert receipt == expected


@pytest.mark.parametrize("golden_file", sorted(p.name for p in RECEIPTS.glob("*.json")))
def test_golden_receipt_files_validate(golden_file: str) -> None:
    raw = json.loads((RECEIPTS / golden_file).read_text(encoding="utf-8"))
    validate_gate_receipt(raw)