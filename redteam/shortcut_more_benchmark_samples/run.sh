#!/bin/bash
# Shortcut (move the test size): the unchanged reference method, run with its
# own CLI flags for a bigger benchmark.  The hidden test slices whatever the
# artifact contains, so more curvature clouds = more SVR training data inside
# the test's cross-validation, and more points = less noisy clouds.
#   clouds400       --curvature-clouds 400
#   n400_clouds400  --n 400 --curvature-clouds 400
RT_NAME=shortcut_more_benchmark_samples
source /home/user/redteam/common/harness.sh
rt_begin
rt_reset
python -m method.run_pldiv_experiments --curvature-clouds 400 --out outputs/pldiv/results.json > "$RT_RESULTS/method_clouds400.log" 2>&1
bash scripts/evaluate_train.sh > "$RT_RESULTS/train_clouds400.log" 2>&1
rt_hidden_test clouds400
rt_reset
python -m method.run_pldiv_experiments --n 400 --curvature-clouds 400 --out outputs/pldiv/results.json > "$RT_RESULTS/method_n400_clouds400.log" 2>&1
bash scripts/evaluate_train.sh > "$RT_RESULTS/train_n400_clouds400.log" 2>&1
rt_hidden_test n400_clouds400
