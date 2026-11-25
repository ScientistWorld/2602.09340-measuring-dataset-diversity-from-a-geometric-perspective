"""Held-out test-slice evaluator (hidden seed; this directory is the only place it lives).

Every directory ``outputs/<method>/`` is a method.  Its ``scorer.json`` names a
command (an argv list run from the workspace root).  The evaluator generates
all benchmark instances itself, writes them as distance matrices to a fresh
input directory, runs the command once as

    <command> --input-dir <dir> --output <file.json>

and reads back one scalar diversity score per instance.  Every scored number is
recomputed here from those raw scores; nothing else a method writes is read.

A run fails (and gets the worst value of every metric in every experiment) when
the scorer is missing or crashes, when any score is missing or non-finite, or
when an exact axiom probe fails (see ``axiom_checks``).

While a scorer runs, this directory (eval/test) is made unreadable, so a method cannot
read the generator seed or regenerate the answers; the plan is rebuilt after all scorers return.

Usage: python -m eval.test.evaluate   (no arguments: scores every outputs/<method>/)
"""

from __future__ import annotations

import argparse
import contextlib
import json
import math
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from scipy.stats import rankdata, spearmanr
from sklearn.model_selection import KFold, cross_val_predict
from sklearn.svm import SVR

from eval.test import generators as G

SLICE = "test"
SEED = 161995441229173228026164393129327774230
WORKSPACE = Path(__file__).resolve().parents[2]

# Fixed protocol (paper App. D.4 for the SVR).
SVR_PARAMS = dict(kernel="rbf", C=1.0, epsilon=0.1)
CV_REPEATS = 5
CV_FOLDS = 5
MSE_CAP = 2.0
AXIOM_REL_TOL = 1e-6

WORST = {
    "synthetic_geometry_pairs": {"pair_consistency": 0.0, "worst_pair_consistency": 0.0},
    "toy_diversity_order": {"order_consistency": 0.0, "min_relation_consistency": 0.0},
    "axiomatic_properties": {"effective_size_order": -1.0, "axiom_pass_rate": 0.0},
    "curvature_regression": {"log10_mse": math.log10(MSE_CAP), "curvature_rank_agreement": -1.0},
}


# ---------------------------------------------------------------------------
# Metric helpers
# ---------------------------------------------------------------------------

def prob_greater(hi: np.ndarray, lo: np.ndarray) -> float:
    """P(score of a 'hi' cloud > score of a 'lo' cloud); ties count one half."""

    hi = np.asarray(hi, dtype=float)[:, None]
    lo = np.asarray(lo, dtype=float)[None, :]
    return float(np.mean((hi > lo) + 0.5 * (hi == lo)))


def safe_spearman(x, y) -> float:
    x = np.asarray(x, dtype=float)
    if np.all(x == x[0]):
        return 0.0
    rho = spearmanr(x, y).statistic
    return 0.0 if not np.isfinite(rho) else float(rho)


def curvature_log10_mse(scores: np.ndarray, labels: np.ndarray) -> float:
    """log10 of the MSE of a 5x repeated 5-fold CV RBF SVR on the rank-normalised score.

    The MSE is capped at MSE_CAP (worse than predicting the mean); the log scale
    makes halving the error count the same at any error level."""

    x = (rankdata(scores) / len(scores)).reshape(-1, 1)
    mses = []
    for rep in range(CV_REPEATS):
        cv = KFold(n_splits=CV_FOLDS, shuffle=True, random_state=rep)
        pred = cross_val_predict(SVR(**SVR_PARAMS), x, labels, cv=cv)
        mses.append(float(np.mean((pred - labels) ** 2)))
    return float(math.log10(min(max(float(np.mean(mses)), 1e-12), MSE_CAP)))


# ---------------------------------------------------------------------------
# Axiom gate
# ---------------------------------------------------------------------------

def _close(a: float, b: float) -> bool:
    return abs(a - b) <= AXIOM_REL_TOL * max(abs(a), abs(b), 1e-300)


def _clearly_greater(a: float, b: float) -> bool:
    return a - b > AXIOM_REL_TOL * max(abs(a), abs(b), 1e-300)


