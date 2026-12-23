"""Golden gate receipts and validate-receipt CLI."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

from rsi_lab.index_gate import gate_capability_index
from rsi_lab.portable_validate import validate_gate_receipt
from rsi_lab.round_gate import gate_round

ROOT = Path(__file__).resolve().parents[1]


def test_gate_round_hold_requires_reasons() -> None:
    broken = {"decision": "hold", "passed": False, "reasons": []}
    try:
        validate_gate_receipt(broken)
    except ValueError as exc:
        assert "reasons" in str(exc)
    else:
        raise AssertionError("expected validation failure")


def test_cli_validate_receipt_on_live_gates(tmp_path: Path) -> None:
    complete = json.loads((ROOT / "examples/rounds/week-sketch-complete.json").read_text())
    receipt = gate_round(complete)
    path = tmp_path / "receipt.json"
    path.write_text(json.dumps(receipt), encoding="utf-8")
    proc = subprocess.run(
        [sys.executable, "-m", "rsi_lab", "validate-receipt", str(path)],
        cwd=ROOT,
        env={**dict(__import__("os").environ), "PYTHONPATH": str(ROOT / "src")},
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 0, proc.stderr
    index_raw = json.loads((ROOT / "examples/capability_index/sketch.json").read_text())
    validate_gate_receipt(gate_capability_index(index_raw))