# 01. Tasks And Skills

任务集放在 `data/*.jsonl`，每行都是一个 JSON 对象：

```json
{"id":"game_001","task":"为《会议废话生成器》写一份 AI H5 小游戏策划。","rubric":"必须有 30 秒内可玩的核心循环、AI 如何改变内容、一个可分享结果卡。"}
```

一个任务有三个字段：

- `id`：稳定标识，用来关联 rollout 和 feedback。
- `task`：模型要完成的请求。
- `rubric`：Judge 评分时必须参考的标准。

Skill 放在 `skills/initial.md`。它不是某个任务的答案，而是一组可复用的行为约束。

构建第一步：

```bash
python steps/01_load_tasks.py
```

完成后，你应该能确认：

- 训练任务可以从 JSONL 文件读取。
- 每条任务都有稳定的 `id`、待完成的 `task` 和评分用的 `rubric`。
- `skill.md` 是可复用约束，不是某个任务的单次答案。

这一章读取的源文件是：

- `data/train.jsonl`
- `data/val.jsonl`
- `skills/initial.md`

这一步会初始化逐步构建的产物目录：

```text
runs/step_by_step/
```

为了让后续步骤从干净状态继续构建，运行 `steps/01_load_tasks.py` 会重置这个目录。
