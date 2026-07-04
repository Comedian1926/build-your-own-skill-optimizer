from __future__ import annotations

import json
from typing import Any

from byoso.types import Feedback, Rollout, Task


def build_runner_packet(task: Task, skill_text: str) -> str:
    return f"""# Runner Packet

Use only the Skill and Task below.

## Skill

{skill_text.strip()}

## Task

ID: {task.id}

{task.task}

## Rubric

{task.rubric}

Return only the final planning document in Markdown.
"""


def build_judge_packet(task: Task, rollout: Rollout) -> str:
    return f"""# Judge Packet

Judge the rollout against the task and rubric.

## Task

{task.task}

## Rubric

{task.rubric}

## Rollout

{rollout.output.strip()}

Return only JSON:

{{
  "score": 0-10,
  "passed": true,
  "review": "brief reason",
  "advice": "specific advice for improving the skill"
}}
"""


def _extract_json_object(text: str) -> dict[str, Any]:
    decoder = json.JSONDecoder()
    start = text.find("{")
    while start != -1:
        try:
            value, _ = decoder.raw_decode(text[start:])
        except json.JSONDecodeError:
            start = text.find("{", start + 1)
            continue
        if isinstance(value, dict):
            return value
        start = text.find("{", start + 1)
    raise ValueError("no JSON object found")


def _as_bool(value: Any, *, default: bool) -> bool:
    if value is None:
        return default
    if isinstance(value, bool):
        return value
    if isinstance(value, (int, float)):
        return value != 0
    if isinstance(value, str):
        normalized = value.strip().lower()
        if normalized in {"true", "yes", "y", "1"}:
            return True
        if normalized in {"false", "no", "n", "0"}:
            return False
    return default


def parse_feedback(raw_output: str, task: Task, rollout: Rollout) -> Feedback:
    try:
        data = _extract_json_object(raw_output)
        score = max(0.0, min(10.0, float(data.get("score", 0))))
        return Feedback(
            task_id=task.id,
            skill_id=rollout.skill_id,
            score=score,
            passed=_as_bool(data.get("passed"), default=score >= 7),
            review=str(data.get("review", "")),
            advice=str(data.get("advice", "")),
            split=rollout.split,
            phase=rollout.phase,
        )
    except Exception as exc:
        return Feedback(
            task_id=task.id,
            skill_id=rollout.skill_id,
            score=0.0,
            passed=False,
            review=f"judge output could not be parsed: {exc}",
            advice="Make the judge return strict JSON and make the rollout satisfy the rubric.",
            split=rollout.split,
            phase=rollout.phase,
        )


def build_optimizer_packet(skill_text: str, feedback: list[Feedback]) -> str:
    feedback_block = "\n\n".join(
        f"### {item.task_id}\n"
        f"- Score: {item.score:.1f}\n"
        f"- Passed: {item.passed}\n"
        f"- Review: {item.review}\n"
        f"- Advice: {item.advice}"
        for item in feedback
    )
    return f"""# Optimizer Packet

Improve the skill using the training feedback.

## Current Skill

{skill_text.strip()}

## Feedback

{feedback_block}

## Rewrite Rules

- Return a complete replacement for the skill file.
- Keep it concise enough for a fresh model context.
- Do not mention training scores or validation mechanics.

Return only the revised Skill Markdown.
"""


def clean_candidate_skill(raw_output: str) -> str:
    text = raw_output.strip()
    if text.startswith("```"):
        lines = text.splitlines()
        if lines and lines[0].startswith("```"):
            lines = lines[1:]
        if lines and lines[-1].startswith("```"):
            lines = lines[:-1]
        text = "\n".join(lines).strip()
    return text.rstrip() + "\n"
