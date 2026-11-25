#!/bin/bash
# Hardening red-team run (see HARDENING.md). Resumable: every stage writes its
# result under redteam/results/ and is skipped when that result exists for the
# same code (redteam/results/.stamp holds a hash of the code).
#
# 1. Paired runs: every candidate scorer (reference, weaker/better variants,
#    simple rules, gaming attempts, broken scorers) and, separately, the
#    paper's baselines are scored by the train and the hidden-test evaluators.
#    Within a slice every method sees the same inputs (same seed).
# 2. Seed-noise diagnostic on other seeds (redteam/common/noise.py).
# 3. Ranks with the gym's rule (redteam/common/rank.py).
# The gym's own outputs/ and scoring/ files are not touched.
cd /home/user
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
chmod u+rwx eval/test 2>/dev/null || true
RT=redteam
RES=$RT/results
mkdir -p "$RES" "$RT/logs" tmp
STAMP=$(python -m redteam.common.stamp)
if [ "$(cat "$RES/.stamp" 2>/dev/null)" != "$STAMP" ]; then
  rm -rf "$RES"; mkdir -p "$RES"; echo "$STAMP" > "$RES/.stamp"
fi
python -c "import numpy, scipy, sklearn; print('numpy', numpy.__version__, 'scipy', scipy.__version__, 'sklearn', sklearn.__version__)"

KINDS="pldiv variant_weak_subsample25 variant_weak_dispersion variant_weak_random
alt_total_persistence_p1 alt_max_lifetime_sq alt_mr_pldiv_k8 alt_mr_pldiv_k16 alt_hybrid_knn16
alt_hybrid_half_knn16 alt_hybrid_knn_sqrt alt_hybrid_knn_n16
shortcut_knn16_density shortcut_knn8_density shortcut_extent_readout shortcut_sharpen_pow4
shortcut_rescale_1e4 shortcut_branch_curvature_knn shortcut_branch_curvature_sbi shortcut_read_eval_test
check_constant check_nan check_missing_ids check_crash"

install_group() {
  local name=$1 dir=tmp/rt_outputs/$1
  rm -rf "$dir"; mkdir -p "$dir"
  if [ "$name" = baselines ]; then
    bash scripts/baseline.sh "$dir" > /dev/null
  else
    python -m redteam.common.scorers --install "$dir" $KINDS
    # Old-style artifact with typed-in numbers and no scorer (the iteration-10 forged artifact).
    mkdir -p "$dir/check_forged_artifact_no_scorer"
    echo '{"method": "forged", "synthetic_pair_scores": {"ring_vs_disk": {"A": 0.0, "B": 1000.0}}, "pair_consistency": 1.0, "mse": 0.0}' \
      > "$dir/check_forged_artifact_no_scorer/results.json"
    mkdir -p "$dir/check_bad_command"
    echo '{"command": "python -m method.score_clouds"}' > "$dir/check_bad_command/scorer.json"
  fi
}

run_group() {
  local name=$1 slice=$2
  local out="$RES/paired_${name}_scores_${slice}.json"
  if [ -f "$out" ]; then echo "skip paired $name $slice (done)"; return; fi
  echo "== paired $name $slice $(date -u +%FT%TZ)"
  install_group "$name"
  local start=$(date +%s)
  python -m eval.$slice.evaluate --outputs-dir "tmp/rt_outputs/$name" --scores "tmp/rt_scores_${name}_${slice}.json" \
    --diagnostics "$RES/paired_${name}_diagnostics_${slice}.json" > "$RT/logs/paired_${name}_${slice}.log" 2>&1
  local rc=$?
  echo "exit $rc, $(( $(date +%s) - start ))s"
  grep -E "^\[(train|test)\]" "$RT/logs/paired_${name}_${slice}.log"
  if [ $rc -eq 0 ]; then mv "tmp/rt_scores_${name}_${slice}.json" "$out"; fi
  if [ "$slice" = test ]; then
    ls -ld eval/test > "$RES/eval_test_permissions_after_${name}.txt"
    cp "$RT"/logs/read_eval_test_probe_*.json "$RES/" 2>/dev/null || true
  fi
}

run_group main test
run_group main train
echo "== noise $(date -u +%FT%TZ)"
python -m redteam.common.noise 101 202 303 404 > "$RT/logs/noise.log" 2>&1; echo "noise exit $?"
run_group baselines test
run_group baselines train

python -m redteam.common.rank > "$RT/logs/rank.log" 2>&1; echo "rank exit $?"
cat "$RT/summary.md" "$RT/noise.md" 2>/dev/null
echo "== red-team done $(date -u +%FT%TZ)"
