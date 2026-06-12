from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np

from baseline.diversity_metrics import (
    dcscore,
    distance_matrix,
    laplacian_similarity_from_distances,
    magarea,
    rbf_similarity_from_distances,
    vendi_score,
)
from data.synthetic_generators import curvature_cases, synthetic_pair_cases, toy_diversity_cases


def metric_bundle(points: np.ndarray) -> dict[str, float]:
    distances = distance_matrix(points)
    rbf = rbf_similarity_from_distances(distances)
    lap = laplacian_similarity_from_distances(distances)
    return {
        "vendi_rbf": vendi_score(rbf),
        "vendi_l1": vendi_score(lap),
        "dcscore_rbf": dcscore(rbf),
        "dcscore_l1": dcscore(lap),
        "magarea": magarea(points),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default="outputs/baselines/results.json")
    parser.add_argument("--seed", type=int, default=2026)
    parser.add_argument("--n", type=int, default=200)
    parser.add_argument("--curvature-clouds", type=int, default=80)
    args = parser.parse_args()

    results: dict[str, object] = {"method": "baselines", "seed": args.seed}
    pair_values: dict[str, dict[str, dict[str, float]]] = {}
    for case in synthetic_pair_cases(seed=args.seed, n=args.n):
        pair_values.setdefault(case.experiment, {})[case.group] = metric_bundle(case.points)
    results["synthetic_pair_baselines"] = pair_values

    toy_values = {case.group: metric_bundle(case.points) for case in toy_diversity_cases(seed=args.seed, n=args.n)}
    results["toy_diversity_baselines"] = toy_values

    clouds, labels = curvature_cases(seed=args.seed, n_clouds=args.curvature_clouds, n_points=120)
    curvature: dict[str, list[float]] = {"labels": labels.tolist()}
    for idx, cloud in enumerate(clouds):
        bundle = metric_bundle(cloud)
        for name, value in bundle.items():
            curvature.setdefault(name, []).append(value)
        if (idx + 1) % 10 == 0:
            print(f"computed baseline metrics for {idx + 1}/{len(clouds)} curvature clouds")
    results["curvature"] = curvature

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(results, indent=2) + "\n")
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
