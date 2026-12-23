"""Gate decisions on sketch rounds."""

from __future__ import annotations

import json
from pathlib import Path

from rsi_lab.round_gate import gate_round

ROOT = Path(__file__).resolve().parents[1]
ROUNDS = ROOT / "examples" / "rounds"


def _load(name: str) -> dict:
    return json.loads((ROUNDS / name).read_text(encoding="utf-8"))


def test_complete_round_ships() -> None:
    receipt = gate_round(_load("week-sketch-complete.json"))
    assert receipt["decision"] == "ship"
    assert receipt["passed"] is True


def test_incomplete_round_holds() -> None:
    receipt = gate_round(_load("week-sketch-incomplete.json"))
    assert receipt["decision"] == "hold"
    assert receipt["passed"] is False


def test_claim_only_abstain_review() -> None:
    receipt = gate_round(_load("week-sketch-abstain.json"))
    assert receipt["decision"] == "abstain_review"
    assert receipt["passed"] is False


def test_eval_verdict_forces_hold() -> None:
    receipt = gate_round(_load("week-sketch-eval-hold.json"))
    assert receipt["decision"] == "hold"
    assert receipt.get("eval_gate") == "hold"