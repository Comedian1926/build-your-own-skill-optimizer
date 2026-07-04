from __future__ import annotations

from pathlib import Path

from byoso.cli import build_parser
from byoso.loop import judge_rollouts, optimize_skill, run_split, validate_candidate
from byoso.models import DemoModel
from byoso.packets import parse_feedback
from byoso.storage import latest_run_dir, next_run_dir
from byoso.types import Rollout, Task


def copy_project_fixture(tmp_path: Path) -> None:
    source = Path(__file__).resolve().parents[1]
    for directory in ("data", "skills"):
        target = tmp_path / directory
        target.mkdir()
        for file in (source / directory).iterdir():
            target.joinpath(file.name).write_text(file.read_text(encoding="utf-8"), encoding="utf-8")


def test_demo_loop_accepts_candidate(tmp_path):
    copy_project_fixture(tmp_path)
    run_dir = next_run_dir(tmp_path)
    model = DemoModel()

    train_rollouts = run_split(tmp_path, "train", model, run_dir)
    train_feedback = judge_rollouts(tmp_path, "train", model, run_dir, train_rollouts)
    candidate_path = optimize_skill(tmp_path, model, run_dir)
    result = validate_candidate(tmp_path, model, run_dir)

    assert len(train_rollouts) == 3
    assert len(train_feedback) == 3
    assert candidate_path.exists()
    assert result.accepted is True
    assert result.candidate_avg > result.current_avg


def test_cli_accepts_model_command_before_or_after_subcommand():
    before = build_parser().parse_args(["--model-command", "model-cmd", "demo-cycle"])
    after = build_parser().parse_args(["demo-cycle", "--model-command", "model-cmd"])

    assert before.model_command == "model-cmd"
    assert after.model_command == "model-cmd"


def test_parse_feedback_understands_string_false():
    task = Task(id="task_1", task="Do the thing.", rubric="Must pass.")
    rollout = Rollout(task_id=task.id, skill_id="skill_1", output="output", split="train")

    feedback = parse_feedback(
        '{"score": 9, "passed": "false", "review": "missed requirement", "advice": "fix it"}',
        task,
        rollout,
    )

    assert feedback.score == 9
    assert feedback.passed is False


def test_latest_run_dir_uses_numeric_order(tmp_path):
    runs = tmp_path / "runs"
    (runs / "run_999").mkdir(parents=True)
    (runs / "run_1000").mkdir()

    assert latest_run_dir(tmp_path).name == "run_1000"
