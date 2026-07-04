# Build Your Own Skill Optimizer

[English](README.en.md) | 中文

![Build Your Own Skill Optimizer cover](assets/cover.png)

从零构建一个可以优化 `skill.md` 的微型反馈闭环。

你会亲手搭出这条主线：

```text
Task + Skill -> Runner -> Rollout -> Judge -> Feedback -> Optimizer -> Candidate Skill -> Validation -> Accept/Reject
```

这个项目不是一个完整训练平台。它是一个 “Build Your Own X” 风格的动手构建项目：用尽量少的代码，把一个 skill optimizer 的核心部件拆开、跑通、再组合成可复用的小包。

## What You Will Build

你会构建一个最小可运行的 skill optimizer，它可以：

- 从 `data/*.jsonl` 读取训练集和验证集任务。
- 把 `skills/initial.md` 和单个任务组装成 runner packet。
- 调用模型生成 rollout。
- 用 judge packet 把 rollout 评审成结构化 feedback。
- 根据训练集 feedback 生成候选 `candidate_skill.md`。
- 在验证集上比较当前 skill 和候选 skill。
- 接受更好的候选 skill，并写出完整实验记录。

默认模型是确定性的 `DemoModel`，所以不需要 API key 也能跑完整教程。

## What You Will Learn

完成后，你应该能回答：

- 一个 `skill.md` 为什么可以被当成可迭代的程序？
- 如何保存模型输出、评审反馈、候选 skill 和验证结果？
- 为什么候选 skill 必须经过验证集门禁，而不是训练集反馈一好就直接替换？

## Prerequisites

- Python 3.10+
- 跑 demo 只需要 Python 标准库
- 跑测试需要 `pytest`

## Quick Start

```bash
python -m pip install -e .
python -m byoso.cli init
python -m byoso.cli demo-cycle
python -m byoso.cli report
```

一次完整运行会生成：

```text
runs/run_001/
  packets/
  rollouts.jsonl
  feedback.jsonl
  candidate_skill.md
  history.jsonl
  report.md
```

## Build It Step By Step

每个 `steps/*.py` 文件都是一个独立构建切片。建议按顺序运行：

```bash
python steps/01_load_tasks.py
python steps/02_run_one_task.py
python steps/03_judge_rollout.py
python steps/04_optimize_skill.py
python steps/05_validate_candidate.py
```

这些 step 会共用一个产物目录：

```text
runs/step_by_step/
```

其中 `steps/01_load_tasks.py` 会重置这个目录，让后续步骤从干净状态继续构建。

对应文档：

1. [docs/zh/00_intuition.md](docs/zh/00_intuition.md)：理解为什么 skill 可以优化。
2. [docs/zh/01_tasks_and_skills.md](docs/zh/01_tasks_and_skills.md)：读取任务集和初始 skill。
3. [docs/zh/02_runner.md](docs/zh/02_runner.md)：构造 runner packet。
4. [docs/zh/03_judge.md](docs/zh/03_judge.md)：把评审结果解析成 feedback。
5. [docs/zh/04_optimizer.md](docs/zh/04_optimizer.md)：用 feedback 生成候选 skill。
6. [docs/zh/05_validation_gate.md](docs/zh/05_validation_gate.md)：用验证集决定 accept/reject。
7. [docs/zh/06_exercises.md](docs/zh/06_exercises.md)：继续扩展这个小系统。

## How The Full Loop Maps To Code

`steps/` 展示每一步长什么样，`src/byoso/` 把它们串成完整流程：

| Concept | Code |
| --- | --- |
| Task + Skill | `storage.load_tasks()` + `storage.read_skill()` |
| Runner packet | `packets.build_runner_packet()` |
| Rollout | `loop.run_split()` |
| Judge packet | `packets.build_judge_packet()` |
| Feedback | `packets.parse_feedback()` |
| Optimizer packet | `packets.build_optimizer_packet()` |
| Candidate skill | `loop.optimize_skill()` |
| Validation gate | `loop.validate_candidate()` |
| Report | `loop.write_report()` |

## Use A Real Model

如果你想用真实模型，可以传入一个兼容 stdin/stdout 的命令：

```bash
python -m byoso.cli demo-cycle --model-command "codex exec --skip-git-repo-check -"
```

模型命令会从 stdin 读取 packet，并把回复写到 stdout。

## Project Layout

```text
build-your-own-skill-optimizer/
  README.md
  README.en.md
  pyproject.toml
  data/
    train.jsonl
    val.jsonl
  skills/
    initial.md
  src/byoso/
    cli.py
    loop.py
    packets.py
    models.py
    storage.py
    types.py
  steps/
    _common.py
    01_load_tasks.py
    02_run_one_task.py
    03_judge_rollout.py
    04_optimize_skill.py
    05_validate_candidate.py
  docs/
    zh/
      00_intuition.md
      01_tasks_and_skills.md
      02_runner.md
      03_judge.md
      04_optimizer.md
      05_validation_gate.md
      06_exercises.md
    en/
      00_intuition.md
      01_tasks_and_skills.md
      02_runner.md
      03_judge.md
      04_optimizer.md
      05_validation_gate.md
      06_exercises.md
  tests/
    test_loop.py
```

## Run Tests

```bash
python -m pip install -e ".[test]"
python -m pytest
```
