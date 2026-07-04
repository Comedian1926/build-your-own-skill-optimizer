from __future__ import annotations

from _common import PACKETS_DIR, ROOT, RUN_DIR, configure_stdout, ensure_run_dir, write_jsonl

from byoso.models import DemoModel
from byoso.packets import build_runner_packet
from byoso.storage import load_tasks, read_skill, skill_id
from byoso.types import Rollout


if __name__ == "__main__":
    configure_stdout()
    ensure_run_dir()

    task = load_tasks(ROOT, "train")[0]
    skill = read_skill(ROOT)
    packet = build_runner_packet(task, skill)
    packet_path = PACKETS_DIR / f"runner_run_train_{task.id}.md"
    packet_path.write_text(packet, encoding="utf-8")

    output = DemoModel().complete(packet)
    rollout = Rollout(
        task_id=task.id,
        skill_id=skill_id(skill),
        output=output,
        split="train",
        phase="run",
    )
    write_jsonl(RUN_DIR / "rollouts.jsonl", [rollout.to_dict()])

    print(f"runner packet: {packet_path}")
    print(f"rollouts: {RUN_DIR / 'rollouts.jsonl'}")
    print(output)
