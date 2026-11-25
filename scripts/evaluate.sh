#!/bin/bash
# General evaluation entry point (visible train slice) -> scoring/scores.json.
#
# Self-contained in eval/: it never imports method/. Every outputs/<name>/
# directory is a method; its scorer.json names the command the evaluator runs
# on the benchmark inputs (see briefing/evaluation.md).
#
# Usage:
#   bash scripts/evaluate.sh                 # every method under outputs/
#   bash scripts/evaluate.sh --only pldiv    # a subset

set -e

cd /home/user
# One BLAS thread unless the caller says otherwise (the jobs get one CPU; also keeps runs reproducible).
export OMP_NUM_THREADS=${OMP_NUM_THREADS:-1} OPENBLAS_NUM_THREADS=${OPENBLAS_NUM_THREADS:-1} MKL_NUM_THREADS=${MKL_NUM_THREADS:-1}

mkdir -p scoring

python -m eval.train.evaluate --scores scoring/scores.json "$@"
