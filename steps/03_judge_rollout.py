from __future__ import annotations

import json

from _common import PACKETS_DIR, ROOT, RUN_DIR, configure_stdout, ensure_run_dir, read_jsonl, require_file, write_jsonl

from byoso.models import DemoModel
from byoso.packets import build_judge_packet, parse_feedback
from byoso.storage import load_tasks
from byoso.types import Rollout


if __name__ == "__main__":
    configure_stdout()
    ensure_run_dir()

    rollouts_path = RUN_DIR / "rollouts.jsonl"
    require_file(rollouts_path, "python steps/02_run_one_task.py")

    rollout = Rollout.from_dict(read_jsonl(rollouts_path)[0])
    task = {item.id: item for item in load_tasks(ROOT, rollout.split)}[rollout.task_id]
    packet = build_judge_packet(task, rollout)
    packet_path = PACKETS_DIR / f"judge_{rollout.phase}_{rollout.split}_{task.id}.md"
    packet_path.write_text(packet, encoding="utf-8")

    raw_feedback = DemoModel().complete(packet)
    feedback = parse_feedback(raw_feedback, task, rollout)
    write_jsonl(RUN_DIR / "feedback.jsonl", [feedback.to_dict()])

    print(f"judge packet: {packet_path}")
    print(f"feedback: {RUN_DIR / 'feedback.jsonl'}")
    print(json.dumps(feedback.to_dict(), ensure_ascii=False, indent=2))
