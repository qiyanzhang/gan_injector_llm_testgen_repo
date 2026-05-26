#!/usr/bin/env bash
set -euo pipefail

python scripts/run_llm_testgen.py \
  --project-root examples/gan_injector \
  --focal-file data/focal_units.jsonl \
  --out-dir outputs/demo \
  --provider mock \
  --max-repair 1

python scripts/evaluate_generated_tests.py \
  --results outputs/demo/results.jsonl \
  --out-csv outputs/demo/metrics.csv \
  --out-json outputs/demo/summary_eval.json

python scripts/make_figures.py \
  --summary outputs/demo/summary.json \
  --metrics outputs/demo/metrics.csv \
  --out-dir outputs/demo/figures
