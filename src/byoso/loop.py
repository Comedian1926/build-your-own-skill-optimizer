from __future__ import annotations

from pathlib import Path

from byoso.models import Model
from byoso.packets import build_judge_packet, build_optimizer_packet, build_runner_packet, clean_candidate_skill, parse_feedback
from byoso.storage import (
    append_history,
    append_jsonl,
    backup_skill,
    load_tasks,
    read_feedback,
    read_skill,
    skill_id,
    write_jsonl,
    write_skill,
)
from byoso.types import Feedback, Rollout, ValidationResult


def run_split(root: Path, split: str, model: Model, run_dir: Path, *, skill_text: str | None = None, phase: str = "run") -> list[Rollout]:
    active_skill = skill_text if skill_text is not None else read_skill(root)
    active_skill_id = skill_id(active_skill)
    rollouts: list[Rollout] = []

    for task in load_tasks(root, split):
        packet = build_runner_packet(task, active_skill)
        packet_path = run_dir / "packets" / f"runner_{phase}_{split}_{task.id}.md"
        packet_path.write_text(packet, encoding="utf-8")
        output = model.complete(packet)
        rollout = Rollout(
            task_id=task.id,
            skill_id=active_skill_id,
            output=output,
            split=split,
            phase=phase,
        )
        append_jsonl(run_dir / "rollouts.jsonl", rollout.to_dict())
        rollouts.append(rollout)

    append_history(run_dir, "run_split", {"split": split, "phase": phase, "count": len(rollouts)})
    return rollouts


def judge_rollouts(root: Path, split: str, model: Model, run_dir: Path, rollouts: list[Rollout]) -> list[Feedback]:
    tasks = {task.id: task for task in load_tasks(root, split)}
    feedback: list[Feedback] = []

    for rollout in rollouts:
        task = tasks[rollout.task_id]
        packet = build_judge_packet(task, rollout)
        packet_path = run_dir / "packets" / f"judge_{rollout.phase}_{split}_{task.id}.md"
        packet_path.write_text(packet, encoding="utf-8")
        raw = model.complete(packet)
        item = parse_feedback(raw, task, rollout)
        append_jsonl(run_dir / "feedback.jsonl", item.to_dict())
        feedback.append(item)

    append_history(run_dir, "judge_rollouts", {"split": split, "count": len(feedback)})
    return feedback


def optimize_skill(root: Path, model: Model, run_dir: Path) -> Path:
    train_feedback = [item for item in read_feedback(run_dir) if item.split == "train" and item.phase == "run"]
    if not train_feedback:
        raise ValueError("no train feedback found")

    packet = build_optimizer_packet(read_skill(root), train_feedback)
    packet_path = run_dir / "packets" / "optimizer_train.md"
    packet_path.write_text(packet, encoding="utf-8")
    candidate = clean_candidate_skill(model.complete(packet))
    candidate_path = run_dir / "candidate_skill.md"
    write_skill(candidate_path, candidate)
    append_history(run_dir, "optimize_skill", {"candidate_path": str(candidate_path)})
    return candidate_path


def average(feedback: list[Feedback]) -> float:
    return 0.0 if not feedback else sum(item.score for item in feedback) / len(feedback)


def validate_candidate(root: Path, model: Model, run_dir: Path) -> ValidationResult:
    candidate_path = run_dir / "candidate_skill.md"
    candidate_skill = candidate_path.read_text(encoding="utf-8")
    current_skill = read_skill(root)

    current_rollouts = run_split(root, "val", model, run_dir, skill_text=current_skill, phase="validate_current")
    current_feedback = judge_rollouts(root, "val", model, run_dir, current_rollouts)

    candidate_rollouts = run_split(root, "val", model, run_dir, skill_text=candidate_skill, phase="validate_candidate")
    candidate_feedback = judge_rollouts(root, "val", model, run_dir, candidate_rollouts)

    result = ValidationResult(
        current_avg=average(current_feedback),
        candidate_avg=average(candidate_feedback),
        accepted=average(candidate_feedback) > average(current_feedback),
    )

    if result.accepted:
        backup_skill(root, run_dir)
        write_skill(root / "skills" / "initial.md", candidate_skill)

    append_history(run_dir, f"validate_{result.decision}", {"current_avg": result.current_avg, "candidate_avg": result.candidate_avg})
    return result


def write_report(run_dir: Path) -> Path:
    feedback = read_feedback(run_dir)
    lines = ["# Skill Optimizer Report", ""]
    lines.append(f"- Feedback items: {len(feedback)}")
    if feedback:
        lines.append(f"- Average score: {average(feedback):.2f}")
    lines.append("")
    lines.append("## Feedback")
    lines.append("")
    for item in feedback:
        lines.append(f"### {item.split}/{item.phase}/{item.task_id}")
        lines.append("")
        lines.append(f"- Score: {item.score:.1f}")
        lines.append(f"- Passed: {item.passed}")
        lines.append(f"- Review: {item.review}")
        lines.append(f"- Advice: {item.advice}")
        lines.append("")
    path = run_dir / "report.md"
    path.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")
    return path

