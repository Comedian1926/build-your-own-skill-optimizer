# 00. Intuition

This project treats `skill.md` as a lightweight program.

Regular programs improve through a loop like this:

```text
code -> tests -> failures -> patch -> tests
```

A skill optimizer works in a similar way:

```text
skill -> tasks -> rollouts -> feedback -> candidate skill -> validation
```

The difference is that the "program" here is not a Python function. It is an instruction document that changes model behavior. We cannot reliably decide whether it improved by reading it manually, so we need a small loop:

- Runner uses the current skill to complete tasks.
- Judge scores outputs against the rubric.
- Optimizer rewrites the skill from feedback.
- Validation compares the old and new skills on tasks that were not used for optimization.

This build focuses on loop design rather than model capability. To make the project runnable without an API key, it includes `DemoModel`, which returns deterministic outputs.

When you build the system step by step with `steps/*.py`, artifacts are stored under:

```text
runs/step_by_step/
```

When you run the full loop with `python -m byoso.cli demo-cycle`, artifacts are stored under:

```text
runs/run_###/
```

`###` is an increasing number, such as `runs/run_001/`.
