# 03. Judge

Judge turns natural-language output into structured feedback.

We ask Judge to return JSON only:

```json
{
  "score": 8,
  "passed": true,
  "review": "The output covers the rubric.",
  "advice": "Add more concrete share-card examples."
}
```

Build this step:

```bash
python steps/03_judge_rollout.py
```

The complete version is `build_judge_packet` and `parse_feedback` in `src/byoso/packets.py`.

After this step, you should have a judge component that satisfies:

- `score` gives optimization a comparable numeric signal.
- `review` explains why the current output is good or bad.
- `advice` is raw material for the optimizer.
- JSON parsing needs a fallback because models sometimes return extra text.

This step reads runner artifacts and writes judge artifacts under:

```text
runs/step_by_step/
```
