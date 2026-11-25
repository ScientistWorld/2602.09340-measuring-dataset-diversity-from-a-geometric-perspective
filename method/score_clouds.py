"""Scorer entry point for PLDiv (the paper's method).

Called by the evaluators as ``python -m method.score_clouds --input-dir DIR --output FILE``.
``python -m method.score_clouds --install outputs/pldiv`` writes the scorer.json
that registers this method.
"""

from __future__ import annotations

import sys

from data.cloud_io import run_scorer, write_scorer_spec
from method.pldiv import pldiv_from_distance_matrix


def main() -> None:
    if len(sys.argv) == 3 and sys.argv[1] == "--install":
        print(write_scorer_spec(sys.argv[2], ["python", "-m", "method.score_clouds"]))
        return
    run_scorer(pldiv_from_distance_matrix)


if __name__ == "__main__":
    main()
