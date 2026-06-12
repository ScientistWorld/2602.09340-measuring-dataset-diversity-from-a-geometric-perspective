"""Reference diversity metrics compared against PLDiv in the paper."""

from __future__ import annotations

import numpy as np
from scipy.spatial.distance import pdist, squareform
from scipy.special import logsumexp


def distance_matrix(points: np.ndarray) -> np.ndarray:
    return squareform(pdist(np.asarray(points, dtype=float), metric="euclidean"))


def rbf_similarity_from_distances(distances: np.ndarray) -> np.ndarray:
    nonzero = distances[distances > 0]
    sigma = float(np.median(nonzero)) if nonzero.size else 1.0
    sigma = max(sigma, 1e-8)
    return np.exp(-(distances ** 2) / (2.0 * sigma ** 2))


def laplacian_similarity_from_distances(distances: np.ndarray) -> np.ndarray:
    nonzero = distances[distances > 0]
    scale = float(np.median(nonzero)) if nonzero.size else 1.0
    scale = max(scale, 1e-8)
    return np.exp(-distances / scale)


def vendi_score(similarity: np.ndarray) -> float:
    similarity = np.asarray(similarity, dtype=float)
    n = similarity.shape[0]
    kernel = similarity / max(n, 1)
    eigvals = np.linalg.eigvalsh(kernel)
    eigvals = np.clip(eigvals, 0.0, None)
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


def magnitude(points: np.ndarray, scale: float) -> float:
    distances = distance_matrix(points)
    kernel = np.exp(-scale * distances)
    try:
        weights = np.linalg.solve(kernel + 1e-6 * np.eye(kernel.shape[0]), np.ones(kernel.shape[0]))
    except np.linalg.LinAlgError:
        weights = np.linalg.lstsq(kernel + 1e-6 * np.eye(kernel.shape[0]), np.ones(kernel.shape[0]), rcond=None)[0]
    return float(np.sum(weights))


def magarea(points: np.ndarray, n_scales: int = 12) -> float:
    distances = distance_matrix(points)
    nonzero = distances[distances > 0]
    max_d = float(np.percentile(nonzero, 95)) if nonzero.size else 1.0
    scales = np.linspace(0.05, 2.0 / max(max_d, 1e-8), n_scales)
    mags = np.asarray([magnitude(points, s) for s in scales], dtype=float)
    return float(np.trapezoid(mags, scales))
