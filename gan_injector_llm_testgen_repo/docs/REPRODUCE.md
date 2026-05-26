# 复现实验说明

## 环境

```bash
conda create -n llm-testgen python=3.10 -y
conda activate llm-testgen
pip install -e .
pip install -r requirements.txt
```

## 一键演示

```bash
bash scripts/run_demo.sh
```

## 输出解释

- `outputs/demo/generated_tests/`：生成的 pytest 测试文件。
- `outputs/demo/logs/`：每个测试文件对应的 pytest 日志。
- `outputs/demo/results.jsonl`：每个 focal unit 的结果记录。
- `outputs/demo/summary.json`：总指标。
- `outputs/demo/figures/engineering_pass_rates.png`：报告可用图。

## 真实项目替换

将 `examples/gan_injector` 替换为真实项目后，修改 `data/focal_units.jsonl` 中的路径即可。
