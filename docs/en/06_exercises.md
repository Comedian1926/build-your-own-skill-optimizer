# 06. Exercises

After finishing the basic loop, continue building these extensions.

If you extend the step-by-step scripts, try to keep the artifact directory stable:

```text
runs/step_by_step/
```

If you extend the full loop, try to keep the artifact directory stable:

```text
runs/run_###/
```

## Beginner

1. Add a `rubric_coverage` field to `Feedback`.
2. Change the Judge pass threshold from 7 to 8.
3. Sort feedback in the report from lowest score to highest score.

## Intermediate

1. Add a minimum improvement threshold to the validation gate, such as `+0.5`.
2. Add `--limit` to the runner so it only runs the first N tasks.
3. Record the duration of each phase in history.

## Advanced

1. Support multiple model backends.
2. Add token and cost estimation.
3. Add a compression constraint: "skill must be under 2000 characters."
4. Output the report as a Markdown table and chart.
