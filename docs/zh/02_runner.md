# 02. Runner

Runner 的职责很简单：把 skill 和 task 拼成一个 packet，然后交给模型。

核心原则是“fresh context”：每次调用只给当前任务需要的信息，不把前一个任务的输出带进去。

构建这一步：

```bash
python steps/02_run_one_task.py
```

你会看到一个最小 runner packet。完整版本在 `src/byoso/packets.py` 的 `build_runner_packet`。

完成后，你应该得到一个 packet 构造器，它满足：

- Packet 应该包含当前 skill。
- Packet 应该包含当前 task 和 rubric。
- Packet 应该明确输出格式。
- Packet 不应该包含其他任务的答案。

这一步会读取前一步准备好的状态，并把 runner 相关产物写入：

```text
runs/step_by_step/
```
