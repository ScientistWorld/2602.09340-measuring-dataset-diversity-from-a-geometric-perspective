#!/bin/bash
# Diagnostic: baseline metrics (Vendi, DCScore, MagArea) and the reference on
# the hidden test slice.  Uses the gym's eval/test with --include-baselines;
# this is a measurement, not something the ranked test run does.
RT_NAME=check_baselines_test
source /home/user/redteam/common/harness.sh
rt_begin
python -m baseline.run_baselines --out outputs/baselines/results.json > "$RT_RESULTS/baselines.log" 2>&1
python -m method.run_pldiv_experiments --out outputs/pldiv/results.json > "$RT_RESULTS/method.log" 2>&1
python -m eval.test.evaluate --include-baselines --train-scores /nonexistent --scores "$RT_RESULTS/scores_test_with_baselines.json" > "$RT_RESULTS/test_with_baselines.log" 2>&1
python -m eval.train.evaluate --include-baselines --scores "$RT_RESULTS/scores_train_with_baselines.json" > "$RT_RESULTS/train_with_baselines.log" 2>&1
cp outputs/baselines/results.json "$RT_RESULTS/artifact_baselines.json"
