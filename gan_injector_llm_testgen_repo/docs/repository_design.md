# 仓库设计说明

本仓库按照“实验材料—Prompt 模板—推理生成—运行评估—结果输出”的逻辑组织，方便与课程报告中的章节对应。

- `data/` 对应报告中的待测单元选择。
- `prompts/` 对应报告中的测试生成 Prompt 和错误修复 Prompt。
- `src/llm_testgen/pipeline.py` 对应 LLM-TestGen 的生成—执行—反馈—修复闭环。
- `src/llm_testgen/runner.py` 对应 pytest 执行验证。
- `src/llm_testgen/evaluator.py` 对应语法通过率、运行通过率、断言通过率等指标统计。
- `examples/gan_injector/` 是最小可运行软件对象，便于老师检查仓库是否能运行。
