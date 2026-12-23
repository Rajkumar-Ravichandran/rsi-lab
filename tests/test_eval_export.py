"""Export portable eval verdict from practice rounds."""

from __future__ import annotations

import json
from pathlib import Path

from rsi_lab.export import export_eval_verdict

ROOT = Path(__file__).resolve().parents[1]
CHAIN_CONTINUE = ROOT / "examples" / "chain" / "2026-W11-continue.json"
GOLDEN_SHIP = ROOT / "examples" / "exports" / "verdict-from-chain-golden.json"
HOLD_ROUND = ROOT / "examples" / "rounds" / "week-sketch-eval-hold.json"
GOLDEN_HOLD = ROOT / "examples" / "exports" / "verdict-eval-hold-golden.json"


def test_export_matches_golden() -> None:
    raw = json.loads(CHAIN_CONTINUE.read_text(encoding="utf-8"))
    exported = export_eval_verdict(raw)
    expected = json.loads(GOLDEN_SHIP.read_text(encoding="utf-8"))
    assert exported == expected


def test_export_hold_matches_golden() -> None:
    raw = json.loads(HOLD_ROUND.read_text(encoding="utf-8"))
    exported = export_eval_verdict(raw)
    expected = json.loads(GOLDEN_HOLD.read_text(encoding="utf-8"))
    assert exported == expected