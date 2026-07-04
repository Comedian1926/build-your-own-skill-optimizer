from __future__ import annotations

import shutil

from _common import PACKETS_DIR, ROOT, RUN_DIR, configure_stdout, ensure_run_dir, read_jsonl, require_file, write_json, write_jsonl

from byoso.models import DemoModel
from byoso.packets import build_judge_packet, build_runner_packet, parse_feedback
from byoso.storage import load_tasks, read_skill, skill_id, write_skill
from byoso.types import Feedback, Rollout


def average(scores: list[float]) -> float:
    return sum(scores) / len(scores) if scores else 0.0


def accept_candidate(current_scores: list[float], candidate_scores: list[float]) -> bool:
    current_avg = average(current_scores)
    candidate_avg = average(candidate_scores)
    print(f"current={current_avg:.2f}, candidate={candidate_avg:.2f}")
    return candidate_avg > current_avg


def run_and_judge_validation(skill_text: str, phase: str) -> tuple[list[Rollout], list[Feedback]]:
    model = DemoModel()
    rollouts: list[Rollout] = []
    feedback: list[Feedback] = []

    for task in load_tasks(ROOT, "val"):
        runner_packet = build_runner_packet(task, skill_text)
        runner_path = PACKETS_DIR / f"runner_{phase}_val_{task.id}.md"
        runner_path.write_text(runner_packet, encoding="utf-8")

        rollout = Rollout(
            task_id=task.id,
            skill_id=skill_id(skill_text),
            output=model.complete(runner_packet),
            split="val",
            phase=phase,
        )
        rollouts.append(rollout)

        judge_packet = build_judge_packet(task, rollout)
        judge_path = PACKETS_DIR / f"judge_{phase}_val_{task.id}.md"
        judge_path.write_text(judge_packet, encoding="utf-8")
        feedback.append(parse_feedback(model.complete(judge_packet), task, rollout))

    return rollouts, feedback


if __name__ == "__main__":
    configure_stdout()
    ensure_run_dir()

    candidate_path = RUN_DIR / "candidate_skill.md"
    require_file(candidate_path, "python steps/04_optimize_skill.py")

    current_skill = read_skill(ROOT)
    candidate_skill = candidate_path.read_text(encoding="utf-8")

    current_rollouts, current_feedback = run_and_judge_validation(current_skill, "validate_current")
    candidate_rollouts, candidate_feedback = run_and_judge_validation(candidate_skill, "validate_candidate")

    train_rollouts = [
        Rollout.from_dict(row)
        for row in read_jsonl(RUN_DIR / "rollouts.jsonl")
        if row.get("split") == "train"
    ]
    train_feedback = [
        Feedback.from_dict(row)
        for row in read_jsonl(RUN_DIR / "feedback.jsonl")
        if row.get("split") == "train"
    ]

    all_rollouts = train_rollouts + current_rollouts + candidate_rollouts
    all_feedback = train_feedback + current_feedback + candidate_feedback
    write_jsonl(RUN_DIR / "rollouts.jsonl", [item.to_dict() for item in all_rollouts])
    write_jsonl(RUN_DIR / "feedback.jsonl", [item.to_dict() for item in all_feedback])

    current_avg = average([item.score for item in current_feedback])
    candidate_avg = average([item.score for item in candidate_feedback])
    accepted = accept_candidate(
        [item.score for item in current_feedback],
        [item.score for item in candidate_feedback],
    )

    accepted_path = None
    if accepted:
        backup_path = RUN_DIR / "backups" / f"initial_{skill_id(current_skill)}.md"
        backup_path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / "skills" / "initial.md", backup_path)
        accepted_path = RUN_DIR / "accepted_skill.md"
        write_skill(accepted_path, candidate_skill)

    write_json(
        RUN_DIR / "validation_result.json",
        {
            "current_avg": current_avg,
            "candidate_avg": candidate_avg,
            "accepted": accepted,
            "accepted_skill": str(accepted_path) if accepted_path else None,
            "note": "The step script records the accepted skill in the run directory and leaves skills/initial.md unchanged.",
        },
    )

    print("accepted" if accepted else "rejected")
    print(f"validation result: {RUN_DIR / 'validation_result.json'}")
    if accepted_path:
        print(f"accepted skill copy: {accepted_path}")
