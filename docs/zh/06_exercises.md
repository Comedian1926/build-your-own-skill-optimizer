# 06. Exercises

完成基础闭环后，可以继续构建这些扩展。

如果你扩展的是逐步构建脚本，优先保持产物目录稳定：

```text
runs/step_by_step/
```

如果你扩展的是完整闭环，优先保持产物目录稳定：

```text
runs/run_###/
```

## 入门练习

1. 给 `Feedback` 增加 `rubric_coverage` 字段。
2. 把 Judge 的通过线从 7 分改成 8 分。
3. 在 report 里按分数从低到高排列 feedback。

## 中级练习

1. 给 validation gate 增加最小提升阈值，例如 `+0.5`。
2. 给 runner 增加 `--limit`，只跑前 N 条任务。
3. 在 history 里记录每个阶段耗时。

## 进阶练习

1. 支持多个模型后端。
2. 增加 token 和成本估算。
3. 增加“skill 不能超过 2000 字”的压缩约束。
4. 把 report 输出成 Markdown 表格和图表。
