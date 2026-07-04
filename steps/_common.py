from __future__ import annotations

import json
import shutil
import sys
from pathlib import Path
from typing import Iterable


ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
RUN_DIR = ROOT / "runs" / "step_by_step"
PACKETS_DIR = RUN_DIR / "packets"

if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))


def configure_stdout() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")


def ensure_run_dir(*, reset: bool = False) -> Path:
    if reset and RUN_DIR.exists():
        shutil.rmtree(RUN_DIR)
    PACKETS_DIR.mkdir(parents=True, exist_ok=True)
    return RUN_DIR


def write_json(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def read_jsonl(path: Path) -> list[dict]:
    if not path.exists():
        return []
    rows: list[dict] = []
    with path.open("r", encoding="utf-8") as handle:
        for line in handle:
            text = line.strip()
            if text:
                rows.append(json.loads(text))
    return rows


def write_jsonl(path: Path, rows: Iterable[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        for row in rows:
            handle.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n")


def require_file(path: Path, previous_step: str) -> None:
    if not path.exists():
        raise SystemExit(f"missing {path}; run `{previous_step}` first")
