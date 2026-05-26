# gan_injector LLM-TestGen 课程大作业代码仓库

本仓库是《智能化软件开发与测试技术》课程大作业的配套代码，主题为：

> 基于大语言模型的深度学习代码单元测试自动生成研究 —— 以 `gan_injector` 框架为例

仓库设计参考了论文仓库 `iSEngLab/LLM4UT_Empirical` 的复现实验组织方式：将 Prompt 模板、推理脚本、运行时评估、结果统计和实验材料分目录管理。不同之处在于，本仓库面向课程规模的 `gan_injector` 场景，不做 37 个模型的大规模微调，而是实现报告中的 **LLM-TestGen：上下文增强 Prompt + pytest 执行反馈 + 错误修复 + 工程指标评估**。

## 1. 仓库结构

```text
gan_injector_llm_testgen_repo/
├── README.md
├── requirements.txt
├── pyproject.toml
├── configs/
│   └── experiment.yaml
├── data/
│   └── focal_units.jsonl              # 课程实验中的待测单元定义
├── prompts/
│   ├── test_generation_prompt.txt     # 测试生成 Prompt 模板
│   └── error_repair_prompt.txt        # 错误修复 Prompt 模板
├── src/llm_testgen/
│   ├── context.py                     # 提取 focal_code 与相关上下文
│   ├── prompts.py                     # Prompt 渲染
│   ├── llm_clients.py                 # LLM 接口；默认提供 mock 生成器
│   ├── runner.py                      # pytest 执行器
│   ├── pipeline.py                    # 生成—执行—反馈—修复闭环
│   ├── evaluator.py                   # 指标统计
│   └── reporting.py                   # 表格输出
├── scripts/
│   ├── run_llm_testgen.py             # 主实验脚本
│   ├── evaluate_generated_tests.py    # 结果统计脚本
│   ├── make_figures.py                # 绘制报告图表
│   └── run_demo.sh                    # 一键演示脚本
├── examples/gan_injector/             # 最小可运行 gan_injector 示例项目
├── tests/                             # 仓库自身测试
└── docs/
    ├── REPRODUCE.md
    └── repository_design.md
```

## 2. 快速运行

建议使用 Python 3.9+。

```bash
conda create -n llm-testgen python=3.10 -y
conda activate llm-testgen
pip install -e .
pip install -r requirements.txt

bash scripts/run_demo.sh
```

运行后会生成：

```text
outputs/demo/
├── generated_tests/       # 生成的 pytest 测试代码
├── logs/                  # pytest 运行日志
├── results.jsonl          # 每个 focal unit 的生成与执行结果
├── summary.json           # 汇总指标
├── metrics.csv            # 指标表格
└── figures/               # 报告用图表
```

## 3. 复现实验命令

```bash
python scripts/run_llm_testgen.py \
  --project-root examples/gan_injector \
  --focal-file data/focal_units.jsonl \
  --out-dir outputs/demo \
  --provider mock \
  --max-repair 1

python scripts/evaluate_generated_tests.py \
  --results outputs/demo/results.jsonl \
  --out-csv outputs/demo/metrics.csv

python scripts/make_figures.py \
  --summary outputs/demo/summary.json \
  --metrics outputs/demo/metrics.csv \
  --out-dir outputs/demo/figures
```

## 4. 指标说明

本仓库对应报告中的 6 个工程评价指标：

| 指标 | 含义 |
|---|---|
| Syntax Pass Rate | 生成测试能否通过 Python AST 语法解析 |
| Import Pass Rate | 测试能否正确导入项目模块 |
| Runtime Pass Rate | pytest 是否能正常执行完成 |
| Assertion Pass Rate | 测试断言是否通过 |
| Coverage Improvement | pytest-cov 统计的覆盖率提升，可在真实项目中启用 |
| Manual Fix Count | 每个测试平均需要人工修改或模型修复的次数 |

## 5. 如何替换成真实 gan_injector 项目

1. 将 `examples/gan_injector` 替换成你的真实项目路径。
2. 修改 `data/focal_units.jsonl` 中的 `focal_path`、`context_paths`、`symbol`、`test_focus`。
3. 运行 `scripts/run_llm_testgen.py`。
4. 如果想接入真实大模型，在 `src/llm_testgen/llm_clients.py` 中新增自己的 client，并在 CLI 中选择 provider。

## 6. 说明

默认 `mock` provider 不调用任何远程 API，而是根据 focal unit 返回确定性测试代码，目的是保证课程仓库可以稳定运行、可检查、可复现。若需要展示真实 LLM 生成过程，可在此框架中替换 `LLMClient.generate()` 方法。
