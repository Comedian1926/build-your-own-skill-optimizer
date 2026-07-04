# 03. Judge

Judge 把自然语言输出变成结构化反馈。

我们要求 Judge 只返回 JSON：

```json
{
  "score": 8,
  "passed": true,
  "review": "The output covers the rubric.",
  "advice": "Add more concrete share-card examples."
}
```

构建这一步：

```bash
python steps/03_judge_rollout.py
```

完整版本在 `src/byoso/packets.py` 的 `build_judge_packet` 和 `parse_feedback`。

完成后，你应该得到一个 judge 组件，它满足：

- `score` 让优化有可比较的数字信号。
- `review` 解释当前输出为什么好或不好。
- `advice` 是给 optimizer 的原材料。
- JSON 解析必须有失败兜底，因为模型偶尔会返回多余文字。

这一步会读取 runner 产物，并把 judge 相关产物写入：

```text
runs/step_by_step/
```
