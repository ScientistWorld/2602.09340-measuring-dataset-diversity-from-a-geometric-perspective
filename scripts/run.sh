#!/bin/bash
# Example job script submitted via the end-of-turn YAML block.
#
# This runs inside the compute container with:
#   - Your workspace mounted at /home/user
#   - GPU(s) available
#   - No internet access
#
# Make sure all data, code, and dependencies are already in the
# workspace or baked into the container before submitting.

set -e

cd /home/user

python -m method.run_pldiv_experiments --out outputs/pldiv/results.json --seed 2026 --n 200 --curvature-clouds 80
python -m baseline.run_baselines --out outputs/baselines/results.json --seed 2026 --n 200 --curvature-clouds 80
bash scripts/evaluate.sh --include-baselines
python validate.py --compare