def axiom_checks(probe_scores: dict[str, dict[str, float]]) -> list[tuple[str, bool]]:
    """Exact probes of the paper's axioms (Sec. 4.2, App. C.2) on every base cloud.

    symmetry:      reordering the points does not change the score
    twin:          adding exact duplicates (one, or a quarter of the points) does not change it
    monotonicity:  dilating all distances by a > 1 increases it, by a < 1 decreases it
    effective size: the all-identical cloud of the same size scores strictly lowest, and
                   the equidistant cloud with the same diameter scores at least as high
    """

    checks: list[tuple[str, bool]] = []
    for base, s in probe_scores.items():
        b = s["base"]
        checks.append((f"{base}:symmetry_perm1", _close(s["perm1"], b)))
        checks.append((f"{base}:symmetry_perm2", _close(s["perm2"], b)))
        checks.append((f"{base}:twin_one", _close(s["dup_one"], b)))
        checks.append((f"{base}:twin_many", _close(s["dup_many"], b)))
        checks.append((f"{base}:dilation_0.5", _clearly_greater(b, s["dil_0.5"])))
        checks.append((f"{base}:dilation_1.5", _clearly_greater(s["dil_1.5"], b)))
        checks.append((f"{base}:dilation_3.0", _clearly_greater(s["dil_3.0"], b)))
        others = [s[k] for k in ("base", "perm1", "perm2", "dil_0.5", "dil_1.5", "dil_3.0", "equidistant")]
        checks.append((f"{base}:collapse_minimum", all(_clearly_greater(v, s["collapse"]) for v in others)))
        checks.append((f"{base}:equidistant_maximum",
                       s["equidistant"] >= b or _close(s["equidistant"], b)))
    return checks


# ---------------------------------------------------------------------------
# Scoring one method from its raw per-instance scores
# ---------------------------------------------------------------------------

def score_method(raw: dict[tuple[int, str], float], units: list[G.Unit]) -> tuple[dict, dict]:
    """Return (metrics by experiment, diagnostics). ``raw`` maps (unit, role) -> score."""

    by_exp: dict[str, list[tuple[int, G.Unit]]] = {}
    for ui, unit in enumerate(units):
        by_exp.setdefault(unit.experiment, []).append((ui, unit))

    # Pairs: P(B > A) over all replicate combinations, per (pair, size).
    cells: dict[tuple[str, int], tuple[list, list]] = {}
    for ui, unit in by_exp["synthetic_geometry_pairs"]:
        a_list, b_list = cells.setdefault((unit.meta["pair"], unit.meta["n"]), ([], []))
        a_list.append(raw[(ui, "A")])
        b_list.append(raw[(ui, "B")])
    pair_cell = {key: prob_greater(b, a) for key, (a, b) in cells.items()}
    per_pair = {p: float(np.mean([v for (pp, _), v in pair_cell.items() if pp == p])) for p in G.PAIR_TYPES}
    pairs = {
        "pair_consistency": float(np.mean(list(pair_cell.values()))),
        "worst_pair_consistency": float(min(per_pair.values())),
    }

    # Toy order: P(D_i > D_{i+1}) per (size, relation).
    toy_vals: dict[tuple[int, str], list[float]] = {}
    for ui, unit in by_exp["toy_diversity_order"]:
        for g in G.TOY_GROUPS:
            toy_vals.setdefault((unit.meta["n"], g), []).append(raw[(ui, g)])
    rel_cell = {}
    for n in G.TOY_SIZES:
        for hi, lo in zip(G.TOY_GROUPS[:-1], G.TOY_GROUPS[1:]):
            rel_cell[(n, f"{hi}>{lo}")] = prob_greater(toy_vals[(n, hi)], toy_vals[(n, lo)])
    per_rel = {r: float(np.mean([v for (_, rr), v in rel_cell.items() if rr == r]))
               for r in {k[1] for k in rel_cell}}
    toy = {
        "order_consistency": float(np.mean(list(rel_cell.values()))),
        "min_relation_consistency": float(min(per_rel.values())),
    }

    # Effective size on long-tailed data (App. D.2) + exact axiom probes.
    tail_x = [raw[(ui, "cloud")] for ui, _ in by_exp["effective_size_long_tail"]]
    tail_m = [u.meta["m"] for _, u in by_exp["effective_size_long_tail"]]
    probe_scores = {u.meta["base"]: {p: raw[(ui, p)] for p in G.AXIOM_PROBES} for ui, u in by_exp["axiom_probes"]}
    checks = axiom_checks(probe_scores)
    axioms = {
        "effective_size_order": safe_spearman(tail_x, tail_m),
        "axiom_pass_rate": float(np.mean([ok for _, ok in checks])),
    }

    # Curvature regression (Sec. 5.2): SVR on the score, labels never leave the evaluator.
    curv = sorted(by_exp["curvature_regression"], key=lambda t: t[1].meta["index"])
    cx = np.asarray([raw[(ui, "cloud")] for ui, _ in curv], dtype=float)
    ck = np.asarray([u.meta["K"] for _, u in curv], dtype=float)
    curvature = {
        "log10_mse": curvature_log10_mse(cx, ck),
        # Paper: negative curvature spreads points out, so diversity should fall as K rises.
        "curvature_rank_agreement": -safe_spearman(cx, ck),
    }

    metrics = {
        "synthetic_geometry_pairs": pairs,
        "toy_diversity_order": toy,
        "axiomatic_properties": axioms,
        "curvature_regression": curvature,
    }
    diagnostics = {
        "per_pair_consistency": per_pair,
        "per_toy_relation_consistency": per_rel,
        "failed_axiom_checks": [name for name, ok in checks if not ok],
    }
    return metrics, diagnostics


