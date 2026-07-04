from __future__ import annotations

import json
import os
import shlex
import subprocess
from dataclasses import dataclass
from typing import Protocol


class Model(Protocol):
    def complete(self, packet: str) -> str:
        """Return one response for one packet."""


@dataclass
class CommandModel:
    command: str
    timeout_seconds: int = 900

    def complete(self, packet: str) -> str:
        argv = shlex.split(self.command, posix=os.name != "nt")
        try:
            completed = subprocess.run(
                argv,
                input=packet,
                text=True,
                capture_output=True,
                timeout=self.timeout_seconds,
                encoding="utf-8",
                errors="replace",
                check=False,
            )
        except OSError as exc:
            raise RuntimeError(f"model command could not be started: {exc}") from exc
        if completed.returncode != 0:
            detail = completed.stderr.strip() or completed.stdout.strip() or "<no output>"
            raise RuntimeError(f"model command failed: {detail}")
        return completed.stdout.strip()


class DemoModel:
    """A deterministic model so the tutorial works without API keys."""

    def complete(self, packet: str) -> str:
        if "# Optimizer Packet" in packet:
            current = packet.split("## Current Skill", 1)[1].split("## Feedback", 1)[0].strip()
            return current + "\n\n## Teaching Improvement\n\nAlways include three share-card examples and a 30-second timing table.\n"

        if "# Judge Packet" in packet:
            score = 9 if "Teaching Improvement" in packet or "share-card" in packet else 6
            return json.dumps(
                {
                    "score": score,
                    "passed": score >= 7,
                    "review": "deterministic tutorial review",
                    "advice": "Add concrete share-card examples and timing details.",
                },
                ensure_ascii=False,
            )

        marker = "with Teaching Improvement" if "Teaching Improvement" in packet else "baseline"
        return (
            "# 策划草案\n\n"
            f"这是一个 {marker} 输出。\n\n"
            "## 30 秒核心玩法循环\n\n"
            "玩家点击开始，输入一句话，AI 生成关卡反馈并给出结果卡。\n"
        )
