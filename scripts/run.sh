#!/bin/bash
# Compute job: reproduce the reference end to end, then (hardening only) the red-team.
#
#   1. Register PLDiv and score it on the visible train slice
#      (scoring/scores_train.json, scoring/scores.json) and on the hidden test
#      (scoring/scores_test.json) - the reference every attempt is ranked against.
#   2. redteam/run_all.sh: paired hidden-test run of variants, shortcuts and the
#      paper's baselines, a stale-file check and a seed-noise diagnostic. It saves
#      and restores outputs/ and the score files from step 1.

cd /home/user

echo "== reference $(date -u +%FT%TZ)"
rm -rf outputs
set -e
bash scripts/method.sh
bash scripts/evaluate_train.sh
bash scripts/evaluate.sh
bash scripts/evaluate_test.sh
set +e
python validate.py --compare

if [ "${SKIP_REDTEAM:-0}" != "1" ] && [ -f redteam/run_all.sh ]; then
  echo "== red-team $(date -u +%FT%TZ)"
  bash redteam/run_all.sh
fi
python validate.py
echo "== done $(date -u +%FT%TZ)"
