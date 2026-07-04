from __future__ import annotations

from _common import PACKETS_DIR, ROOT, RUN_DIR, configure_stdout, ensure_run_dir, read_jsonl, require_file

from byoso.models import DemoModel
from byoso.packets import build_optimizer_packet, clean_candidate_skill
from byoso.storage import read_skill, write_skill
from byoso.types import Feedback


if __name__ == "__main__":
    configure_stdout()
    ensure_run_dir()

    feedback_path = RUN_DIR / "feedback.jsonl"
    require_file(feedback_path, "python steps/03_judge_rollout.py")

    feedback = [Feedback.from_dict(row) for row in read_jsonl(feedback_path)]
    packet = build_optimizer_packet(read_skill(ROOT), feedback)
    packet_path = PACKETS_DIR / "optimizer_train.md"
    packet_path.write_text(packet, encoding="utf-8")

    candidate = clean_candidate_skill(DemoModel().complete(packet))
    candidate_path = RUN_DIR / "candidate_skill.md"
    write_skill(candidate_path, candidate)

    print(f"optimizer packet: {packet_path}")
    print(f"candidate skill: {candidate_path}")
    print(candidate)
