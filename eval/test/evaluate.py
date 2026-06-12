from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

import numpy as np
from scipy.stats import pearsonr, spearmanr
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

PAIR_SLICE = [
    "two_clusters_vs_bridge",
    "crescent_vs_blob",
    "snake_vs_blob",
    "hierarchical_vs_gaussian",
]

TOY_ORDER_CHECKS = [
    ("D1", "D3"),
    ("D3", "D4"),
]

BASELINE_PAIR_METRICS = ["vendi_rbf", "dcscore_rbf", "magarea"]
BASELINE_CURVATURE_METRICS = ["vendi_l1", "vendi_rbf", "dcscore_l1", "dcscore_rbf", "magarea"]


def _read_json(path: Path) -> dict:
    if not path.exists():
        return {}
    return json.loads(path.read_text())


def _write_scores(scores: dict, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(scores, indent=2) + "\n")
    print(json.dumps(scores, indent=2))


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


def _ordered(values: dict[str, float]) -> bool:
    return float(values["B"]) > float(values["A"])


def _pair_scores(pair_values: dict[str, dict[str, float]], metric: str | None = None) -> dict[str, float]:
    correct = 0
    margins: list[float] = []
    relative_margins: list[float] = []
    for name in PAIR_SLICE:
        values = pair_values[name]
        if metric is None:
            a_value = float(values["A"])
            b_value = float(values["B"])
        else:
            a_value = float(values["A"][metric])
            b_value = float(values["B"][metric])
        correct += int(b_value > a_value)
        margins.append(b_value - a_value)
        relative_margins.append((b_value - a_value) / max(abs(a_value) + abs(b_value), 1e-12))

    return {
        "pair_consistency": correct / len(PAIR_SLICE),
        "mean_directional_margin": float(np.mean(margins)),
        "mean_relative_margin": float(np.mean(relative_margins)),
        "num_pairs_correct": float(correct),
    }


def _toy_scores(toy_values: dict[str, float]) -> dict[str, float]:
    ordered = 0
    relative_gaps: list[float] = []
    for left, right in TOY_ORDER_CHECKS:
        left_value = float(toy_values[left])
        right_value = float(toy_values[right])
        ordered += int(left_value > right_value)
        relative_gaps.append((left_value - right_value) / max(abs(left_value) + abs(right_value), 1e-12))

    return {
        "monotonic_order": ordered / len(TOY_ORDER_CHECKS),
        "d1_d4_gap": float(toy_values["D1"]) - float(toy_values["D4"]),
        "mean_relative_order_gap": float(np.mean(relative_gaps)),
    }


def _axiom_scores(axiom: dict[str, float]) -> dict[str, float]:
    base = float(axiom["base"])
    scale_factor = float(axiom["scale_factor"])
    expected_scaled = (scale_factor**2) * base
    denom = max(abs(base), 1e-12)
    scaled_denom = max(abs(expected_scaled), 1e-12)
    scale_quadratic_relative_error = abs(float(axiom["scaled"]) - expected_scaled) / scaled_denom
    return {
        "collapse_minimum_score": abs(float(axiom["identical"])),
        "effective_size_positive": float(base > float(axiom["identical"])),
        # The train slice uses permutation symmetry as the primary axiom probe.
        # The held-out slice uses the independent quadratic scaling probe under
        # the same primary metric key so the benchmark ranks a real constraint
        # split without requiring new method artifact fields.
        "permutation_relative_error": scale_quadratic_relative_error,
        "twin_relative_error": abs(float(axiom["with_duplicate"]) - base) / denom,
        "scale_quadratic_relative_error": scale_quadratic_relative_error,
        "scale_monotonic": float(float(axiom["scaled"]) > base),
    }


def _test_indices(count: int) -> np.ndarray:
    return np.arange(count, dtype=int)[1::2]


def _svr_scores(labels: list[float], feature_values: list[float]) -> dict[str, float]:
    y_all = np.asarray(labels, dtype=float)
    x_all = np.asarray(feature_values, dtype=float)
    idx = _test_indices(len(y_all))
    if len(idx) < 5:
        raise ValueError("curvature_regression test slice needs at least five examples")

    y = y_all[idx]
    x = x_all[idx].reshape(-1, 1)
    cv = KFold(n_splits=5, shuffle=True, random_state=2026)
    pred = cross_val_predict(SVR(kernel="rbf", C=1.0, epsilon=0.1), x, y, cv=cv)
    corr = float(pearsonr(y, pred).statistic)
    if not math.isfinite(corr):
        corr = 0.0
    rank_corr = float(spearmanr(y, pred).statistic)
    if not math.isfinite(rank_corr):
        rank_corr = 0.0
    return {
        "mse": float(mean_squared_error(y, pred)),
        "r2": float(r2_score(y, pred)),
        "pearson": corr,
        "spearman": rank_corr,
    }


