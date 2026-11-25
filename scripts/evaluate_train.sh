#!/bin/bash
# Visible train-slice evaluation -> scoring/scores_train.json.
#
# Scores every outputs/<name>/ method (pass --only NAME ... for a subset). The
# evaluator generates the train inputs from a public seed, runs each method's
# scorer once, and recomputes every metric from the raw per-instance scores.

set -e

cd /home/user

mkdir -p scoring

python -m eval.train.evaluate --scores scoring/scores_train.json "$@"
