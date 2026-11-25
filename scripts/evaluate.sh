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

mkdir -p scoring

python -m eval.train.evaluate --scores scoring/scores.json "$@"
