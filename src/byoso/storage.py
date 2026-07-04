from __future__ import annotations

import hashlib
import json
import shutil
from pathlib import Path
from typing import Iterable

from byoso.types import Feedback, Rollout, Task, now_iso


def project_root() -> Path:
    return Path.cwd()


def read_jsonl(path: Path) -> list[dict]:
    rows: list[dict] = []
    with path.open("r", encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, start=1):
            text = line.strip()
            if not text:
                continue
            value = json.loads(text)
            if not isinstance(value, dict):
                raise ValueError(f"{path}:{line_number}: expected a JSON object")
            rows.append(value)
    return rows


def write_jsonl(path: Path, rows: Iterable[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        for row in rows:
            handle.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n")


def append_jsonl(path: Path, row: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n")


def load_tasks(root: Path, split: str) -> list[Task]:
    return [Task.from_dict(row) for row in read_jsonl(root / "data" / f"{split}.jsonl")]


def read_skill(root: Path, path: Path | None = None) -> str:
    target = path or root / "skills" / "initial.md"
    return target.read_text(encoding="utf-8")


def write_skill(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.rstrip() + "\n", encoding="utf-8")


def skill_id(skill_text: str) -> str:
    return hashlib.sha256(skill_text.encode("utf-8")).hexdigest()[:12]


def next_run_dir(root: Path) -> Path:
    runs = root / "runs"
    runs.mkdir(exist_ok=True)
    numbers = []
    for child in runs.iterdir():
        if child.is_dir() and child.name.startswith("run_"):
            try:
                numbers.append(int(child.name.removeprefix("run_")))
            except ValueError:
                pass
    run_dir = runs / f"run_{(max(numbers) + 1) if numbers else 1:03d}"
    run_dir.mkdir()
    (run_dir / "packets").mkdir()
    append_history(run_dir, "run_created", {"run_id": run_dir.name})
    return run_dir


def _run_number(path: Path) -> int | None:
    if not path.is_dir() or not path.name.startswith("run_"):
        return None
    try:
        return int(path.name.removeprefix("run_"))
    except ValueError:
        return None


def latest_run_dir(root: Path) -> Path:
    runs = root / "runs"
    candidates = [(number, path) for path in runs.glob("run_*") if (number := _run_number(path)) is not None]
    if not candidates:
        raise FileNotFoundError("no runs found; run `python -m byoso.cli demo-cycle` first")
    return max(candidates, key=lambda item: item[0])[1]


def append_history(run_dir: Path, event: str, payload: dict) -> None:
    append_jsonl(run_dir / "history.jsonl", {"created_at": now_iso(), "event": event, "payload": payload})


def read_rollouts(run_dir: Path) -> list[Rollout]:
    path = run_dir / "rollouts.jsonl"
    if not path.exists():
        return []
    return [Rollout.from_dict(row) for row in read_jsonl(path)]


def read_feedback(run_dir: Path) -> list[Feedback]:
    path = run_dir / "feedback.jsonl"
    if not path.exists():
        return []
    return [Feedback.from_dict(row) for row in read_jsonl(path)]


def backup_skill(root: Path, run_dir: Path) -> Path:
    source = root / "skills" / "initial.md"
    backup = run_dir / "backups" / f"initial_{skill_id(read_skill(root))}.md"
    backup.parent.mkdir(exist_ok=True)
    shutil.copy2(source, backup)
    return backup
