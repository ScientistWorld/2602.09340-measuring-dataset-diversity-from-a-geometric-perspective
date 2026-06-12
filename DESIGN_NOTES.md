# Design Notes

## Checked

- Read `eval/train/evaluate.py`, `eval/test/evaluate.py`, `scripts/evaluate_train.sh`, `scripts/evaluate_test.sh`, and `scoring/reference.json`.
- Confirmed the train and test scripts call their own slice modules and write `scoring/scores_train.json` and `scoring/scores_test.json`.
- Confirmed the evaluators enumerate method artifacts from `outputs/*/results.json` instead of using a hardcoded method name.
- Confirmed the eval slices read method artifacts rather than regenerating the method inline.
- Grepped for train/test cross-imports and forbidden paper-agreement metric names; none were found. The test evaluator only reads `scoring/scores_train.json` to filter to the same method entries.
- Confirmed `scoring/scores_train.json` and `scoring/scores_test.json` are absent.
- Ran `bash -n` on both train/test entry scripts.

## Changed

- Added `mean_relative_margin` to both geometry-pair slices. This bounded normalized gap makes it harder to game the score by multiplying all diversity values by a large constant.
- Added `mean_relative_order_gap` to both toy-order slices for the same anti-scale-gaming reason.
- Added `spearman` to curvature regression so the scorer checks rank-level geometry sensitivity as well as MSE, R2, and Pearson correlation.
- Downweighted raw scale-sensitive rewards in `scoring/reference.json`: `mean_directional_margin` and `d1_d4_gap` now have smaller coefficients, while the normalized relative-gap metrics carry more of the separation reward.
- Added the required `description` field to every metric in `scoring/reference.json`.

## Runtime Concerns For Next Iteration

- I did not run the evaluators or generate scores, per this iteration's file-edit-only constraint. The next runner should verify that `scipy.stats.spearmanr` is available in the captured environment and that the new metric keys appear in both train and test score files.
- The axiomatic-properties experiment still uses the same artifact fields in train and test. It remains a useful constraint metric, but it is not a strong held-out shortcut detector unless future method artifacts include additional hidden axiom variants that the test slice can score.
- Existing reference `results` entries were intentionally left unchanged because they are paper/baseline context. They do not include the newly added train/test-only metric keys; the runner should check whether downstream score aggregation expects reference result rows to contain every metric key.
