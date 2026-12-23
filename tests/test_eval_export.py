"""Export portable eval verdict from practice rounds."""

from __future__ import annotations

import json
from pathlib import Path

from rsi_lab.export import export_eval_verdict

ROOT = Path(__file__).resolve().parents[1]
CHAIN_CONTINUE = ROOT / "examples" / "chain" / "2026-W11-continue.json"
GOLDEN = ROOT / "examples" / "exports" / "verdict-from-chain-golden.json"


def test_export_matches_golden() -> None:
    raw = json.loads(CHAIN_CONTINUE.read_text(encoding="utf-8"))
    exported = export_eval_verdict(raw)
    expected = json.loads(GOLDEN.read_text(encoding="utf-8"))
    assert exported == expected