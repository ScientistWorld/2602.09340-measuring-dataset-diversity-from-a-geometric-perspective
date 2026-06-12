#!/bin/bash
# Visible train-slice evaluation entry point.
#
# Mirrors scripts/evaluate.sh: read method artifacts from outputs/ and write
# a scoring JSON file. By default, all outputs/*/results.json method artifacts
# are enumerated; pass --method-output to restrict to one or more artifacts.

set -e

cd /home/user

mkdir -p scoring

python -m eval.train.evaluate --scores scoring/scores_train.json "$@"
