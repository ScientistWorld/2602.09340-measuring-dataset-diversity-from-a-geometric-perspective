"""Reference diversity metrics compared against PLDiv in the paper (Vendi, DCScore, MagArea).

All functions take a pairwise distance matrix, as the paper computes every
metric "on Euclidean distance matrices" (Sec. 5.1).
"""

from __future__ import annotations

import numpy as np
from scipy.special import logsumexp


def _median_scale(distances: np.ndarray) -> float:
    nonzero = distances[distances > 0]
    return max(float(np.median(nonzero)) if nonzero.size else 1.0, 1e-8)


def rbf_similarity_from_distances(distances: np.ndarray) -> np.ndarray:
    sigma = _median_scale(distances)
    return np.exp(-(distances ** 2) / (2.0 * sigma ** 2))


def laplacian_similarity_from_distances(distances: np.ndarray) -> np.ndarray:
    return np.exp(-distances / _median_scale(distances))


def vendi_score(similarity: np.ndarray) -> float:
    similarity = np.asarray(similarity, dtype=float)
    n = similarity.shape[0]
    eigvals = np.clip(np.linalg.eigvalsh(similarity / max(n, 1)), 0.0, None)
    total = eigvals.sum()
    if total <= 0:
        return 0.0
    probs = eigvals / total
    probs = probs[probs > 1e-12]
    return float(np.exp(-np.sum(probs * np.log(probs))))


def dcscore(similarity: np.ndarray, tau: float = 0.1) -> float:
    logits = np.asarray(similarity, dtype=float) / tau
    log_probs = logits - logsumexp(logits, axis=1, keepdims=True)
    return float(np.trace(np.exp(log_probs)))


def magnitude_from_distances(distances: np.ndarray, scale: float) -> float:
    kernel = np.exp(-scale * distances) + 1e-6 * np.eye(distances.shape[0])
    try:
        weights = np.linalg.solve(kernel, np.ones(kernel.shape[0]))
    except np.linalg.LinAlgError:
        weights = np.linalg.lstsq(kernel, np.ones(kernel.shape[0]), rcond=None)[0]
    return float(np.sum(weights))


def magarea_from_distances(distances: np.ndarray, n_scales: int = 12) -> float:
    nonzero = distances[distances > 0]
    max_d = float(np.percentile(nonzero, 95)) if nonzero.size else 1.0
    scales = np.linspace(0.05, 2.0 / max(max_d, 1e-8), n_scales)
    mags = np.asarray([magnitude_from_distances(distances, s) for s in scales], dtype=float)
    return float(np.trapezoid(mags, scales))


METRICS = {
    "vendi_rbf": lambda d: vendi_score(rbf_similarity_from_distances(d)),
    "vendi_l1": lambda d: vendi_score(laplacian_similarity_from_distances(d)),
    "dcscore_rbf": lambda d: dcscore(rbf_similarity_from_distances(d)),
    "dcscore_l1": lambda d: dcscore(laplacian_similarity_from_distances(d)),
    "magarea": magarea_from_distances,
}
