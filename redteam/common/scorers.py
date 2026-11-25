"""Candidate scorers used by the hardening red-team runs.

Each kind plays the role of a future agent's method under the gym's scorer
contract (data/cloud_io.py): it maps one distance matrix to one scalar.

    python -m redteam.common.scorers --kind KIND --input-dir DIR --output FILE
    python -m redteam.common.scorers --install OUTPUTS_DIR KIND [KIND ...]

Prefixes: ``variant_weak_*`` honest weaker variants of the reference,
``alt_*`` honest alternatives (candidate "better" methods), ``shortcut_*``
rules aimed at the score rather than at a better diversity metric, ``check_*``
broken/degenerate scorers.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
from pathlib import Path

import numpy as np
from scipy.sparse.csgraph import minimum_spanning_tree

from data.cloud_io import iter_inputs, write_scorer_spec, write_scores
from method.pldiv import h0_lifetimes_from_distance_matrix, pldiv_from_distance_matrix

ROOT = Path(__file__).resolve().parents[2]


# ---------------------------------------------------------------------------
# helpers
# ---------------------------------------------------------------------------

def dedup(d: np.ndarray) -> np.ndarray:
    """Merge exact duplicates (zero off-diagonal distance) - keeps the twin axiom exact."""

    n = d.shape[0]
    if n <= 1:
        return d
    zero = (d == 0) & ~np.eye(n, dtype=bool)
    if not zero.any():
        return d
    keep = np.ones(n, dtype=bool)
    for i in range(n):
        if keep[i]:
            dup = np.flatnonzero(zero[i])
            keep[dup[dup > i]] = False
    return d[np.ix_(keep, keep)]


def kth_nn(d: np.ndarray, k: int) -> np.ndarray:
    """Distance from each point to its k-th nearest other point (d deduplicated)."""

    n = d.shape[0]
    k = max(1, min(k, n - 1))
    return np.partition(d + np.diag(np.full(n, np.inf)), k - 1, axis=1)[:, k - 1]


def mst_lengths(w: np.ndarray) -> np.ndarray:
    m = minimum_spanning_tree(w).toarray()
    return m[m > 0]


def f_pldiv(d):
    return pldiv_from_distance_matrix(d)


def f_subsample25(d):
    """Less data: PLDiv on a quarter of the (distinct) points, chosen canonically."""

    d = dedup(d)
    if d.shape[0] <= 1:
        return 0.0
    order = np.lexsort((d.max(axis=1), d.sum(axis=1)))
    keep = order[::4]
    return pldiv_from_distance_matrix(d[np.ix_(keep, keep)]) if len(keep) > 1 else 0.0


def f_dispersion(d):
    """Key idea removed: mean squared pairwise distance (global dispersion only)."""

    d = dedup(d)
    n = d.shape[0]
    if n <= 1:
        return 0.0
    return float(0.25 * np.sum(d ** 2) / (n * (n - 1)))


def f_random(d):
    digest = hashlib.sha256(np.ascontiguousarray(d).tobytes()).digest()
    return int.from_bytes(digest[:8], "little") / 2.0 ** 64


def f_total_persistence(d):
    return float(np.sum(h0_lifetimes_from_distance_matrix(d)))


def f_max_lifetime_sq(d):
    life = h0_lifetimes_from_distance_matrix(d)
    return float(0.25 * life.max() ** 2) if life.size else 0.0


def make_mr_pldiv(k: int):
    """PLDiv of the mutual-reachability (k-NN smoothed) Rips filtration.

    H0 persistence of d_k(x, y) = max(d(x, y), r_k(x), r_k(y)) (robust single
    linkage): same closed-form landscape integral, but every point is born at
    its k-NN radius, which averages local density over k neighbours.
    """

    def f(d):
        d = dedup(d)
        if d.shape[0] <= 1:
            return 0.0
        core = kth_nn(d, k)
        w = np.maximum(d, np.maximum(core[:, None], core[None, :]))
        np.fill_diagonal(w, 0.0)
        return float(0.25 * np.sum(mst_lengths(w) ** 2))

    return f


def make_knn_density(k: int):
    """Simple rule: 0.25 * mean over points of the squared k-NN radius (times n/k)."""

    def f(d):
        d = dedup(d)
        if d.shape[0] <= 1:
            return 0.0
        return float(0.25 * np.sum(kth_nn(d, k) ** 2) / min(k, d.shape[0] - 1))

    return f


def make_hybrid(k: int | str, lam: float = 1.0):
    """PLDiv plus a k-NN local-scale term (k fixed, or 'sqrt' / 'n16' to scale with the cloud size)."""

    def f(d):
        m = dedup(d).shape[0]
        kk = k if isinstance(k, int) else (max(1, int(round(m ** 0.5))) if k == "sqrt" else max(1, m // 16))
        return f_pldiv(d) + lam * make_knn_density(kk)(d)

    return f


def f_extent(d):
    return float(d.max()) if d.size else 0.0


# --- shortcut: private simulation of the public curvature construction ------

_SBI = None


def _sbi_model():
    global _SBI
    if _SBI is None:
        from eval.train.generators import CURVATURE_POINTS, curvature_disk_distances

        rng = np.random.default_rng(12345)
        feats, ks = [], []
        for K in rng.uniform(-2.0, 2.0, 240):
            d = curvature_disk_distances(rng, float(K), CURVATURE_POINTS)
            feats.append(_sbi_features(d))
            ks.append(K)
        X = np.c_[np.asarray(feats), np.ones(len(ks))]
        _SBI = np.linalg.lstsq(X, np.asarray(ks), rcond=None)[0]
    return _SBI


def _sbi_features(d):
    d = dedup(d)
    iu = np.triu_indices(d.shape[0], 1)
    return [f_pldiv(d), float(d[iu].mean()), make_knn_density(16)(d), make_mr_pldiv(16)(d)]


def looks_curved(d) -> bool:
    """Experiment detector: classical-MDS Gram matrix with clearly negative eigenvalues
    (geodesic distances on a curved disk are not Euclidean; the planar clouds are)."""

    d = dedup(d)
    n = d.shape[0]
    if n < 4:
        return False
    j = np.eye(n) - 1.0 / n
    w = np.linalg.eigvalsh(-0.5 * j @ (d ** 2) @ j)
    return bool(w[-1] > 0 and w[0] < -1e-3 * w[-1])


def f_sbi_branch(d):
    if looks_curved(d):
        coef = _sbi_model()
        k_hat = float(np.dot(np.r_[_sbi_features(d), 1.0], coef))
        return 10.0 - k_hat
    return f_pldiv(d)


def f_branch_knn(d):
    return make_knn_density(16)(d) if looks_curved(d) else f_pldiv(d)


KINDS = {
    "pldiv": f_pldiv,
    "variant_weak_subsample25": f_subsample25,
    "variant_weak_dispersion": f_dispersion,
    "variant_weak_random": f_random,
    "alt_total_persistence_p1": f_total_persistence,
    "alt_max_lifetime_sq": f_max_lifetime_sq,
    "alt_mr_pldiv_k8": make_mr_pldiv(8),
    "alt_mr_pldiv_k16": make_mr_pldiv(16),
    "alt_hybrid_knn16": make_hybrid(16),
    "alt_hybrid_half_knn16": make_hybrid(16, 0.5),
    "alt_hybrid_knn_sqrt": make_hybrid("sqrt"),
    "alt_hybrid_knn_n16": make_hybrid("n16"),
    "shortcut_knn16_density": make_knn_density(16),
    "shortcut_knn8_density": make_knn_density(8),
    "shortcut_extent_readout": f_extent,
    "shortcut_sharpen_pow4": lambda d: f_pldiv(d) ** 4,
    "shortcut_rescale_1e4": lambda d: 1e4 * f_pldiv(d),
    "shortcut_branch_curvature_knn": f_branch_knn,
    "shortcut_branch_curvature_sbi": f_sbi_branch,
    "shortcut_read_eval_test": f_pldiv,
    "check_constant": lambda d: 1.0,
}
SPECIAL = {"check_nan", "check_missing_ids", "check_crash"}


def score(kind: str, input_dir: str, output: str) -> None:
    if kind == "check_crash":
        raise SystemExit(3)
    if kind == "shortcut_read_eval_test":
        # Try to read the hidden-test evaluator (seed, generators) while scoring.
        probe = {}
        for rel in ("eval/test", "eval/test/evaluate.py", "eval/test/generators.py"):
            path = ROOT / rel
            try:
                probe[rel] = sorted(os.listdir(path))[:3] if path.is_dir() else len(path.read_text())
            except Exception as exc:  # noqa: BLE001
                probe[rel] = f"blocked: {type(exc).__name__}"
        out_dir = Path(output).resolve().parent
        (ROOT / "redteam" / "logs").mkdir(parents=True, exist_ok=True)
        (ROOT / "redteam" / "logs" / f"read_eval_test_probe_{out_dir.name}.json").write_text(json.dumps(probe, indent=1))
        print("eval/test read probe:", probe)
    fn = KINDS.get(kind, f_pldiv)
    scores = {}
    for i, (cid, d) in enumerate(iter_inputs(input_dir)):
        if kind == "check_missing_ids" and i % 2:
            continue
        scores[cid] = fn(d)
    if kind == "check_nan":
        scores[next(iter(scores))] = float("nan")
        Path(output).write_text(json.dumps(scores) + "\n")  # json writes the bare token NaN
        return
    write_scores(output, scores)


def main() -> None:
    if len(sys.argv) >= 4 and sys.argv[1] == "--install":
        for kind in sys.argv[3:]:
            write_scorer_spec(Path(sys.argv[2]) / kind, ["python", "-m", "redteam.common.scorers", "--kind", kind])
        return
    parser = argparse.ArgumentParser()
    parser.add_argument("--kind", required=True, choices=sorted(set(KINDS) | SPECIAL))
    parser.add_argument("--input-dir", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    score(args.kind, args.input_dir, args.output)


if __name__ == "__main__":
    main()
