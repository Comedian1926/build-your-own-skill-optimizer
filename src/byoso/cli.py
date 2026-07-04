from __future__ import annotations

import argparse
import sys
from pathlib import Path

from byoso.loop import judge_rollouts, optimize_skill, run_split, validate_candidate, write_report
from byoso.models import CommandModel, DemoModel, Model
from byoso.storage import latest_run_dir, next_run_dir


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Build Your Own Skill Optimizer teaching CLI.")
    parser.add_argument("--root", default=".", help="Project root. Defaults to current directory.")
    parser.add_argument("--model-command", default=None, help="Optional command that reads a packet from stdin.")

    subparsers = parser.add_subparsers(dest="command", required=True)
    subparsers.add_parser("init", help="Copy starter data and skill into place if needed.")
    demo_parser = subparsers.add_parser("demo-cycle", help="Run train, judge, optimize, validate, and report.")
    demo_parser.add_argument(
        "--model-command",
        default=argparse.SUPPRESS,
        help="Optional command that reads a packet from stdin.",
    )
    subparsers.add_parser("report", help="Write a report for the latest run.")
    return parser


def make_model(command: str | None) -> Model:
    return CommandModel(command) if command else DemoModel()


def init_project(root: Path) -> None:
    data_dir = root / "data"
    skills_dir = root / "skills"
    data_dir.mkdir(exist_ok=True)
    skills_dir.mkdir(exist_ok=True)
    print("starter files are already included in this teaching project")


def demo_cycle(root: Path, model: Model) -> Path:
    run_dir = next_run_dir(root)
    train_rollouts = run_split(root, "train", model, run_dir)
    judge_rollouts(root, "train", model, run_dir, train_rollouts)
    optimize_skill(root, model, run_dir)
    result = validate_candidate(root, model, run_dir)
    report = write_report(run_dir)
    print(f"cycle complete: {result.decision}, current={result.current_avg:.2f}, candidate={result.candidate_avg:.2f}")
    print(f"report: {report}")
    return report


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    parser = build_parser()
    args = parser.parse_args(argv)
    root = Path(args.root).resolve()

    if args.command == "init":
        init_project(root)
        return 0

    model = make_model(args.model_command)

    if args.command == "demo-cycle":
        demo_cycle(root, model)
        return 0

    if args.command == "report":
        report = write_report(latest_run_dir(root))
        print(f"report: {report}")
        return 0

    parser.error(f"unknown command: {args.command}")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
