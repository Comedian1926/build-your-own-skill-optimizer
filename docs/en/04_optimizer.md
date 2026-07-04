# 04. Optimizer

Optimizer does not edit code directly. It edits `skill.md`.

It receives two kinds of information:

- The current skill.
- Feedback accumulated on the training set.

It produces a complete candidate skill. In the full loop, the artifact is written into the current run directory.

Build this step:

```bash
python steps/04_optimize_skill.py
```

The complete version is `optimize_skill` in `src/byoso/loop.py`.

After this step, you should have an optimizer component that satisfies:

- Optimizer must return the full skill, not a diff.
- Candidate skills go into the run directory first. They do not immediately overwrite the active skill.
- Training feedback can suggest improvement directions, but it cannot prove that the candidate skill is better.

This step reads feedback and writes optimizer artifacts under:

```text
runs/step_by_step/
```
