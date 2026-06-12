from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
from scipy.stats import pearsonr
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.model_selection import KFold, cross_val_predict
from sklearn.svm import SVR


PAIR_EXPERIMENTS = [
    "ring_vs_disk",
    "two_clusters_vs_bridge",
    "nested_vs_gaussian",
    "crescent_vs_blob",
    "two_rings_vs_random_cloud",
    "snake_vs_blob",
    "hole_vs_filled",
    "hierarchical_vs_gaussian",
]


BASELINE_PAIR_METRICS = ["vendi_rbf", "dcscore_rbf", "magarea"]
BASELINE_CURVATURE_METRICS = ["vendi_l1", "vendi_rbf", "dcscore_l1", "dcscore_rbf", "magarea"]


def _read_json(path: Path) -> dict:
    if not path.exists():
        return {}
    return json.loads(path.read_text())


def _ordered(values: dict[str, float]) -> bool:
    return values["B"] > values["A"]


def _relative_gap(left: float, right: float) -> float:
    return (left - right) / max(abs(left) + abs(right), 1e-12)


def _monotonic_desc(values: dict[str, float]) -> bool:
    order = [values[key] for key in ["D1", "D2", "D3", "D4"]]
    return all(a > b for a, b in zip(order, order[1:]))


def _svr_scores(labels: list[float], feature_values: list[float]) -> dict[str, float]:
    y = np.asarray(labels, dtype=float)
    x = np.asarray(feature_values, dtype=float).reshape(-1, 1)
    cv = KFold(n_splits=5, shuffle=True, random_state=2026)
    pred = cross_val_predict(SVR(kernel="rbf", C=1.0, epsilon=0.1), x, y, cv=cv)
    corr = pearsonr(y, pred).statistic
    return {
        "mse": float(mean_squared_error(y, pred)),
        "r2": float(r2_score(y, pred)),
        "pearson": float(corr),
    }


def _method_key(path: Path, payload: dict) -> str:
    if path.name == "results.json" and path.parent.name:
        return path.parent.name
    return str(payload.get("method") or path.stem)


def _candidate_method_outputs(args: argparse.Namespace) -> list[Path]:
    if args.method_output:
        candidates = [Path(p) for p in args.method_output]
    else:
        candidates = sorted(Path().glob(args.output_glob))

    seen: set[Path] = set()
    paths: list[Path] = []
    for path in candidates:
        resolved = path.resolve()
        if resolved in seen:
            continue
        seen.add(resolved)
        paths.append(path)
    return paths


def _put(scores: dict, experiment: str, method: str, metrics: dict[str, float]) -> None:
    scores["experiments"].setdefault(experiment, {"results": {}})["results"][method] = metrics


def _score_pair_values(pair_values: dict[str, dict[str, float]]) -> dict[str, float]:
    consistent = sum(1 for name in PAIR_EXPERIMENTS if _ordered(pair_values[name]))
    margins = [pair_values[name]["B"] - pair_values[name]["A"] for name in PAIR_EXPERIMENTS]
    relative_margins = [
        _relative_gap(float(pair_values[name]["B"]), float(pair_values[name]["A"]))
        for name in PAIR_EXPERIMENTS
    ]
    return {
        "pair_consistency": consistent / len(PAIR_EXPERIMENTS),
        "mean_directional_margin": float(np.mean(margins)),
        "mean_relative_margin": float(np.mean(relative_margins)),
        "num_pairs_correct": float(consistent),
    }


def _score_toy_values(toy_values: dict[str, float]) -> dict[str, float]:
    return {
        "monotonic_order": float(_monotonic_desc(toy_values)),
        "d1_d4_gap": float(toy_values["D1"] - toy_values["D4"]),
        "mean_relative_order_gap": float(np.mean([
            _relative_gap(float(toy_values[left]), float(toy_values[right]))
            for left, right in [("D1", "D2"), ("D2", "D3"), ("D3", "D4")]
        ])),
    }


