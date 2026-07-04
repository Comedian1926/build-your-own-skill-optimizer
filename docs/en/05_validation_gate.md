# 05. Validation Gate

The validation gate is the most important safety valve in this project.

The flow is:

```text
current skill -> val tasks -> current average
candidate skill -> val tasks -> candidate average
candidate average > current average -> accept
otherwise -> reject
```

Build this step:

```bash
python steps/05_validate_candidate.py
```

The complete version is `validate_candidate` in `src/byoso/loop.py`.

After this step, you should have a validation gate that satisfies:

- Do not look only at the training set, because the optimizer has already read the training feedback.
- Back up the current skill before accepting a candidate skill.
- In a real project, you can change the gate to `candidate_avg >= current_avg + 0.5`.
- If cost is high, you can run a small validation smoke test before running the full validation set.

This step reads the candidate skill and writes validation artifacts under:

```text
runs/step_by_step/
```

In the full loop, if the candidate skill is accepted, the project `skills/initial.md` is replaced by the candidate skill generated in the current run. The step-by-step version records the accepted result under `runs/step_by_step/` and does not replace `skills/initial.md`.
