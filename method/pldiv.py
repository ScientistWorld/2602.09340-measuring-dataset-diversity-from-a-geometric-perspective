"""Persistence-landscape diversity (PLDiv) from H0 persistent homology."""

from __future__ import annotations

import heapq

import numpy as np
from scipy.spatial.distance import pdist, squareform
from scipy.sparse.csgraph import minimum_spanning_tree


def pairwise_distances(points: np.ndarray) -> np.ndarray:
    points = np.asarray(points, dtype=float)
    if points.ndim != 2:
        raise ValueError("points must be a 2D array")
    return squareform(pdist(points, metric="euclidean"))


def h0_lifetimes_from_distance_matrix(distance_matrix: np.ndarray) -> np.ndarray:
    """Return finite H0 persistence lifetimes for a Vietoris-Rips filtration.

    For H0, finite death times are exactly the edge lengths of the Euclidean
    minimum spanning tree. Birth times are all zero, so lifetimes equal MST
    edge weights. This is the computational shortcut used by the paper for
    large sparse Rips graphs, specialized here to exact dense distances.
    """

    distances = np.asarray(distance_matrix, dtype=float)
    if distances.ndim != 2 or distances.shape[0] != distances.shape[1]:
        raise ValueError("distance_matrix must be square")
    if distances.shape[0] <= 1:
        return np.asarray([], dtype=float)
    off_diagonal = distances[~np.eye(distances.shape[0], dtype=bool)]
    if np.any(off_diagonal == 0):
        return _kruskal_h0_lifetimes(distances)
    mst = minimum_spanning_tree(distances).toarray()
    lifetimes = mst[mst > 0]
    return lifetimes.astype(float)


def _kruskal_h0_lifetimes(distances: np.ndarray) -> np.ndarray:
    """Dense H0 persistence with zero-length duplicate merges preserved."""

    n = distances.shape[0]
    parent = np.arange(n)
    rank = np.zeros(n, dtype=int)

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = int(parent[x])
        return x

    def union(a: int, b: int) -> bool:
        root_a = find(a)
        root_b = find(b)
        if root_a == root_b:
            return False
        if rank[root_a] < rank[root_b]:
            root_a, root_b = root_b, root_a
        parent[root_b] = root_a
        if rank[root_a] == rank[root_b]:
            rank[root_a] += 1
        return True

    rows, cols = np.triu_indices(n, k=1)
    order = np.argsort(distances[rows, cols], kind="mergesort")
    lifetimes: list[float] = []
    for idx in order:
        i = int(rows[idx])
        j = int(cols[idx])
        if union(i, j):
            lifetimes.append(float(distances[i, j]))
            if len(lifetimes) == n - 1:
                break
    return np.asarray(lifetimes, dtype=float)


def pldiv_from_distance_matrix(distance_matrix: np.ndarray) -> float:
    lifetimes = h0_lifetimes_from_distance_matrix(distance_matrix)
    return float(0.25 * np.sum(lifetimes ** 2))


def pldiv(points: np.ndarray) -> float:
    return pldiv_from_distance_matrix(pairwise_distances(points))


def sparse_pldiv(points: np.ndarray, k_neighbors: int = 12) -> float:
    """Approximate PLDiv by computing an MST on a k-nearest-neighbor graph.

    The paper's sparse Rips variant prunes the graph before H0 persistence.
    This implementation keeps the same computation family for scalable tests:
    it builds a symmetric kNN graph and computes an MST over available edges.
    """

    distances = pairwise_distances(points)
    n = distances.shape[0]
    if n <= 1:
        return 0.0
    k = min(max(1, k_neighbors), n - 1)
    graph = np.full_like(distances, np.inf)
    for i in range(n):
        idx = np.argpartition(distances[i], k + 1)[: k + 1]
        for j in idx:
            if i != j:
                graph[i, j] = distances[i, j]
                graph[j, i] = distances[i, j]

    # Prim over the sparse graph; fall back to exact if kNN is disconnected.
    visited = np.zeros(n, dtype=bool)
    visited[0] = True
    heap: list[tuple[float, int]] = []
    for j in np.flatnonzero(np.isfinite(graph[0])):
        heapq.heappush(heap, (float(graph[0, j]), int(j)))
    lifetimes: list[float] = []
    while heap and len(lifetimes) < n - 1:
        weight, j = heapq.heappop(heap)
        if visited[j]:
            continue
        visited[j] = True
        lifetimes.append(weight)
        for nxt in np.flatnonzero(np.isfinite(graph[j])):
            if not visited[nxt]:
                heapq.heappush(heap, (float(graph[j, nxt]), int(nxt)))
    if len(lifetimes) != n - 1:
        return pldiv_from_distance_matrix(distances)
    return float(0.25 * np.sum(np.asarray(lifetimes) ** 2))
