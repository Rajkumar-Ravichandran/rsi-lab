"""Command-line interface for rsi-lab."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .index_load import load_capability_index
from .round_gate import gate_round
from .round_load import load_round_file


def _cmd_validate_round(args: argparse.Namespace) -> int:
    doc = load_round_file(args.path)
    print(json.dumps({"status": "ok", "week": doc["week"], "run_id": doc["run_id"]}))
    return 0


def _cmd_gate_round(args: argparse.Namespace) -> int:
    raw = json.loads(Path(args.path).read_text(encoding="utf-8"))
    receipt = gate_round(raw)
    print(json.dumps(receipt, indent=2 if args.pretty else None))
    if receipt["decision"] == "ship":
        return 0
    if receipt["decision"] == "abstain_review" and args.allow_abstain:
        return 0
    return 1


def _cmd_validate_index(args: argparse.Namespace) -> int:
    raw = json.loads(Path(args.path).read_text(encoding="utf-8"))
    doc = load_capability_index(raw)
    print(json.dumps({"status": "ok", "as_of": doc["as_of"], "metrics": len(doc["metrics"])}))
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="rsi-lab", description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)

    p_val = sub.add_parser("validate-round", help="validate a week round JSON file")
    p_val.add_argument("path")
    p_val.set_defaults(func=_cmd_validate_round)

    p_gate = sub.add_parser("gate-round", help="ship / hold / abstain_review for a practice round")
    p_gate.add_argument("path")
    p_gate.add_argument("--pretty", action="store_true")
    p_gate.add_argument(
        "--allow-abstain",
        action="store_true",
        help="exit 0 on abstain_review (default: exit 1)",
    )
    p_gate.set_defaults(func=_cmd_gate_round)

    p_idx = sub.add_parser("validate-index", help="validate a capability index snapshot")
    p_idx.add_argument("path")
    p_idx.set_defaults(func=_cmd_validate_index)

    args = parser.parse_args(argv)
    try:
        return args.func(args)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())