"""Prevent accidental commit of pytest bytecode under tests/."""

from __future__ import annotations

import subprocess
from pathlib import Path


def test_tests_pycache_not_tracked() -> None:
    root = Path(__file__).resolve().parents[1]
    proc = subprocess.run(
        ["git", "ls-files", "tests/__pycache__"],
        cwd=root,
        capture_output=True,
        text=True,
        check=False,
    )
    tracked = [line for line in proc.stdout.splitlines() if line.strip()]
    assert tracked == [], tracked


def test_no_github_actions_workflows_are_present() -> None:
    root = Path(__file__).resolve().parents[1]
    workflow_dir = root / ".github" / "workflows"
    workflows = list(workflow_dir.glob("**/*")) if workflow_dir.exists() else []
    files = [path for path in workflows if path.is_file()]
    assert files == [], files
