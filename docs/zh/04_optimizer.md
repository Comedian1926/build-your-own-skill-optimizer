# 04. Optimizer

Optimizer 不直接改代码，而是改 `skill.md`。

它收到两类信息：

- 当前 skill。
- 训练集上积累的 feedback。

它产出一个完整的候选 skill。在完整闭环里，产物会写入本次 run 目录。

构建这一步：

```bash
python steps/04_optimize_skill.py
```

完整版本在 `src/byoso/loop.py` 的 `optimize_skill`。

完成后，你应该得到一个 optimizer 组件，它满足：

- Optimizer 必须返回完整 skill，而不是 diff。
- 候选 skill 先放在 run 目录，不立刻覆盖正式 skill。
- 训练反馈只负责提出改进方向，不能证明候选 skill 一定更好。

这一步会读取 feedback，并把 optimizer 相关产物写入：

```text
runs/step_by_step/
```
