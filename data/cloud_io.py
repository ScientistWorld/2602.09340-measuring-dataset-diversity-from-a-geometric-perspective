"""Input/output helpers for diversity scorers (method-agnostic).

The evaluator calls a method's scorer as

    <command> --input-dir DIR --output FILE

``DIR/manifest.json`` lists instance ids; ``DIR/<id>.npy`` is a square,
symmetric float32 distance matrix with a zero diagonal (one dataset; rows are
data points in random order).  The scorer writes ``FILE`` as a JSON object
``{id: score}`` with one finite float per id.

``run_scorer(fn)`` implements that contract for any ``fn(distance_matrix) -> float``.
"""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
from typing import Callable, Iterator

import numpy as np


def iter_inputs(input_dir: str | Path) -> Iterator[tuple[str, np.ndarray]]:
    input_dir = Path(input_dir)
    manifest = json.loads((input_dir / "manifest.json").read_text())
    for cid in manifest["ids"]:
        yield cid, np.load(input_dir / f"{cid}.npy").astype(np.float64)


def write_scores(path: str | Path, scores: dict[str, float]) -> None:
    clean = {}
    for cid, value in scores.items():
        value = float(value)
        if not math.isfinite(value):
            raise ValueError(f"non-finite score for {cid}")
        clean[cid] = value
    Path(path).write_text(json.dumps(clean) + "\n")


def run_scorer(score_fn: Callable[[np.ndarray], float], argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="Score every distance matrix in an input directory.")
    parser.add_argument("--input-dir", required=True)
    parser.add_argument("--output", required=True)
    args, _ = parser.parse_known_args(argv)
    scores = {cid: float(score_fn(dist)) for cid, dist in iter_inputs(args.input_dir)}
    write_scores(args.output, scores)
    print(f"scored {len(scores)} instances -> {args.output}")


def write_scorer_spec(method_dir: str | Path, command: list[str]) -> Path:
    """Write ``<method_dir>/scorer.json`` so the evaluators can find the method."""

    method_dir = Path(method_dir)
    method_dir.mkdir(parents=True, exist_ok=True)
    path = method_dir / "scorer.json"
    path.write_text(json.dumps({"command": list(command)}, indent=2) + "\n")
    return path
