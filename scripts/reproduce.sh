#!/bin/bash
# Reproduce the paper's comparison end-to-end on the visible train slice:
# register the baselines and PLDiv, then score them all with scripts/evaluate.sh.
#
# Assumes the container is built (environment/) and the working directory is
# /home/user. No downloads are needed: the evaluators generate every input.

set -e

cd /home/user

bash scripts/baseline.sh
bash scripts/method.sh
bash scripts/evaluate.sh