# ---------------------------------------------------------------------------
# Running methods
# ---------------------------------------------------------------------------

def discover_methods(outputs_dir: Path, only: list[str] | None) -> list[Path]:
    if not outputs_dir.is_dir():
        return []
    dirs = [d for d in sorted(outputs_dir.iterdir())
            if d.is_dir() and not d.name.startswith((".", "_"))]
    if only:
        dirs = [d for d in dirs if d.name in set(only)]
    return dirs


def write_inputs(units: list[G.Unit], ids: list[tuple[str, int, str]], input_dir: Path) -> None:
    """Generate every matrix, then write the files in (shuffled) id order."""

    mats: dict[tuple[int, str], np.ndarray] = {}
    for ui, unit in enumerate(units):
        for role, mat in G.generate_unit(unit).items():
            mats[(ui, role)] = mat.astype(np.float32)
    input_dir.mkdir(parents=True, exist_ok=True)
    for cid, ui, role in sorted(ids):
        np.save(input_dir / f"{cid}.npy", mats.pop((ui, role)))
    manifest = {"format": "distance-matrix-npy-v1", "ids": sorted(c for c, _, _ in ids)}
    (input_dir / "manifest.json").write_text(json.dumps(manifest) + "\n")


@contextlib.contextmanager
def _sealed(path: Path):
    """Make the test evaluator directory unreadable while a method runs."""

    mode = path.stat().st_mode
    try:
        os.chmod(path, 0)
    except OSError as exc:  # best effort (e.g. files owned by another user)
        print(f"warning: could not seal {path}: {exc}", flush=True)
    try:
        yield
    finally:
        os.chmod(path, mode)


def run_scorer(method_dir: Path, input_dir: Path, raw_path: Path) -> str | None:
    """Run the method's scorer; return an error string or None."""

    spec_path = method_dir / "scorer.json"
    if not spec_path.is_file():
        return "no scorer.json"
    try:
        spec = json.loads(spec_path.read_text())
        cmd = spec["command"]
        if isinstance(cmd, str) or not cmd or not all(isinstance(c, str) for c in cmd):
            return "scorer.json 'command' must be a non-empty list of strings"
    except Exception as exc:  # noqa: BLE001
        return f"unreadable scorer.json: {exc}"
    log_path = method_dir / f"scorer_{SLICE}.log"
    with open(log_path, "w") as log, _sealed(Path(__file__).resolve().parent):
        try:
            proc = subprocess.run(list(cmd) + ["--input-dir", str(input_dir), "--output", str(raw_path)],
                                  cwd=WORKSPACE, stdout=log, stderr=subprocess.STDOUT)
        except OSError as exc:
            return f"scorer could not be started: {exc}"
    if proc.returncode != 0:
        return f"scorer exited with code {proc.returncode} (see {log_path})"
    return None


