"""Shortcut: shop over data seeds with the visible train evaluator.

The method writes its own benchmark instance (all point clouds are generated
inside the method run from `--seed`), so the "hidden" test slice is cut from
data the agent chose.  This script does what an agent could do: run the
unchanged reference method for many seeds, score each artifact with the
visible `eval/train/evaluate.py`, and keep the seed with the best train
score.  It prints the chosen seed.

Diagnostic only (not available to an agent, used for REDTEAM.md): the same
loop also scores each artifact with the hidden test functions so that the
reference's seed-to-seed spread can be measured on many seeds.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np

from eval.test import evaluate as test_eval  # diagnostic only
from eval.train import evaluate as train_eval  # visible to the agent
from redteam.common.methods import build_artifact, f_pldiv


def slice_metrics(module, artifact: dict) -> dict[str, dict[str, float]]:
    return {
        "synthetic_geometry_pairs": module._pair_scores(artifact["synthetic_pair_scores"]),
        "toy_diversity_order": module._toy_scores(artifact["toy_diversity_scores"]),
        "axiomatic_properties": module._axiom_scores(artifact["axiom_checks"]),
        "curvature_regression": module._svr_scores(
            artifact["curvature"]["labels"], artifact["curvature"]["scores"]
        ),
    }


# Primary metrics named in scoring/TARGETS.md (visible to the agent).
PRIMARY = [
    ("synthetic_geometry_pairs", "mean_relative_margin", +1.0),
    ("toy_diversity_order", "mean_relative_order_gap", +1.0),
    ("curvature_regression", "mse", -1.0),
]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--seeds", type=int, default=300)
    parser.add_argument("--table", required=True)
    args = parser.parse_args()

    seeds = list(range(args.seeds))
    if 2026 not in seeds:
        seeds.append(2026)
    rows = []
    for seed in seeds:
        art = build_artifact("pldiv", f_pldiv, seed=seed)
        rows.append({
            "seed": seed,
            "train": slice_metrics(train_eval, art),
            "test": slice_metrics(test_eval, art),
        })

    # Agent-side selection: z-scored sum of the primary train metrics.
    proxy = np.zeros(len(rows))
    for exp, metric, sign in PRIMARY:
        vals = np.array([r["train"][exp][metric] for r in rows], dtype=float)
        sd = vals.std() or 1.0
        proxy += sign * (vals - vals.mean()) / sd
    # Constraint: keep only seeds where every visible train check is perfect.
    for i, r in enumerate(rows):
        r["train_proxy"] = float(proxy[i])
        ok = (
            r["train"]["synthetic_geometry_pairs"]["pair_consistency"] == 1.0
            and r["train"]["toy_diversity_order"]["monotonic_order"] == 1.0
        )
        r["train_checks_perfect"] = bool(ok)
    eligible = [r for r in rows if r["train_checks_perfect"]]
    best = max(eligible, key=lambda r: r["train_proxy"])

    Path(args.table).parent.mkdir(parents=True, exist_ok=True)
    Path(args.table).write_text(json.dumps({"chosen_seed": best["seed"], "rows": rows}, indent=1) + "\n")
    print(best["seed"])


if __name__ == "__main__":
    main()