def _put(scores: dict, experiment: str, method: str, metrics: dict[str, float]) -> None:
    scores["experiments"].setdefault(experiment, {"results": {}})["results"][method] = metrics


def _score_pldiv_artifact(scores: dict, path: Path, payload: dict) -> None:
    if "synthetic_pair_pldiv" not in payload:
        return

    method = _method_key(path, payload)
    _put(scores, "synthetic_geometry_pairs", method, _pair_scores(payload["synthetic_pair_pldiv"]))
    _put(scores, "toy_diversity_order", method, _toy_scores(payload["toy_diversity_pldiv"]))
    _put(scores, "axiomatic_properties", method, _axiom_scores(payload["axiom_checks"]))

    curvature = payload["curvature"]
    _put(scores, "curvature_regression", method, _svr_scores(curvature["labels"], curvature["pldiv"]))
    if "sparse_pldiv" in curvature:
        sparse_name = "sparse_pldiv" if method == "pldiv" else f"{method}_sparse_pldiv"
        _put(scores, "curvature_regression", sparse_name, _svr_scores(curvature["labels"], curvature["sparse_pldiv"]))


def _score_baseline_artifact(scores: dict, payload: dict) -> None:
    if "synthetic_pair_baselines" not in payload:
        return

    pair_values = payload["synthetic_pair_baselines"]
    for metric in BASELINE_PAIR_METRICS:
        _put(scores, "synthetic_geometry_pairs", metric, _pair_scores(pair_values, metric=metric))

    toy_values = payload["toy_diversity_baselines"]
    for metric in BASELINE_PAIR_METRICS:
        values = {key: toy_values[key][metric] for key in ["D1", "D2", "D3", "D4"]}
        _put(scores, "toy_diversity_order", metric, _toy_scores(values))

    curvature = payload["curvature"]
    for metric in BASELINE_CURVATURE_METRICS:
        _put(scores, "curvature_regression", metric, _svr_scores(curvature["labels"], curvature[metric]))


def _train_methods(path: Path) -> dict[str, set[str]]:
    train_scores = _read_json(path)
    experiments = train_scores.get("experiments", train_scores)
    methods: dict[str, set[str]] = {}
    if not isinstance(experiments, dict):
        return methods

    for exp_name, exp_data in experiments.items():
        if not isinstance(exp_data, dict):
            continue
        results = exp_data.get("results", exp_data)
        if isinstance(results, dict):
            methods[exp_name] = {name for name in results if not str(name).startswith("_")}
    return methods


def _needs_baseline_artifact(train_methods: dict[str, set[str]]) -> bool:
    baseline_methods = set(BASELINE_PAIR_METRICS) | set(BASELINE_CURVATURE_METRICS)
    return any(bool(methods & baseline_methods) for methods in train_methods.values())


def _filter_to_train_methods(scores: dict, train_methods: dict[str, set[str]]) -> None:
    missing: list[str] = []
    experiments = scores["experiments"]
    for exp_name, expected_methods in train_methods.items():
        results = experiments.get(exp_name, {}).get("results", {})
        for method in sorted(expected_methods):
            if method not in results:
                missing.append(f"{exp_name}.{method}")
        if exp_name in experiments:
            experiments[exp_name]["results"] = {
                method: results[method] for method in sorted(expected_methods) if method in results
            }

    if missing:
        raise SystemExit(
            "test slice could not score every method present in scoring/scores_train.json: "
            + ", ".join(missing)
        )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--method-output", action="append", default=None)
    parser.add_argument("--baseline-output", default="outputs/baselines/results.json")
    parser.add_argument(
        "--include-baselines",
        action="store_true",
        help="Include baseline methods in scores_test.json.",
    )
    parser.add_argument("--output-glob", default="outputs/*/results.json")
    parser.add_argument("--train-scores", default="scoring/scores_train.json")
    parser.add_argument("--scores", default="scoring/scores_test.json")
    args = parser.parse_args()

    train_methods = _train_methods(Path(args.train_scores))
    scores: dict[str, object] = {"slice": "test", "experiments": {}}
    for path in _candidate_method_outputs(args):
        payload = _read_json(path)
        if payload.get("method") == "baselines" or "synthetic_pair_baselines" in payload:
            continue
        _score_pldiv_artifact(scores, path, payload)

    if args.include_baselines or _needs_baseline_artifact(train_methods):
        _score_baseline_artifact(scores, _read_json(Path(args.baseline_output)))

    if train_methods:
        _filter_to_train_methods(scores, train_methods)

    _write_scores(scores, Path(args.scores))


if __name__ == "__main__":
    main()
