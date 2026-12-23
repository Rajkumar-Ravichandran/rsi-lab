"""Export portable artifacts from practice rounds."""

from __future__ import annotations

from typing import Any

from .eval_verdict import portable_verdict_from_block
from .round_load import load_round


def export_eval_verdict(raw: Any) -> dict[str, Any]:
    doc = load_round(raw)
    block = doc.get("eval_verdict")
    if block is None:
        raise ValueError("round has no eval_verdict block to export")
    return portable_verdict_from_block(run_id=doc["run_id"], block=block)