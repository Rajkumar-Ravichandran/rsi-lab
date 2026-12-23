"""Portfolio discover bridge when TRACEBENCH_ROOT is set (optional CI job)."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
TB = Path(os.environ.get("TRACEBENCH_ROOT", ROOT.parent / "TraceBench"))


def _discover_decision(portable: dict) -> str:
    import tempfile

    env = {**os.environ, "PYTHONPATH": str(TB / "src")}
    with tempfile.TemporaryDirectory() as tmp:
        portable_path = Path(tmp) / "portable.json"
        discover_path = Path(tmp) / "discover.json"
        receipt_path = Path(tmp) / "receipt.json"
        portable_path.write_text(json.dumps(portable), encoding="utf-8")
        for cmd in (
            [
                sys.executable,
                "-m",
                "tracebench",
                "harness-eval-verdict-discover-import",
                str(portable_path),
                "--json-out",
                str(discover_path),
            ],
            [
                sys.executable,
                "-m",
                "tracebench",
                "discover-ship-gate",
                str(discover_path),
                "--json-out",
                str(receipt_path),
            ],
        ):
            proc = subprocess.run(cmd, cwd=TB, env=env, capture_output=True, text=True)
            assert proc.returncode in (0, 1), proc.stderr or proc.stdout
        return json.loads(receipt_path.read_text(encoding="utf-8"))["decision"]


@pytest.mark.skipif(
    not (TB / "src" / "tracebench").is_dir(),
    reason="TraceBench checkout missing (set TRACEBENCH_ROOT)",
)
def _export_round(path: Path, out: Path) -> dict:
    proc = subprocess.run(
        [
            sys.executable,
            "-m",
            "rsi_lab",
            "export-verdict",
            str(path),
            "--out",
            str(out),
        ],
        cwd=ROOT,
        env={**os.environ, "PYTHONPATH": str(ROOT / "src")},
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 0, proc.stderr
    return json.loads(out.read_text(encoding="utf-8"))


@pytest.mark.skipif(
    not (TB / "src" / "tracebench").is_dir(),
    reason="TraceBench checkout missing (set TRACEBENCH_ROOT)",
)
def test_chain_export_discover_ships(tmp_path: Path) -> None:
    portable = _export_round(ROOT / "examples/chain/2026-W11-continue.json", tmp_path / "p.json")
    assert _discover_decision(portable) == "ship"


@pytest.mark.skipif(
    not (TB / "src" / "tracebench").is_dir(),
    reason="TraceBench checkout missing (set TRACEBENCH_ROOT)",
)
def test_eval_hold_export_discover_holds(tmp_path: Path) -> None:
    portable = _export_round(
        ROOT / "examples/rounds/week-sketch-eval-hold.json", tmp_path / "p.json"
    )
    assert _discover_decision(portable) == "hold"