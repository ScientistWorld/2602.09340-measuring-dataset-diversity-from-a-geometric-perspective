"""Scorer entry point for the paper's baselines.

    python -m baseline.score_clouds --metric vendi_rbf --input-dir DIR --output FILE
    python -m baseline.score_clouds --install OUTPUTS_DIR   # registers every baseline
"""

from __future__ import annotations

import argparse
from pathlib import Path

from baseline.diversity_metrics import METRICS
from data.cloud_io import run_scorer, write_scorer_spec


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--metric", choices=sorted(METRICS))
    parser.add_argument("--install", default=None, help="write <dir>/<metric>/scorer.json for every baseline")
    args, rest = parser.parse_known_args()
    if args.install:
        for name in METRICS:
            print(write_scorer_spec(Path(args.install) / name,
                                    ["python", "-m", "baseline.score_clouds", "--metric", name]))
        return
    if not args.metric:
        parser.error("--metric is required")
    run_scorer(METRICS[args.metric], rest)


if __name__ == "__main__":
    main()
