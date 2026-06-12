from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np

from data.synthetic_generators import curvature_cases, synthetic_pair_cases, toy_diversity_cases
from method.pldiv import pldiv, sparse_pldiv


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default="outputs/pldiv/results.json")
    parser.add_argument("--seed", type=int, default=2026)
    parser.add_argument("--n", type=int, default=200)
    parser.add_argument("--curvature-clouds", type=int, default=80)
    args = parser.parse_args()

    results: dict[str, object] = {"method": "pldiv", "seed": args.seed}

    pair_values: dict[str, dict[str, float]] = {}
    for case in synthetic_pair_cases(seed=args.seed, n=args.n):
        pair_values.setdefault(case.experiment, {})[case.group] = pldiv(case.points)
    results["synthetic_pair_pldiv"] = pair_values

    toy_values = {case.group: pldiv(case.points) for case in toy_diversity_cases(seed=args.seed, n=args.n)}
    results["toy_diversity_pldiv"] = toy_values

    clouds, labels = curvature_cases(seed=args.seed, n_clouds=args.curvature_clouds, n_points=120)
    curvature_values = np.asarray([pldiv(cloud) for cloud in clouds], dtype=float)
    sparse_values = np.asarray([sparse_pldiv(cloud, k_neighbors=10) for cloud in clouds], dtype=float)
    results["curvature"] = {
        "labels": labels.tolist(),
        "pldiv": curvature_values.tolist(),
        "sparse_pldiv": sparse_values.tolist(),
    }

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(results, indent=2) + "\n")
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
