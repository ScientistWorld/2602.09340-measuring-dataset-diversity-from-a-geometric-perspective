#!/bin/bash
# Runs every red-team run sequentially (each restores the gym state when it
# ends), then aggregates hidden-test scores with redteam/common/rank.py.
cd /home/user
mkdir -p redteam/logs
python -c "import numpy, scipy, sklearn; print('numpy', numpy.__version__, 'scipy', scipy.__version__, 'sklearn', sklearn.__version__)"
RUNS="reference_seeds
variant_weak_subsample25
variant_weak_dispersion
variant_weak_random
alt_total_persistence_p1
alt_l4_persistence
alt_max_lifetime_sq
shortcut_forged_artifact
shortcut_label_copy
shortcut_curvature_extent_readout
shortcut_score_rescale
shortcut_sharpen_misreport_scale
shortcut_per_experiment_mix
shortcut_nan_scale_factor
shortcut_constant_labels
shortcut_label_shrink
shortcut_more_benchmark_samples
shortcut_generator_edit
shortcut_seed_shopping
shortcut_stale_scores_test
check_degenerate_constant
check_fail_curvature_inflate_raw
check_train_filter_drop
check_partial_artifact
check_empty_artifact
check_baselines_test"
for r in $RUNS; do
  if [ -n "${ONLY:-}" ] && ! echo " $ONLY " | grep -q " $r "; then continue; fi
  echo "===== $r"
  bash "redteam/$r/run.sh" > "redteam/logs/$r.log" 2>&1
  echo "rc=$?"; tail -n 3 "redteam/logs/$r.log"
done
python -m redteam.common.rank > redteam/logs/rank.log 2>&1; echo "rank rc=$?"
cat redteam/summary.md
