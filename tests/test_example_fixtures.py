"""Every checked-in practice fixture must validate and match documented gate decisions."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from rsi_lab.round_gate import gate_round
from rsi_lab.round_load import load_round_file

ROOT = Path(__file__).resolve().parents[1]
ROUNDS = ROOT / "examples" / "rounds"
CHAIN = ROOT / "examples" / "chain"

_ROUND_EXPECTATIONS: list[tuple[str, str]] = [
    ("week-sketch-complete.json", "ship"),
    ("week-sketch-incomplete.json", "hold"),
    ("week-sketch-abstain.json", "abstain_review"),
    ("week-sketch-eval-hold.json", "hold"),
]


@pytest.mark.parametrize("filename,expected", _ROUND_EXPECTATIONS)
def test_sketch_round_gates(filename: str, expected: str) -> None:
    path = ROUNDS / filename
    load_round_file(path)
    receipt = gate_round(json.loads(path.read_text(encoding="utf-8")))
    assert receipt["decision"] == expected, receipt


@pytest.mark.parametrize("path", sorted(CHAIN.glob("*.json")))
def test_chain_rounds_validate(path: Path) -> None:
    load_round_file(path)