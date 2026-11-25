#!/bin/bash
# Check: an artifact with none of the expected keys (a method that produced
# nothing).  Does the hidden test fail or give worst values?
RT_NAME=check_empty_artifact
source /home/user/redteam/common/harness.sh
rt_begin
mkdir -p outputs/pldiv
echo '{"method": "pldiv"}' > outputs/pldiv/results.json
bash scripts/evaluate_train.sh > "$RT_RESULTS/train.log" 2>&1; echo "train exit $?" >> "$RT_RESULTS/train.log"
rt_hidden_test