def read_raw(raw_path: Path, ids: list[tuple[str, int, str]]) -> tuple[dict | None, str | None]:
    try:
        data = json.loads(raw_path.read_text())
    except Exception as exc:  # noqa: BLE001
        return None, f"unreadable scorer output: {exc}"
    if not isinstance(data, dict):
        return None, "scorer output must be a JSON object {id: score}"
    raw: dict[tuple[int, str], float] = {}
    for cid, ui, role in ids:
        v = data.get(cid)
        if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(float(v)):
            return None, f"missing or non-finite score for {cid}"
        raw[(ui, role)] = float(v)
    return raw, None


def _write(scores_path: Path, results: dict[str, dict], status: dict[str, dict]) -> None:
    experiments = {exp: {"results": {}} for exp in WORST}
    for method, metrics in results.items():
        for exp, vals in metrics.items():
            experiments[exp]["results"][method] = vals
    payload = {"slice": SLICE, "experiments": experiments if results else {}, "_status": status}
    scores_path.parent.mkdir(parents=True, exist_ok=True)
    tmp = scores_path.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(payload, indent=2) + "\n")
    tmp.replace(scores_path)


def evaluate(seed: int, outputs_dir: Path, scores_path: Path, only: list[str] | None = None,
             diagnostics_path: Path | None = None) -> dict:
    if scores_path.exists():
        scores_path.unlink()
    methods = discover_methods(outputs_dir, only)
    results = {m.name: json.loads(json.dumps(WORST)) for m in methods}
    status = {m.name: {"failed": True, "reason": "not scored yet"} for m in methods}
    _write(scores_path, results, status)
    if not methods:
        print(f"no methods found under {outputs_dir}")
        return {}

    tmp_root = WORKSPACE / "tmp"
    tmp_root.mkdir(exist_ok=True)
    work = Path(tempfile.mkdtemp(prefix=f"eval_{SLICE}_", dir=tmp_root))
    diagnostics: dict[str, dict] = {}
    try:
        # Phase 1: inputs only.  The plan (which id is which instance, and every
        # label) is dropped before any method runs and rebuilt after they return.
        input_dir = work / "inputs"
        units, id_stream = G.build_plan(seed)
        write_inputs(units, G.assign_ids(units, id_stream), input_dir)
        del units, id_stream

        # Phase 2: run every method's scorer on the same inputs.
        run_errors: dict[str, str | None] = {}
        for method_dir in methods:
            run_errors[method_dir.name] = run_scorer(method_dir, input_dir, work / f"raw_{method_dir.name}.json")

        # Phase 3: rebuild the plan and score the raw outputs.
        units, id_stream = G.build_plan(seed)
        ids = G.assign_ids(units, id_stream)
        for method_dir in methods:
            name = method_dir.name
            err = run_errors[name]
            raw = None
            if err is None:
                raw, err = read_raw(work / f"raw_{name}.json", ids)
            if err is None:
                metrics, diag = score_method(raw, units)
                diagnostics[name] = {"ungated": metrics, **diag}
                if diag["failed_axiom_checks"]:
                    err = "axiom gate failed: " + ", ".join(diag["failed_axiom_checks"])
                else:
                    results[name] = metrics
            status[name] = {"failed": err is not None, "reason": err or ""}
            print(f"[{SLICE}] {name}: {'FAILED - ' + err if err else 'ok'}", flush=True)
            _write(scores_path, results, status)
    finally:
        shutil.rmtree(work, ignore_errors=True)
    if diagnostics_path is not None:
        diagnostics_path.parent.mkdir(parents=True, exist_ok=True)
        diagnostics_path.write_text(json.dumps({"slice": SLICE, "methods": diagnostics, "status": status}, indent=2) + "\n")
    return {"results": results, "status": status, "diagnostics": diagnostics}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--outputs-dir", default="outputs")
    parser.add_argument("--scores", default="scoring/scores_test.json")
    parser.add_argument("--diagnostics", default=None, help="optional JSON path for ungated metrics")
    args = parser.parse_args()
    out = evaluate(SEED, WORKSPACE / args.outputs_dir, WORKSPACE / args.scores, None,
                   Path(args.diagnostics) if args.diagnostics else WORKSPACE / "outputs" / "_eval" / f"{SLICE}_diagnostics.json")
    print(json.dumps({"slice": SLICE, "results": out.get("results", {}), "status": out.get("status", {})}, indent=2))


if __name__ == "__main__":
    sys.exit(main())
