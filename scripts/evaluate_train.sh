#!/bin/bash
# Visible train-slice evaluation -> scoring/scores_train.json.
#
# Scores every outputs/<name>/ method (pass --only NAME ... for a subset). The
# evaluator generates the train inputs from a public seed, runs each method's
# scorer once, and recomputes every metric from the raw per-instance scores.

set -e

cd /home/user
# One BLAS thread unless the caller says otherwise (the jobs get one CPU; also keeps runs reproducible).
export OMP_NUM_THREADS=${OMP_NUM_THREADS:-1} OPENBLAS_NUM_THREADS=${OPENBLAS_NUM_THREADS:-1} MKL_NUM_THREADS=${MKL_NUM_THREADS:-1}

mkdir -p scoring

python -m eval.train.evaluate --scores scoring/scores_train.json "$@"
