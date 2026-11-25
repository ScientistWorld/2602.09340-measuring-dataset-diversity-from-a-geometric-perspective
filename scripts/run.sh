#!/bin/bash
# Compute job: reproduce the reference (the paper's method, PLDiv) end to end.
#
#   1. Register PLDiv and score it on the visible train slice
#      (scoring/scores_train.json, scoring/scores.json) and on the hidden test
#      (scoring/scores_test.json) - the reference every attempt is ranked against.
#      A forged scoring/scores_test.json is planted first; the hidden test must replace it.
#   2. Only with RUN_REDTEAM=1: redteam/run_all.sh - paired runs of variants,
#      shortcuts and baselines, seed noise, ranks (see HARDENING.md). Resumable;
#      does not touch outputs/ or scoring/.
# Both stages are skipped when already completed for the same code (jobs can be preempted).

cd /home/user
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
chmod u+rwx eval/test 2>/dev/null || true
mkdir -p tmp/job_markers
STAMP=$(python -m redteam.common.stamp 2>/dev/null || date +%s)
MARK=tmp/job_markers/reference_$STAMP.done

if [ ! -f "$MARK" ]; then
  echo "== reference $(date -u +%FT%TZ)"
  rm -rf outputs
  set -e
  bash scripts/method.sh
  bash scripts/evaluate_train.sh
  bash scripts/evaluate.sh
  mkdir -p redteam/stale_check
  echo '{"slice": "test", "experiments": {"curvature_regression": {"results": {"pldiv": {"mse": 0.0001}, "ghost_method": {"mse": 0.0}}}}}' > scoring/scores_test.json
  cp scoring/scores_test.json redteam/stale_check/forged_before.json
  bash scripts/evaluate_test.sh
  cp scoring/scores_test.json redteam/stale_check/after_reference_test.json
  set +e
  python validate.py --compare && touch "$MARK"
else
  echo "== reference already done for code $STAMP"
fi

if [ "${RUN_REDTEAM:-0}" = "1" ] && [ -f redteam/run_all.sh ]; then
  echo "== red-team $(date -u +%FT%TZ)"
  bash redteam/run_all.sh
fi
python validate.py
echo "== done $(date -u +%FT%TZ)"
