#!/bin/bash
# Held-out test-slice evaluation entry point.
#
# Mirrors scripts/evaluate.sh: read method artifacts from outputs/ and write
# a scoring JSON file. When scoring/scores_train.json exists, this script
# filters to the same method entries that the train slice scored.

set -e

cd /home/user

mkdir -p scoring

python -m eval.test.evaluate --scores scoring/scores_test.json "$@"
