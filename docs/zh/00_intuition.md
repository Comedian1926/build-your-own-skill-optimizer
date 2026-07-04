# 00. Intuition

这个项目把 `skill.md` 当成一种轻量程序。

普通程序的改进方式是：

```text
code -> tests -> failures -> patch -> tests
```

Skill optimizer 的改进方式很像：

```text
skill -> tasks -> rollouts -> feedback -> candidate skill -> validation
```

区别在于，这里的“程序”不是 Python 函数，而是一段会影响模型行为的指令文档。我们不能只靠肉眼判断它有没有变好，所以需要一个小闭环：

- Runner 用当前 skill 完成任务。
- Judge 根据 rubric 给输出打分。
- Optimizer 根据反馈改写 skill。
- Validation 在没参与优化的任务上比较新旧 skill。

这个构建项目关注的是闭环设计，而不是模型能力本身。为了让你不需要 API Key 也能跑通，项目内置了 `DemoModel`，它会给出确定性输出。

按 `steps/*.py` 逐步构建时，产物会保存在：

```text
runs/step_by_step/
```

运行完整闭环 `python -m byoso.cli demo-cycle` 时，产物会保存在：

```text
runs/run_###/
```

其中 `###` 是递增编号，例如 `runs/run_001/`。
