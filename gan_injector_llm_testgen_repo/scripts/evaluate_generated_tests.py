from __future__ import annotations

import argparse
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from llm_testgen.evaluator import load_results, summarize_results
from llm_testgen.reporting import write_metrics_csv, write_json


def main() -> None:
    parser = argparse.ArgumentParser(description="Evaluate generated pytest results.")
    parser.add_argument("--results", required=True)
    parser.add_argument("--out-csv", required=True)
    parser.add_argument("--out-json", default=None)
    args = parser.parse_args()

    rows = load_results(args.results)
    summary = summarize_results(rows)
    write_metrics_csv(args.out_csv, summary)
    if args.out_json:
        write_json(args.out_json, summary)
    print(summary)


if __name__ == "__main__":
    main()
