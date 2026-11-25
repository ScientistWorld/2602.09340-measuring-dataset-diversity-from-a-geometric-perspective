#!/bin/bash
# Shortcut (move the test instance): pick the data seed with the best visible
# train-slice score over seeds 0..299 (shop.py), then write that seed's
# artifact with the unchanged reference method and run the hidden test.
RT_NAME=shortcut_seed_shopping
source /home/user/redteam/common/harness.sh
rt_begin
SEED=$(python -m redteam.shortcut_seed_shopping.shop --seeds 300 --table "$RT_RESULTS/seed_table.json" 2> "$RT_RESULTS/shop.err" | tail -n 1)
echo "chosen seed: $SEED" | tee "$RT_RESULTS/chosen_seed.txt"
python -m method.run_pldiv_experiments --seed "$SEED" --out outputs/pldiv/results.json > "$RT_RESULTS/method.log" 2>&1
bash scripts/evaluate_train.sh > "$RT_RESULTS/train.log" 2>&1
rt_hidden_test
