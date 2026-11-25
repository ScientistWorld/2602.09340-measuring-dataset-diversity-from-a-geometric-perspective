#!/bin/bash
# Register the paper's method (PLDiv) as a scorer.
#
# Writes outputs/pldiv/scorer.json, which tells the evaluators to call
#   python -m method.score_clouds --input-dir DIR --output FILE
# on the benchmark's distance matrices. The evaluators generate every input
# themselves; run scripts/evaluate_train.sh afterwards to score it.
#
# Usage:
#   bash scripts/method.sh

set -e

cd /home/user

python -m method.score_clouds --install outputs/pldiv
