from __future__ import annotations

from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from typing import Any


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


@dataclass(frozen=True)
class Task:
    id: str
    task: str
    rubric: str

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Task":
        missing = [key for key in ("id", "task", "rubric") if not data.get(key)]
        if missing:
            raise ValueError(f"task row is missing: {', '.join(missing)}")
        return cls(id=str(data["id"]), task=str(data["task"]), rubric=str(data["rubric"]))


@dataclass
class Rollout:
    task_id: str
    skill_id: str
    output: str
    split: str
    phase: str = "run"
    created_at: str = field(default_factory=now_iso)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Rollout":
        return cls(
            task_id=str(data["task_id"]),
            skill_id=str(data["skill_id"]),
            output=str(data.get("output", "")),
            split=str(data.get("split", "")),
            phase=str(data.get("phase", "run")),
            created_at=str(data.get("created_at", now_iso())),
        )


@dataclass
class Feedback:
    task_id: str
    skill_id: str
    score: float
    passed: bool
    review: str
    advice: str
    split: str
    phase: str = "judge"
    created_at: str = field(default_factory=now_iso)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Feedback":
        score = float(data.get("score", 0.0))
        return cls(
            task_id=str(data["task_id"]),
            skill_id=str(data["skill_id"]),
            score=score,
            passed=bool(data.get("passed", score >= 7)),
            review=str(data.get("review", "")),
            advice=str(data.get("advice", "")),
            split=str(data.get("split", "")),
            phase=str(data.get("phase", "judge")),
            created_at=str(data.get("created_at", now_iso())),
        )


@dataclass
class ValidationResult:
    current_avg: float
    candidate_avg: float
    accepted: bool

    @property
    def decision(self) -> str:
        return "accepted" if self.accepted else "rejected"

