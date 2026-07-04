# Build Your Own Skill Optimizer

English | [Chinese](README.md)

![Build Your Own Skill Optimizer cover](assets/cover.png)

Build a tiny feedback loop that can optimize a `skill.md` file from scratch.

You will assemble this pipeline by hand:

```text
Task + Skill -> Runner -> Rollout -> Judge -> Feedback -> Optimizer -> Candidate Skill -> Validation -> Accept/Reject
```

This project is not a full training platform. It is a hands-on "Build Your Own X" project: the core parts of a skill optimizer are split into small pieces, run one by one, and then recomposed into a reusable Python package.

## What You Will Build

You will build a minimal runnable skill optimizer that can:

- Load train and validation tasks from `data/*.jsonl`.
- Combine `skills/initial.md` with one task into a runner packet.
- Call a model to produce a rollout.
- Use a judge packet to turn a rollout into structured feedback.
- Generate a candidate `candidate_skill.md` from training feedback.
- Compare the current skill and candidate skill on validation tasks.
- Accept a better candidate skill and write a complete experiment record.

The default model is the deterministic `DemoModel`, so the full tutorial runs without an API key.

## What You Will Learn

After finishing the project, you should be able to answer:

- Why can a `skill.md` file be treated as an iterative program?
- How do you save model outputs, judge feedback, candidate skills, and validation results?
- Why does a candidate skill need a validation gate instead of replacing the current skill as soon as training feedback improves?

## Prerequisites

- Python 3.10+
- The demo uses only the Python standard library
- Tests require `pytest`

## Quick Start

```bash
python -m pip install -e .
python -m byoso.cli init
python -m byoso.cli demo-cycle
python -m byoso.cli report
```

A full run creates:

```text
runs/run_001/
  packets/
  rollouts.jsonl
  feedback.jsonl
  candidate_skill.md
  history.jsonl
  report.md
```

## Build It Step By Step

Each `steps/*.py` file is a standalone build slice. Run them in order:

```bash
python steps/01_load_tasks.py
python steps/02_run_one_task.py
python steps/03_judge_rollout.py
python steps/04_optimize_skill.py
python steps/05_validate_candidate.py
```

These steps share one artifact directory:

```text
runs/step_by_step/
```

`steps/01_load_tasks.py` resets this directory so later steps can continue from a clean state.

Related docs:

1. [docs/en/00_intuition.md](docs/en/00_intuition.md): understand why a skill can be optimized.
2. [docs/en/01_tasks_and_skills.md](docs/en/01_tasks_and_skills.md): load tasks and the initial skill.
3. [docs/en/02_runner.md](docs/en/02_runner.md): build a runner packet.
4. [docs/en/03_judge.md](docs/en/03_judge.md): parse judge output into feedback.
5. [docs/en/04_optimizer.md](docs/en/04_optimizer.md): generate a candidate skill from feedback.
6. [docs/en/05_validation_gate.md](docs/en/05_validation_gate.md): use validation tasks to accept or reject the candidate.
7. [docs/en/06_exercises.md](docs/en/06_exercises.md): extend the system.

## How The Full Loop Maps To Code

`steps/` shows each piece in isolation. `src/byoso/` connects the pieces into the full loop:

| Concept | Code |
| --- | --- |
| Task + Skill | `storage.load_tasks()` + `storage.read_skill()` |
| Runner packet | `packets.build_runner_packet()` |
| Rollout | `loop.run_split()` |
| Judge packet | `packets.build_judge_packet()` |
| Feedback | `packets.parse_feedback()` |
| Optimizer packet | `packets.build_optimizer_packet()` |
| Candidate skill | `loop.optimize_skill()` |
| Validation gate | `loop.validate_candidate()` |
| Report | `loop.write_report()` |

## Use A Real Model

To use a real model, pass a command that is compatible with stdin/stdout:

```bash
python -m byoso.cli demo-cycle --model-command "codex exec --skip-git-repo-check -"
```

The model command reads a packet from stdin and writes its response to stdout.

## Project Layout

```text
build-your-own-skill-optimizer/
  README.md
  README.en.md
  pyproject.toml
  data/
    train.jsonl
    val.jsonl
  skills/
    initial.md
  src/byoso/
    cli.py
    loop.py
    packets.py
    models.py
    storage.py
    types.py
  steps/
    _common.py
    01_load_tasks.py
    02_run_one_task.py
    03_judge_rollout.py
    04_optimize_skill.py
    05_validate_candidate.py
  docs/
    zh/
      00_intuition.md
      01_tasks_and_skills.md
      02_runner.md
      03_judge.md
      04_optimizer.md
      05_validation_gate.md
      06_exercises.md
    en/
      00_intuition.md
      01_tasks_and_skills.md
      02_runner.md
      03_judge.md
      04_optimizer.md
      05_validation_gate.md
      06_exercises.md
  tests/
    test_loop.py
```

## Run Tests

```bash
python -m pip install -e ".[test]"
python -m pytest
```