def _score_axioms(axiom: dict[str, float]) -> dict[str, float]:
    base = float(axiom["base"])
    scale_factor = float(axiom["scale_factor"])
    expected_scaled = (scale_factor ** 2) * base
    denom = max(abs(base), 1e-12)
    scaled_denom = max(abs(expected_scaled), 1e-12)
    return {
        "collapse_minimum_score": abs(float(axiom["identical"])),
        "effective_size_positive": float(base > float(axiom["identical"])),
        "permutation_relative_error": abs(float(axiom["permuted"]) - base) / denom,
        "twin_relative_error": abs(float(axiom["with_duplicate"]) - base) / denom,
        "scale_quadratic_relative_error": abs(float(axiom["scaled"]) - expected_scaled) / scaled_denom,
        "scale_monotonic": float(float(axiom["scaled"]) > base),
    }


def _score_candidate_artifact(scores: dict, path: Path, payload: dict) -> None:
    pair_values = payload.get("synthetic_pair_scores", payload.get("synthetic_pair_pldiv"))
    if pair_values is None:
        return

    method = _method_key(path, payload)
    _put(scores, "synthetic_geometry_pairs", method, _score_pair_values(pair_values))
    toy_values = payload.get("toy_diversity_scores", payload.get("toy_diversity_pldiv"))
    _put(scores, "toy_diversity_order", method, _score_toy_values(toy_values))
    _put(scores, "axiomatic_properties", method, _score_axioms(payload["axiom_checks"]))

    curv = payload["curvature"]
    curvature_scores = curv.get("scores", curv.get("pldiv"))
    _put(scores, "curvature_regression", method, _svr_scores(curv["labels"], curvature_scores))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--method-output", action="append", default=None)
    parser.add_argument("--baseline-output", default="outputs/baselines/results.json")
    parser.add_argument(
        "--include-baselines",
        action="store_true",
        help="Include baseline methods in scores.json. Disabled by default because substitute datasets change baseline scales.",
    )
    parser.add_argument("--output-glob", default="outputs/*/results.json")
    parser.add_argument("--scores", default="scoring/scores.json")
    args = parser.parse_args()

    baseline = _read_json(Path(args.baseline_output))
    scores = {"experiments": {}}

    for path in _candidate_method_outputs(args):
        payload = _read_json(path)
        if payload.get("method") == "baselines" or "synthetic_pair_baselines" in payload:
            continue
        _score_candidate_artifact(scores, path, payload)

    if baseline and args.include_baselines:
        base_pairs = baseline["synthetic_pair_baselines"]
        pair_result = scores["experiments"].setdefault("synthetic_geometry_pairs", {"results": {}})["results"]
        for metric in BASELINE_PAIR_METRICS:
            consistent = sum(1 for name in PAIR_EXPERIMENTS if base_pairs[name]["B"][metric] > base_pairs[name]["A"][metric])
            margins = [base_pairs[name]["B"][metric] - base_pairs[name]["A"][metric] for name in PAIR_EXPERIMENTS]
            relative_margins = [
                _relative_gap(float(base_pairs[name]["B"][metric]), float(base_pairs[name]["A"][metric]))
                for name in PAIR_EXPERIMENTS
            ]
            pair_result[metric] = {
                "pair_consistency": consistent / len(PAIR_EXPERIMENTS),
                "mean_directional_margin": float(np.mean(margins)),
                "mean_relative_margin": float(np.mean(relative_margins)),
                "num_pairs_correct": float(consistent),
            }

        base_toy = baseline["toy_diversity_baselines"]
        toy_result = scores["experiments"].setdefault("toy_diversity_order", {"results": {}})["results"]
        for metric in BASELINE_PAIR_METRICS:
            values = {key: base_toy[key][metric] for key in ["D1", "D2", "D3", "D4"]}
            toy_result[metric] = {
                "monotonic_order": float(_monotonic_desc(values)),
                "d1_d4_gap": float(values["D1"] - values["D4"]),
                "mean_relative_order_gap": float(np.mean([
                    _relative_gap(float(values[left]), float(values[right]))
                    for left, right in [("D1", "D2"), ("D2", "D3"), ("D3", "D4")]
                ])),
            }

        base_curv = baseline["curvature"]
        curv_result = scores["experiments"].setdefault("curvature_regression", {"results": {}})["results"]
        for metric in BASELINE_CURVATURE_METRICS:
            curv_result[metric] = _svr_scores(base_curv["labels"], base_curv[metric])

    out = Path(args.scores)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(scores, indent=2) + "\n")
    print(json.dumps(scores, indent=2))


if __name__ == "__main__":
    main()
