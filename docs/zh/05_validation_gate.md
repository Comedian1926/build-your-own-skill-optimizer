# 05. Validation Gate

验证集门禁是这个项目最重要的安全阀。

流程是：

```text
current skill -> val tasks -> current average
candidate skill -> val tasks -> candidate average
candidate average > current average -> accept
otherwise -> reject
```

构建这一步：

```bash
python steps/05_validate_candidate.py
```

完整版本在 `src/byoso/loop.py` 的 `validate_candidate`。

完成后，你应该得到一个 validation gate，它满足：

- 不要只看训练集，因为 optimizer 已经读过训练反馈。
- 接受候选 skill 前要备份当前 skill。
- 真实项目里可以把门禁改成 `candidate_avg >= current_avg + 0.5`。
- 如果成本很高，可以先用小验证集 smoke test，再跑完整验证。

这一步会读取候选 skill，并把 validation 相关产物写入：

```text
runs/step_by_step/
```

在完整闭环中，如果候选 skill 被接受，项目里的 `skills/initial.md` 会被替换为本次 run 生成的候选 skill。逐步构建版本只会把接受结果记录在 `runs/step_by_step/`，不会替换 `skills/initial.md`。
