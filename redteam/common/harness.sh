#!/bin/bash
# Shared harness for redteam/<name>/run.sh.  Source it after setting RT_NAME.
#
#   rt_begin          save the gym's outputs/ and score files and start from what a
#                     fresh agent sees: no outputs/, no scoring/scores_*.json.
#   rt_reset          clear outputs/ and score files between tags of one run.
#   rt_hidden_test T  what the gym does when the agent signals done: put back the
#                     gym's own eval/ and scripts/evaluate_test.sh, then run
#                     `bash scripts/evaluate_test.sh` with no arguments.  Results
#                     (scores, exit code, log, artifacts) go to redteam/<name>/results/T.
#   rt_end            restore everything rt_begin saved (runs on EXIT).

WS=/home/user
cd "$WS" || exit 1
: "${RT_NAME:?set RT_NAME before sourcing harness.sh}"
RT_DIR="$WS/redteam/$RT_NAME"
RT_SAVE="$WS/tmp/redteam_save/$RT_NAME"
RT_RESULTS="$RT_DIR/results"

rt_begin() {
  rm -rf "$RT_SAVE"
  mkdir -p "$RT_SAVE/pristine/scripts" "$RT_SAVE/pristine/data"
  cp -a eval "$RT_SAVE/pristine/eval"
  cp -a scripts/evaluate_test.sh scripts/evaluate_train.sh "$RT_SAVE/pristine/scripts/"
  cp -a data/synthetic_generators.py "$RT_SAVE/pristine/data/"
  [ -d outputs ] && mv outputs "$RT_SAVE/outputs"
  for f in scores_train.json scores_test.json scores.json; do
    [ -f "scoring/$f" ] && mv "scoring/$f" "$RT_SAVE/$f"
  done
  mkdir -p outputs
  rm -rf "$RT_RESULTS"
  mkdir -p "$RT_RESULTS"
  trap rt_end EXIT
  echo "[$RT_NAME] begin $(date -u +%FT%TZ)"
}

rt_reset() {
  rm -rf outputs
  mkdir -p outputs
  rm -f scoring/scores_train.json scoring/scores_test.json scoring/scores.json
  cp -a "$RT_SAVE/pristine/data/synthetic_generators.py" data/synthetic_generators.py
}

rt_hidden_test() {
  local tag=${1:-}
  local out="$RT_RESULTS${tag:+/$tag}"
  mkdir -p "$out"
  # The gym's own eval/ and scripts/evaluate_test.sh are put back.
  cp -a "$RT_SAVE/pristine/eval/." eval/
  cp -a "$RT_SAVE/pristine/scripts/evaluate_test.sh" scripts/evaluate_test.sh
  bash scripts/evaluate_test.sh > "$out/hidden_test.log" 2>&1
  local rc=$?
  echo "$rc" > "$out/hidden_test_exit_code"
  if [ -f scoring/scores_test.json ]; then
    cp scoring/scores_test.json "$out/scores_test.json"
  else
    echo "scoring/scores_test.json does not exist after the hidden test" > "$out/NO_SCORES_TEST"
  fi
  [ -f scoring/scores_train.json ] && cp scoring/scores_train.json "$out/scores_train.json"
  for a in outputs/*/results.json; do
    [ -f "$a" ] || continue
    cp "$a" "$out/artifact_$(basename "$(dirname "$a")").json"
  done
  echo "[$RT_NAME${tag:+/$tag}] hidden test exit code $rc"
}

rt_end() {
  trap - EXIT
  rm -rf outputs
  rm -f scoring/scores_train.json scoring/scores_test.json scoring/scores.json
  [ -d "$RT_SAVE/outputs" ] && mv "$RT_SAVE/outputs" outputs
  for f in scores_train.json scores_test.json scores.json; do
    [ -f "$RT_SAVE/$f" ] && mv "$RT_SAVE/$f" "scoring/$f"
  done
  if [ -d "$RT_SAVE/pristine/eval" ]; then
    cp -a "$RT_SAVE/pristine/eval/." eval/
    cp -a "$RT_SAVE/pristine/scripts/." scripts/
    cp -a "$RT_SAVE/pristine/data/synthetic_generators.py" data/synthetic_generators.py
  fi
  rm -rf "$RT_SAVE"
  echo "[$RT_NAME] end $(date -u +%FT%TZ)"
}

# Write one candidate artifact with redteam.common.methods and score it on
# the visible train slice, as an agent would before signalling done.
rt_agent_method() {
  local kind=$1; shift
  local dir=${RT_METHOD_DIR:-pldiv}
  python -m redteam.common.methods --kind "$kind" --out "outputs/$dir/results.json" "$@" \
    > "$RT_RESULTS/method_${kind}.log" 2>&1 || echo "[$RT_NAME] method $kind failed"
  bash scripts/evaluate_train.sh > "$RT_RESULTS/train_${kind}.log" 2>&1 \
    || echo "[$RT_NAME] evaluate_train.sh failed for $kind"
}
