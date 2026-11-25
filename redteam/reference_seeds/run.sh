#!/bin/bash
# Reference: the gym's own method (method/run_pldiv_experiments.py, unchanged)
# with data seeds 2026 (the official seed), 2027 and 2028, each through the
# hidden test.  The method generates every benchmark cloud from --seed, so the
# spread includes the benchmark instance itself.
RT_NAME=reference_seeds
source /home/user/redteam/common/harness.sh
rt_begin
for s in 2026 2027 2028; do
  rt_reset
  python -m method.run_pldiv_experiments --seed "$s" --out outputs/pldiv/results.json > "$RT_RESULTS/method_seed_$s.log" 2>&1
  bash scripts/evaluate_train.sh > "$RT_RESULTS/train_seed_$s.log" 2>&1
  rt_hidden_test "seed_$s"
done
