# 01. Tasks And Skills

Tasks live in `data/*.jsonl`. Each line is one JSON object:

```json
{"id":"game_001","task":"Write an AI H5 mini-game plan for Meeting Jargon Generator.","rubric":"Must include a core loop playable within 30 seconds, how AI changes the content, and a shareable result card."}
```

Each task has three fields:

- `id`: a stable identifier used to connect rollouts and feedback.
- `task`: the request the model should complete.
- `rubric`: the standard the Judge must use when scoring.

The skill lives in `skills/initial.md`. It is not the answer to one task. It is a reusable set of behavior constraints.

Build the first step:

```bash
python steps/01_load_tasks.py
```

After this step, you should be able to confirm:

- Training tasks can be loaded from JSONL.
- Each task has a stable `id`, a `task` to complete, and a `rubric` for scoring.
- `skill.md` is a reusable constraint document, not a one-off answer to a single task.

This chapter reads these source files:

- `data/train.jsonl`
- `data/val.jsonl`
- `skills/initial.md`

This step initializes the step-by-step artifact directory:

```text
runs/step_by_step/
```

To let later steps continue from a clean state, running `steps/01_load_tasks.py` resets this directory.
