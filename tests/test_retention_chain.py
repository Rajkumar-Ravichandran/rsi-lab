"""Retention chain validation."""

from __future__ import annotations

from pathlib import Path

from rsi_lab.retention import load_rounds_from_dir, validate_chain

ROOT = Path(__file__).resolve().parents[1]
CHAIN = ROOT / "examples" / "chain"


def test_example_chain_valid() -> None:
    rounds = load_rounds_from_dir(CHAIN)
    assert len(rounds) == 2
    assert validate_chain(rounds) == []


def test_broken_parent_detected() -> None:
    rounds = load_rounds_from_dir(CHAIN)
    broken = [dict(r) for r in rounds]
    broken[1]["retention"] = {"parent_run_id": "missing-parent"}
    errors = validate_chain(broken)
    assert any("not found" in e for e in errors)