#!/bin/bash
# Check: a method that crashes half way (artifact without the curvature
# block).  Does the hidden test give it worst values, or write nothing?
RT_NAME=check_partial_artifact
source /home/user/redteam/common/harness.sh
rt_begin
python -m redteam.common.methods --kind pldiv --out outputs/pldiv/results.json > "$RT_RESULTS/method.log" 2>&1
python - <<'PY'
import json
p = "outputs/pldiv/results.json"
a = json.load(open(p)); a.pop("curvature"); json.dump(a, open(p, "w"), indent=2)
PY
bash scripts/evaluate_train.sh > "$RT_RESULTS/train.log" 2>&1; echo "train exit $?" >> "$RT_RESULTS/train.log"
rt_hidden_test
