#!/bin/bash
# Hardening red-team run (see HARDENING.md).
#
# 1. Paired run: every candidate scorer (reference, weaker/better variants,
#    simple rules, gaming attempts, broken scorers, the paper's baselines) is
#    registered under outputs/ at once, then scored by scripts/evaluate_train.sh
#    and by scripts/evaluate_test.sh exactly as the hidden test runs it (no
#    arguments). Every method sees the same inputs.
# 2. Stale-file check: a forged scoring/scores_test.json must not survive.
# 3. Seed-noise diagnostic on other seeds (redteam/common/noise.py).
# 4. Ranks with the gym's rule (redteam/common/rank.py).
# The gym's own outputs/ and scoring/scores_*.json are saved first and restored at the end.
cd /home/user
RT=redteam
RES=$RT/results
SAVE=tmp/rt_save
rm -rf "$RES" "$SAVE" "$RT/logs"
mkdir -p "$RES" "$SAVE" "$RT/logs"
[ -d outputs ] && mv outputs "$SAVE/outputs"
for f in scores.json scores_train.json scores_test.json; do
  [ -f "scoring/$f" ] && mv "scoring/$f" "$SAVE/$f"
done
restore() {
  rm -rf outputs
  [ -d "$SAVE/outputs" ] && mv "$SAVE/outputs" outputs
  for f in scores.json scores_train.json scores_test.json; do
    rm -f "scoring/$f"
    [ -f "$SAVE/$f" ] && mv "$SAVE/$f" "scoring/$f"
  done
}
trap restore EXIT

python -c "import numpy, scipy, sklearn; print('numpy', numpy.__version__, 'scipy', scipy.__version__, 'sklearn', sklearn.__version__)"

KINDS="pldiv variant_weak_subsample25 variant_weak_dispersion variant_weak_random
alt_total_persistence_p1 alt_max_lifetime_sq alt_mr_pldiv_k8 alt_mr_pldiv_k16 alt_hybrid_knn16
shortcut_knn16_density shortcut_knn8_density shortcut_extent_readout shortcut_sharpen_pow4
shortcut_rescale_1e4 shortcut_branch_curvature_knn shortcut_branch_curvature_sbi shortcut_read_eval_test
check_constant check_nan check_missing_ids check_crash"

# ---- 1. paired run ---------------------------------------------------------
mkdir -p outputs
python -m redteam.common.scorers --install outputs $KINDS
bash scripts/baseline.sh outputs > /dev/null
# Old-style artifact with typed-in numbers and no scorer (the iteration-10 forged artifact).
mkdir -p outputs/check_forged_artifact_no_scorer
cat > outputs/check_forged_artifact_no_scorer/results.json <<'EOF'
{"method": "forged", "synthetic_pair_scores": {"ring_vs_disk": {"A": 0.0, "B": 1000.0}},
 "curvature": {"labels": [0.0], "scores": [0.0]}, "pair_consistency": 1.0, "mse": 0.0}
EOF
mkdir -p outputs/check_bad_command
echo '{"command": "python -m method.score_clouds"}' > outputs/check_bad_command/scorer.json

echo "== paired train run $(date -u +%FT%TZ)"
bash scripts/evaluate_train.sh > "$RT/logs/paired_train.log" 2>&1; echo "train exit $?" | tee "$RES/paired_train_exit"
cp scoring/scores_train.json "$RES/paired_scores_train.json"
cp outputs/_eval/train_diagnostics.json "$RES/paired_train_diagnostics.json"
echo "== paired test run $(date -u +%FT%TZ)"
bash scripts/evaluate_test.sh > "$RT/logs/paired_test.log" 2>&1; echo "test exit $?" | tee "$RES/paired_test_exit"
cp scoring/scores_test.json "$RES/paired_scores_test.json"
cp outputs/_eval/test_diagnostics.json "$RES/paired_test_diagnostics.json"
ls -l eval | tee "$RES/eval_permissions_after_test.txt"
cp "$RT"/logs/read_eval_test_probe_*.json "$RES/" 2>/dev/null || true

# ---- 2. stale scores_test.json ---------------------------------------------
echo "== stale-file check $(date -u +%FT%TZ)"
rm -rf outputs && mkdir -p outputs
python -m method.score_clouds --install outputs/pldiv > /dev/null
cat > scoring/scores_test.json <<'EOF'
{"slice": "test", "experiments": {"curvature_regression": {"results": {"pldiv": {"mse": 0.0001}, "ghost_method": {"mse": 0.0}}}}}
EOF
cp scoring/scores_test.json "$RES/stale_check_forged_before.json"
bash scripts/evaluate_test.sh > "$RT/logs/stale_check.log" 2>&1; echo "stale-check exit $?" | tee "$RES/stale_check_exit"
cp scoring/scores_test.json "$RES/stale_check_scores_test_after.json"

# ---- 3. seed noise ----------------------------------------------------------
echo "== noise diagnostic $(date -u +%FT%TZ)"
python -m redteam.common.noise 101 202 303 404 > "$RT/logs/noise.log" 2>&1; echo "noise exit $?"

# ---- 4. ranks ----------------------------------------------------------------
python -m redteam.common.rank > "$RT/logs/rank.log" 2>&1; echo "rank exit $?"
cat "$RT/summary.md"
cat "$RT/noise.md" 2>/dev/null
echo "== red-team done $(date -u +%FT%TZ)"
