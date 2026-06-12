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

    axiom_rng = np.random.default_rng(args.seed + 17)
    base_points = axiom_rng.normal(0.0, 1.0, size=(args.n, 3))
    permuted_points = base_points[axiom_rng.permutation(base_points.shape[0])]
    duplicated_points = np.vstack([base_points, base_points[0:1]])
    identical_points = np.zeros_like(base_points)
    scale_factor = 2.0
    base_value = pldiv(base_points)
    results["axiom_checks"] = {
        "base": base_value,
        "permuted": pldiv(permuted_points),
        "with_duplicate": pldiv(duplicated_points),
        "identical": pldiv(identical_points),
        "scaled": pldiv(scale_factor * base_points),
        "scale_factor": scale_factor,
    }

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
