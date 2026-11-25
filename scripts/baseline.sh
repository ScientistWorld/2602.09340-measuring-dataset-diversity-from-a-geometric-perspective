#!/bin/bash
# Register the paper's baselines (Vendi Score RBF/L1, DCScore RBF/L1, MagArea)
# as scorers, one directory per baseline: <dir>/<metric>/scorer.json.
#
# Usage:
#   bash scripts/baseline.sh            # registers under outputs/
#   bash scripts/baseline.sh some/dir   # registers under some/dir/ (diagnostic runs)

set -e

cd /home/user

python -m baseline.score_clouds --install "${1:-outputs}"
