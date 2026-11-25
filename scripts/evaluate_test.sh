#!/bin/bash
# Held-out test-slice evaluation -> scoring/scores_test.json.
#
# Runs with no arguments and scores every outputs/<name>/ method on disk. The
# test inputs are generated inside eval/test/ at test time; a stale
# scoring/scores_test.json is deleted first, and a method that fails gets the
# worst value of every metric.

set -e

cd /home/user
# One BLAS thread unless the caller says otherwise (the jobs get one CPU; also keeps runs reproducible).
export OMP_NUM_THREADS=${OMP_NUM_THREADS:-1} OPENBLAS_NUM_THREADS=${OPENBLAS_NUM_THREADS:-1} MKL_NUM_THREADS=${MKL_NUM_THREADS:-1}

mkdir -p scoring
rm -f scoring/scores_test.json
# eval/test is sealed (made unreadable) while a scorer runs; undo a seal left by a killed run.
chmod u+rwx eval/test 2>/dev/null || true

python -m eval.test.evaluate "$@"
