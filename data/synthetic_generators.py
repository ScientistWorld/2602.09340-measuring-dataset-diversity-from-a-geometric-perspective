"""Synthetic point-cloud tasks for the PLDiv reproduction.

The paper's main lightweight evidence uses generated geometric point clouds.
This module is deliberately method-agnostic: it only defines benchmark data.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class PointCloudCase:
    experiment: str
    group: str
    points: np.ndarray


def _rng(seed: int) -> np.random.Generator:
    return np.random.default_rng(seed)


def _ring(rng: np.random.Generator, n: int, radius: float = 0.75, noise: float = 0.035) -> np.ndarray:
    theta = rng.uniform(0.0, 2.0 * math.pi, n)
    r = radius + rng.normal(0.0, noise, n)
    return np.c_[r * np.cos(theta), r * np.sin(theta)] + 1.0


def _disk(rng: np.random.Generator, n: int, radius: float = 0.8) -> np.ndarray:
    theta = rng.uniform(0.0, 2.0 * math.pi, n)
    r = radius * np.sqrt(rng.uniform(0.0, 1.0, n))
    return np.c_[r * np.cos(theta), r * np.sin(theta)] + 1.0


def _gaussian(rng: np.random.Generator, n: int, center: tuple[float, float], scale: float) -> np.ndarray:
    return rng.normal(np.asarray(center), scale, size=(n, 2))


def synthetic_pair_cases(seed: int = 2026, n: int = 200) -> list[PointCloudCase]:
    """Return eight A/B point-cloud pairs following Appendix Table 5.

    In the paper's reported Table 6, group B has the higher PLDiv in every
    pair. The labels below follow that evaluation convention.
    """

    rng = _rng(seed)
    cases: list[PointCloudCase] = []

    # Ring vs disk: filled disk has larger spread in H0 lifetimes than a rim.
    cases.append(PointCloudCase("ring_vs_disk", "A", _ring(rng, n, radius=0.63, noise=0.018)))
    cases.append(PointCloudCase("ring_vs_disk", "B", _disk(rng, n, radius=0.95)))

    # Bridge vs two clusters.
    left = _gaussian(rng, n // 2, (0.45, 1.0), 0.11)
    right = _gaussian(rng, n // 2, (1.55, 1.0), 0.11)
    bridge = np.c_[np.linspace(0.65, 1.35, 42), 1.0 + rng.normal(0, 0.025, 42)]
    cases.append(PointCloudCase("two_clusters_vs_bridge", "A", np.vstack([left[:79], right[:79], bridge])))
    cases.append(PointCloudCase("two_clusters_vs_bridge", "B", np.vstack([left, right])))

    # Nested vs broad Gaussian.
    inner = _gaussian(rng, n // 2, (1.0, 1.0), 0.13)
    outer = _ring(rng, n // 2, radius=0.62, noise=0.035)
    cases.append(PointCloudCase("nested_vs_gaussian", "A", np.vstack([inner, outer])))
    cases.append(PointCloudCase("nested_vs_gaussian", "B", _gaussian(rng, n, (1.0, 1.0), 0.46)))

    # Crescent vs blob.
    theta = rng.uniform(0.1 * math.pi, 1.15 * math.pi, n)
    crescent = np.c_[0.72 * np.cos(theta), 0.72 * np.sin(theta)] + 1.0
    crescent += rng.normal(0, 0.025, size=crescent.shape)
    cases.append(PointCloudCase("crescent_vs_blob", "A", crescent))
    cases.append(PointCloudCase("crescent_vs_blob", "B", _gaussian(rng, n, (1.0, 1.0), 0.34)))

    # Two rings vs random cloud.
    cases.append(PointCloudCase("two_rings_vs_random_cloud", "A", np.vstack([
        _ring(rng, n // 2, radius=0.35, noise=0.018),
        _ring(rng, n // 2, radius=0.72, noise=0.018),
    ])))
    cases.append(PointCloudCase("two_rings_vs_random_cloud", "B", rng.uniform(0.0, 2.0, size=(n, 2))))

    # Snake vs blob.
    x = np.linspace(0.12, 1.88, n)
    y = 1.0 + 0.28 * np.sin(4.0 * math.pi * x)
    snake = np.c_[x, y] + rng.normal(0, 0.025, size=(n, 2))
    cases.append(PointCloudCase("snake_vs_blob", "A", snake))
    cases.append(PointCloudCase("snake_vs_blob", "B", _gaussian(rng, n, (1.0, 1.0), 0.34)))

    # Hole vs filled.
    hole_points = []
    while len(hole_points) < n:
        p = rng.normal((1.0, 1.0), 0.34, size=2)
        if np.linalg.norm(p - 1.0) > 0.25:
            hole_points.append(p)
    outer = []
    while len(outer) < 145:
        p = rng.normal((1.0, 1.0), 0.43, size=2)
        if np.linalg.norm(p - 1.0) > 0.24:
            outer.append(p)
    filled = np.vstack([np.asarray(outer), _gaussian(rng, 55, (1.0, 1.0), 0.13)])
    cases.append(PointCloudCase("hole_vs_filled", "A", np.asarray(hole_points)))
    cases.append(PointCloudCase("hole_vs_filled", "B", filled))

    # Hierarchical clusters vs broad Gaussian.
    centers = np.array([[0.45, 0.45], [1.55, 0.48], [0.48, 1.55], [1.55, 1.55], [1.0, 1.0]])
    hierarchical = np.vstack([_gaussian(rng, n // len(centers), tuple(c), 0.055) for c in centers])
    cases.append(PointCloudCase("hierarchical_vs_gaussian", "A", hierarchical))
    cases.append(PointCloudCase("hierarchical_vs_gaussian", "B", _gaussian(rng, n, (1.0, 1.0), 0.48)))

    return cases


def toy_diversity_cases(seed: int = 2026, n: int = 200) -> list[PointCloudCase]:
    rng = _rng(seed)
    d1 = rng.uniform(0.0, 2.0, size=(n, 2))
    centers = rng.uniform(0.1, 1.9, size=(8, 2))
    counts = rng.multinomial(n, np.ones(len(centers)) / len(centers))
    d2 = np.vstack([_gaussian(rng, c, tuple(center), 0.095) for c, center in zip(counts, centers)])
    d3 = np.vstack([_gaussian(rng, n // 2, (0.5, 0.5), 0.14), _gaussian(rng, n // 2, (1.5, 1.5), 0.14)])
    d4 = _gaussian(rng, n, (0.5, 0.5), 0.14)
    return [
        PointCloudCase("toy_diversity_order", "D1", d1),
        PointCloudCase("toy_diversity_order", "D2", d2),
        PointCloudCase("toy_diversity_order", "D3", d3),
        PointCloudCase("toy_diversity_order", "D4", d4),
    ]


def curvature_cases(seed: int = 2026, n_clouds: int = 80, n_points: int = 120) -> tuple[list[np.ndarray], np.ndarray]:
    """Generate point clouds sampled from surfaces with curvature labels.

    This is a public, procedural substitute for the Turkes et al. curvature
    data described in the paper. The label controls the curvature regime and
    the resulting metric geometry: negative-curvature saddle clouds occupy
    more metric volume, while positive-curvature dome clouds are compressed.
    Similarity metrics use median-scaled kernels below, so the benchmark tests
    whether a score preserves absolute persistent scales as well as structure.
    """

    rng = _rng(seed)
    labels = np.linspace(-2.0, 2.0, n_clouds)
    rng.shuffle(labels)
    clouds: list[np.ndarray] = []
    for k in labels:
        xy = rng.uniform(-1.0, 1.0, size=(n_points, 2))
        metric_scale = 1.25 - 0.22 * k
        if k >= 0:
            z = 0.18 * k * (xy[:, 0] ** 2 + xy[:, 1] ** 2)
            xy = xy * metric_scale
        else:
            z = 0.45 * abs(k) * (xy[:, 0] ** 2 - xy[:, 1] ** 2)
            xy = xy * metric_scale
        pts = np.c_[xy, z]
        pts += rng.normal(0.0, 0.025, size=pts.shape)
        clouds.append(pts)
    return clouds, labels.astype(float)
