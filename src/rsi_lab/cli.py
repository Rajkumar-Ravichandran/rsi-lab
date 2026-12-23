"""Command-line interface for rsi-lab."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .export import export_eval_verdict
from .portable_validate import (
    validate_capability_index_file,
    validate_gate_receipt_file,
    validate_harness_eval_verdict_file,
)
from .index_gate import gate_capability_index
from .retention import load_rounds_from_dir, validate_chain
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


def _cmd_gate_index(args: argparse.Namespace) -> int:
    raw = json.loads(Path(args.path).read_text(encoding="utf-8"))
    receipt = gate_capability_index(raw)
    print(json.dumps(receipt, indent=2 if args.pretty else None))
    return 0 if receipt["decision"] == "ship" else 1


def _cmd_validate_index(args: argparse.Namespace) -> int:
    doc = validate_capability_index_file(Path(args.path))
    print(json.dumps({"status": "ok", "as_of": doc["as_of"], "metrics": len(doc["metrics"])}))
    return 0


def _cmd_validate_receipt(args: argparse.Namespace) -> int:
    doc = validate_gate_receipt_file(Path(args.path))
    print(json.dumps({"status": "ok", "decision": doc["decision"], "passed": doc["passed"]}))
    return 0


def _cmd_export_verdict(args: argparse.Namespace) -> int:
    raw = json.loads(Path(args.path).read_text(encoding="utf-8"))
    portable = export_eval_verdict(raw)
    text = json.dumps(portable, indent=2, sort_keys=True) + "\n"
    if args.out:
        Path(args.out).write_text(text, encoding="utf-8")
    else:
        print(text, end="")
    print(json.dumps({"status": "ok", "run_id": portable["run_id"]}), file=sys.stderr)
    return 0


def _cmd_validate_export(args: argparse.Namespace) -> int:
    doc = validate_harness_eval_verdict_file(Path(args.path))
    print(
        json.dumps(
            {
                "status": "ok",
                "run_id": doc["run_id"],
                "task_id": doc["task_id"],
                "total_evaluators": doc["summary"]["total_evaluators"],
            }
        )
    )
    return 0


def _cmd_validate_chain(args: argparse.Namespace) -> int:
    directory = Path(args.directory)
    rounds = load_rounds_from_dir(directory)
    errors = validate_chain(rounds)
    if errors:
        for err in errors:
            print(err, file=sys.stderr)
        return 1
    print(json.dumps({"status": "ok", "rounds": len(rounds)}))
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="rsi-lab",
        description="Checkable harness RSI: rounds, retention, eval export, and gates.",
    )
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

    p_ex = sub.add_parser(
        "export-verdict",
        help="export portable harness eval verdict JSON from round.eval_verdict",
    )
    p_ex.add_argument("path", help="round JSON path")
    p_ex.add_argument("--out", type=Path, help="write export JSON (default stdout)")
    p_ex.set_defaults(func=_cmd_export_verdict)

    p_vx = sub.add_parser(
        "validate-export",
        help="validate portable harness eval verdict JSON against schemas/",
    )
    p_vx.add_argument("path", help="exported portable verdict JSON")
    p_vx.set_defaults(func=_cmd_validate_export)

    p_chain = sub.add_parser(
        "validate-chain",
        help="validate parent_run_id linkage in a directory of round JSON files",
    )
    p_chain.add_argument("directory")
    p_chain.set_defaults(func=_cmd_validate_chain)

    p_gix = sub.add_parser("gate-index", help="ship or hold for a capability index snapshot")
    p_gix.add_argument("path")
    p_gix.add_argument("--pretty", action="store_true")
    p_gix.set_defaults(func=_cmd_gate_index)

    p_idx = sub.add_parser("validate-index", help="validate a capability index snapshot")
    p_idx.add_argument("path", help="capability index JSON (schemas/capability_index.v1.json)")
    p_idx.set_defaults(func=_cmd_validate_index)

    p_vr = sub.add_parser(
        "validate-receipt",
        help="validate gate-round or gate-index receipt JSON (schemas/gate_receipt.v1.json)",
    )
    p_vr.add_argument("path")
    p_vr.set_defaults(func=_cmd_validate_receipt)

    args = parser.parse_args(argv)
    try:
        return args.func(args)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())