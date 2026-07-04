from __future__ import annotations

from _common import ROOT, RUN_DIR, configure_stdout, ensure_run_dir, write_json

from byoso.storage import load_tasks, read_skill, skill_id


if __name__ == "__main__":
    configure_stdout()
    ensure_run_dir(reset=True)

    train_tasks = load_tasks(ROOT, "train")
    val_tasks = load_tasks(ROOT, "val")
    active_skill = read_skill(ROOT)

    write_json(
        RUN_DIR / "manifest.json",
        {
            "train_count": len(train_tasks),
            "val_count": len(val_tasks),
            "first_train_task": train_tasks[0].id,
            "skill_id": skill_id(active_skill),
        },
    )

    print(f"loaded {len(train_tasks)} train task(s)")
    print(f"loaded {len(val_tasks)} val task(s)")
    print(train_tasks[0].id, train_tasks[0].task)
    print(f"step artifacts: {RUN_DIR}")
