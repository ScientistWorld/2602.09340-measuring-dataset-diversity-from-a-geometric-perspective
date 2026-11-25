"""Benchmark instances for the held-out test slice (seed kept in eval/test only).

Every instance is handed to a method as a symmetric distance matrix with a zero
diagonal.  Point order inside every matrix is randomly permuted.

Experiments (paper section in brackets):
  synthetic_geometry_pairs  eight A/B geometry pairs        [Sec. 5.1, Table 5]
  toy_diversity_order       D1 > D2 > D3 > D4 toy sets       [Fig. 1, App. D.1]
  axiomatic_properties      exact axiom probes + long tail   [Sec. 4.2, App. C.2, D.2]
  curvature_regression      unit geodesic disks, K in [-2,2] [Sec. 5.2, App. D.4]

The curvature clouds follow the construction of Turkes et al. (2022) / Bubenik
et al. (2020): points uniform (by area) in the geodesic disk of radius 1 on the
surface of constant curvature K, with intrinsic geodesic distances.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field

import numpy as np
from scipy.spatial.distance import pdist, squareform

PAIR_TYPES = (
    "ring_vs_disk",
    "two_clusters_vs_bridge",
    "nested_vs_gaussian",
    "crescent_vs_blob",
    "two_rings_vs_random_cloud",
    "snake_vs_blob",
    "hole_vs_filled",
    "hierarchical_vs_gaussian",
)
PAIR_SIZES = (25, 50, 200)
PAIR_REPLICATES = 20

TOY_SIZES = (25, 50, 200)
TOY_REPLICATES = 30
TOY_GROUPS = ("D1", "D2", "D3", "D4")

TAIL_LEVELS = (0, 20, 40, 60, 80, 100)
TAIL_REPLICATES = 20
TAIL_N = 200

CURVATURE_CLOUDS = 300
CURVATURE_POINTS = 500

AXIOM_BASES = (
    ("uniform_2d", 60),
    ("two_clusters_2d", 100),
    ("gaussian_5d", 80),
    ("hyperbolic_disk", 120),
    ("spherical_disk", 120),
    ("hawkes_2d", 50),
)
AXIOM_DILATIONS = (0.5, 1.5, 3.0)
AXIOM_PROBES = ("base", "perm1", "perm2", "dup_one", "dup_many", "dil_0.5", "dil_1.5", "dil_3.0",
                "collapse", "equidistant")


@dataclass
class Unit:
    """One generation unit: produces one or more matrices from one seed."""

    experiment: str
    meta: dict
    roles: tuple[str, ...]
    seed: np.random.SeedSequence = field(repr=False)


def euclidean(points: np.ndarray) -> np.ndarray:
    return squareform(pdist(np.asarray(points, dtype=float)))


# ---------------------------------------------------------------------------
# 2D shapes (paper Table 5 / Fig. 1 descriptions)
# ---------------------------------------------------------------------------

def _ring(rng, n, radius, noise):
    theta = rng.uniform(0.0, 2.0 * math.pi, n)
    r = radius + rng.normal(0.0, noise, n)
    return np.c_[r * np.cos(theta), r * np.sin(theta)] + 1.0


def _disk(rng, n, radius):
    theta = rng.uniform(0.0, 2.0 * math.pi, n)
    r = radius * np.sqrt(rng.uniform(0.0, 1.0, n))
    return np.c_[r * np.cos(theta), r * np.sin(theta)] + 1.0


def _gauss(rng, n, center, scale):
    return rng.normal(np.asarray(center, dtype=float), scale, size=(n, 2))


def _annular_gauss(rng, n, scale, hole):
    out = np.empty((0, 2))
    while len(out) < n:
        p = rng.normal(1.0, scale, size=(2 * n + 8, 2))
        p = p[np.linalg.norm(p - 1.0, axis=1) > hole]
        out = np.vstack([out, p])
    return out[:n]


def pair_points(rng: np.random.Generator, kind: str, n: int) -> tuple[np.ndarray, np.ndarray]:
    """Return (A, B); B is the member with the richer geometry (paper Table 5)."""

    half = n // 2
    if kind == "ring_vs_disk":
        return _ring(rng, n, 0.63, 0.018), _disk(rng, n, 0.95)
    if kind == "two_clusters_vs_bridge":
        left = _gauss(rng, half, (0.45, 1.0), 0.11)
        right = _gauss(rng, n - half, (1.55, 1.0), 0.11)
        keep = int(round(0.395 * n))
        n_bridge = n - 2 * keep
        bridge = np.c_[np.linspace(0.65, 1.35, n_bridge), 1.0 + rng.normal(0.0, 0.025, n_bridge)]
        return np.vstack([left[:keep], right[:keep], bridge]), np.vstack([left, right])
    if kind == "nested_vs_gaussian":
        nested = np.vstack([_gauss(rng, half, (1.0, 1.0), 0.13), _ring(rng, n - half, 0.62, 0.035)])
        return nested, _gauss(rng, n, (1.0, 1.0), 0.46)
    if kind == "crescent_vs_blob":
        theta = rng.uniform(0.1 * math.pi, 1.15 * math.pi, n)
        crescent = np.c_[0.72 * np.cos(theta), 0.72 * np.sin(theta)] + 1.0
        crescent += rng.normal(0.0, 0.025, size=crescent.shape)
        return crescent, _gauss(rng, n, (1.0, 1.0), 0.34)
    if kind == "two_rings_vs_random_cloud":
        rings = np.vstack([_ring(rng, half, 0.35, 0.018), _ring(rng, n - half, 0.72, 0.018)])
        return rings, rng.uniform(0.0, 2.0, size=(n, 2))
    if kind == "snake_vs_blob":
        x = np.linspace(0.12, 1.88, n)
        snake = np.c_[x, 1.0 + 0.28 * np.sin(4.0 * math.pi * x)] + rng.normal(0.0, 0.025, size=(n, 2))
        return snake, _gauss(rng, n, (1.0, 1.0), 0.34)
    if kind == "hole_vs_filled":
        hole = _annular_gauss(rng, n, 0.34, 0.25)
        n_outer = int(round(0.725 * n))
        filled = np.vstack([_annular_gauss(rng, n_outer, 0.43, 0.24), _gauss(rng, n - n_outer, (1.0, 1.0), 0.13)])
        return hole, filled
    if kind == "hierarchical_vs_gaussian":
        centers = np.array([[0.45, 0.45], [1.55, 0.48], [0.48, 1.55], [1.55, 1.55], [1.0, 1.0]])
        counts = [n // 5 + (1 if i < n % 5 else 0) for i in range(5)]
        hier = np.vstack([_gauss(rng, c, tuple(ctr), 0.055) for c, ctr in zip(counts, centers)])
        return hier, _gauss(rng, n, (1.0, 1.0), 0.48)
    raise ValueError(kind)


def _poisson_cluster_hawkes(rng, mu=91.0, alpha=0.6, sigma=0.05, side=2.0):
    """Self-exciting (Hawkes) spatial point process on [0, side]^2.

    Immigrants: Poisson(mu) points uniform on the square.  Every point has
    Poisson(alpha) offspring displaced by N(0, sigma^2 I); offspring outside the
    square are dropped.  Base intensity 91 and excitation 0.6 follow App. D.1.
    """

    gen = rng.uniform(0.0, side, size=(rng.poisson(mu), 2))
    pts = [gen]
    while len(gen):
        counts = rng.poisson(alpha, size=len(gen))
        parents = np.repeat(gen, counts, axis=0)
        kids = parents + rng.normal(0.0, sigma, size=parents.shape)
        kids = kids[np.all((kids >= 0.0) & (kids <= side), axis=1)]
        pts.append(kids)
        gen = kids
    return np.vstack(pts)


def hawkes_points(rng, n):
    while True:
        pts = _poisson_cluster_hawkes(rng)
        if len(pts) >= n:
            return pts[rng.choice(len(pts), size=n, replace=False)]


def toy_points(rng, group, n):
    cov_scale = math.sqrt(0.02)
    if group == "D1":
        return rng.uniform(0.0, 2.0, size=(n, 2))
    if group == "D2":
        return hawkes_points(rng, n)
    if group == "D3":
        return np.vstack([_gauss(rng, n // 2, (0.5, 0.5), cov_scale), _gauss(rng, n - n // 2, (1.5, 1.5), cov_scale)])
    if group == "D4":
        return _gauss(rng, n, (0.5, 0.5), cov_scale)
    raise ValueError(group)


def long_tail_points(rng, m, n=TAIL_N):
    """App. D.2: D4 core with n - m points plus m points uniform on [0, 2]^2."""

    core = _gauss(rng, n - m, (0.5, 0.5), math.sqrt(0.02))
    tail = rng.uniform(0.0, 2.0, size=(m, 2))
    return np.vstack([core, tail])


# ---------------------------------------------------------------------------
# Constant-curvature unit disks (Turkes et al. 2022; Bubenik et al. 2020)
# ---------------------------------------------------------------------------

def curvature_disk_distances(rng: np.random.Generator, K: float, n: int) -> np.ndarray:
    theta = rng.uniform(0.0, 2.0 * math.pi, n)
    u = rng.uniform(0.0, 1.0, n)
    if abs(K) < 1e-12:
        r = np.sqrt(u)
        return euclidean(np.c_[r * np.cos(theta), r * np.sin(theta)])
    s = math.sqrt(abs(K))
    R = 1.0 / s
    if K > 0:
        r = (2.0 / s) * np.arcsin(np.sqrt(u) * math.sin(s / 2.0))
        p = R * np.c_[np.sin(r / R) * np.cos(theta), np.sin(r / R) * np.sin(theta), np.cos(r / R)]
        chord = euclidean(p)
        return 2.0 * R * np.arcsin(np.clip(chord / (2.0 * R), 0.0, 1.0))
    r = (2.0 / s) * np.arcsinh(np.sqrt(u) * math.sinh(s / 2.0))
    p = R * np.c_[np.sinh(r / R) * np.cos(theta), np.sinh(r / R) * np.sin(theta), np.cosh(r / R)]
    diff = p[:, None, :] - p[None, :, :]
    mink = diff[..., 0] ** 2 + diff[..., 1] ** 2 - diff[..., 2] ** 2
    dist = 2.0 * R * np.arcsinh(np.sqrt(np.clip(mink, 0.0, None)) / (2.0 * R))
    np.fill_diagonal(dist, 0.0)
    return 0.5 * (dist + dist.T)


def axiom_base(rng, kind, n):
    if kind == "uniform_2d":
        return euclidean(rng.uniform(0.0, 2.0, size=(n, 2)))
    if kind == "two_clusters_2d":
        return euclidean(toy_points(rng, "D3", n))
    if kind == "gaussian_5d":
        return euclidean(rng.normal(0.0, 1.0, size=(n, 5)))
    if kind == "hyperbolic_disk":
        return curvature_disk_distances(rng, -1.5, n)
    if kind == "spherical_disk":
        return curvature_disk_distances(rng, 1.5, n)
    if kind == "hawkes_2d":
        return euclidean(hawkes_points(rng, n))
    raise ValueError(kind)


def axiom_probe(base: np.ndarray, probe: str, rng: np.random.Generator) -> np.ndarray:
    n = base.shape[0]
    if probe in ("base", "perm1", "perm2"):
        return base
    if probe == "dup_one":
        idx = np.r_[np.arange(n), rng.integers(n)]
        return base[np.ix_(idx, idx)]
    if probe == "dup_many":
        extra = rng.choice(n, size=max(1, n // 4), replace=False)
        idx = np.r_[np.arange(n), extra]
        return base[np.ix_(idx, idx)]
    if probe.startswith("dil_"):
        return float(probe[4:]) * base
    if probe == "collapse":
        return np.zeros_like(base)
    if probe == "equidistant":
        return float(base.max()) * (1.0 - np.eye(n))
    raise ValueError(probe)


# ---------------------------------------------------------------------------
# Plan and generation
# ---------------------------------------------------------------------------

def build_plan(seed: int) -> tuple[list[Unit], np.random.SeedSequence]:
    """Deterministic list of generation units plus the stream used for ids."""

    root = np.random.SeedSequence(seed)
    exp_streams = dict(zip(
        ("pairs", "toy", "tail", "curvature", "axioms", "ids"), root.spawn(6)))
    units: list[Unit] = []

    pair_meta = [(kind, n, rep) for kind in PAIR_TYPES for n in PAIR_SIZES for rep in range(PAIR_REPLICATES)]
    for (kind, n, rep), ss in zip(pair_meta, exp_streams["pairs"].spawn(len(pair_meta))):
        units.append(Unit("synthetic_geometry_pairs", {"pair": kind, "n": n, "rep": rep}, ("A", "B"), ss))

    toy_meta = [(n, rep) for n in TOY_SIZES for rep in range(TOY_REPLICATES)]
    for (n, rep), ss in zip(toy_meta, exp_streams["toy"].spawn(len(toy_meta))):
        units.append(Unit("toy_diversity_order", {"n": n, "rep": rep}, TOY_GROUPS, ss))

    tail_meta = [(m, rep) for m in TAIL_LEVELS for rep in range(TAIL_REPLICATES)]
    for (m, rep), ss in zip(tail_meta, exp_streams["tail"].spawn(len(tail_meta))):
        units.append(Unit("effective_size_long_tail", {"m": m, "rep": rep}, ("cloud",), ss))

    ks = np.linspace(-2.0, 2.0, CURVATURE_CLOUDS)
    for i, (K, ss) in enumerate(zip(ks, exp_streams["curvature"].spawn(CURVATURE_CLOUDS))):
        units.append(Unit("curvature_regression", {"K": float(K), "index": i}, ("cloud",), ss))

    for (kind, n), ss in zip(AXIOM_BASES, exp_streams["axioms"].spawn(len(AXIOM_BASES))):
        units.append(Unit("axiom_probes", {"base": kind, "n": n}, AXIOM_PROBES, ss))

    return units, exp_streams["ids"]


def generate_unit(unit: Unit) -> dict[str, np.ndarray]:
    """Return role -> distance matrix (float64) with randomly permuted point order."""

    rng = np.random.default_rng(unit.seed)
    out: dict[str, np.ndarray] = {}
    if unit.experiment == "synthetic_geometry_pairs":
        a, b = pair_points(rng, unit.meta["pair"], unit.meta["n"])
        out = {"A": euclidean(a), "B": euclidean(b)}
    elif unit.experiment == "toy_diversity_order":
        out = {g: euclidean(toy_points(rng, g, unit.meta["n"])) for g in TOY_GROUPS}
    elif unit.experiment == "effective_size_long_tail":
        out = {"cloud": euclidean(long_tail_points(rng, unit.meta["m"]))}
    elif unit.experiment == "curvature_regression":
        out = {"cloud": curvature_disk_distances(rng, unit.meta["K"], CURVATURE_POINTS)}
    elif unit.experiment == "axiom_probes":
        base = axiom_base(rng, unit.meta["base"], unit.meta["n"])
        out = {probe: axiom_probe(base, probe, rng) for probe in AXIOM_PROBES}
    else:
        raise ValueError(unit.experiment)

    shuffled: dict[str, np.ndarray] = {}
    for role, mat in out.items():
        perm = rng.permutation(mat.shape[0])
        shuffled[role] = np.ascontiguousarray(mat[np.ix_(perm, perm)])
    return shuffled


def assign_ids(units: list[Unit], id_stream: np.random.SeedSequence) -> list[tuple[str, int, str]]:
    """Shuffle all (unit, role) slots across experiments and give opaque ids."""

    slots = [(ui, role) for ui, unit in enumerate(units) for role in unit.roles]
    order = np.random.default_rng(id_stream).permutation(len(slots))
    return [(f"x{rank:05d}", slots[i][0], slots[i][1]) for rank, i in enumerate(order)]
