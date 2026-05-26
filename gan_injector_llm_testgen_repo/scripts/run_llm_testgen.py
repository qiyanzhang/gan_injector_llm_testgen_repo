from __future__ import annotations

import argparse
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from llm_testgen.context import load_focal_units
from llm_testgen.llm_clients import get_client
from llm_testgen.pipeline import LLMTestGenPipeline


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run LLM-TestGen pipeline.")
    parser.add_argument("--project-root", default="examples/gan_injector")
    parser.add_argument("--focal-file", default="data/focal_units.jsonl")
    parser.add_argument("--out-dir", default="outputs/demo")
    parser.add_argument("--provider", default="mock")
    parser.add_argument("--max-repair", type=int, default=1)
    parser.add_argument("--pytest-timeout", type=int, default=30)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    client = get_client(args.provider)
    units = load_focal_units(args.focal_file)
    pipeline = LLMTestGenPipeline(
        project_root=args.project_root,
        out_dir=args.out_dir,
        client=client,
        max_repair=args.max_repair,
        pytest_timeout=args.pytest_timeout,
    )
    result = pipeline.run(units)
    print("Finished LLM-TestGen.")
    print(result["summary"])


if __name__ == "__main__":
    main()
