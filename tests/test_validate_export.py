"""Portable export JSON must satisfy harness_eval_verdict_portable.v1 schema."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from rsi_lab.export import export_eval_verdict
from rsi_lab.errors import RoundError
from rsi_lab.portable_validate import validate_harness_eval_verdict_portable

ROOT = Path(__file__).resolve().parents[1]
GOLDEN_SHIP = ROOT / "examples" / "exports" / "verdict-from-chain-golden.json"
GOLDEN_HOLD = ROOT / "examples" / "exports" / "verdict-eval-hold-golden.json"
HOLD_ROUND = ROOT / "examples" / "rounds" / "week-sketch-eval-hold.json"


@pytest.mark.parametrize("path", [GOLDEN_SHIP, GOLDEN_HOLD])
def test_golden_exports_validate(path: Path) -> None:
    doc = json.loads(path.read_text(encoding="utf-8"))
    validate_harness_eval_verdict_portable(doc)


def test_fresh_export_matches_schema() -> None:
    raw = json.loads(HOLD_ROUND.read_text(encoding="utf-8"))
    portable = export_eval_verdict(raw)
    validate_harness_eval_verdict_portable(portable)


def test_rejects_extra_top_level_key() -> None:
    doc = json.loads(GOLDEN_SHIP.read_text(encoding="utf-8"))
    doc["extra"] = True
    with pytest.raises(RoundError):
        validate_harness_eval_verdict_portable(doc)