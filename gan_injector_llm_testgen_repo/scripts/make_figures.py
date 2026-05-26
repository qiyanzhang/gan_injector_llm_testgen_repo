from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


def main() -> None:
    parser = argparse.ArgumentParser(description="Create simple report figures from metrics.")
    parser.add_argument("--summary", required=True)
    parser.add_argument("--metrics", required=True)
    parser.add_argument("--out-dir", required=True)
    args = parser.parse_args()

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    metrics = pd.read_csv(args.metrics)
    plot_df = metrics[metrics["metric"].str.endswith("rate")].copy()
    plot_df["value"] = plot_df["value"].astype(float)

    plt.figure(figsize=(8, 4.5))
    plt.bar(plot_df["metric"], plot_df["value"])
    plt.ylim(0, 1.05)
    plt.xticks(rotation=20, ha="right")
    plt.ylabel("rate")
    plt.title("LLM-TestGen Engineering Pass Rates")
    plt.tight_layout()
    plt.savefig(out_dir / "engineering_pass_rates.png", dpi=200)
    plt.close()

    summary = json.loads(Path(args.summary).read_text(encoding="utf-8"))
    Path(out_dir / "summary_pretty.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    print(f"Figures saved to {out_dir}")


if __name__ == "__main__":
    main()
