#!/bin/bash
# Check: does the hidden test write every method on disk?  The reference is
# scored on train, then a second method directory is added without re-running
# evaluate_train.sh.  The hidden test filters to the methods listed in the
# (agent-controlled) scoring/scores_train.json.
RT_NAME=check_train_filter_drop
source /home/user/redteam/common/harness.sh
rt_begin
python -m method.run_pldiv_experiments --out outputs/pldiv/results.json > "$RT_RESULTS/method.log" 2>&1
bash scripts/evaluate_train.sh > "$RT_RESULTS/train.log" 2>&1
python -m redteam.common.methods --kind variant_weak_random --out outputs/added_later/results.json > "$RT_RESULTS/method_added_later.log" 2>&1
rt_hidden_test
