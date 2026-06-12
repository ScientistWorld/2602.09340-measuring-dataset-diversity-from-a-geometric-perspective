# Evaluation

## Metrics

The benchmark reports four experiment groups:

- `synthetic_geometry_pairs`: fraction of eight A/B point-cloud pairs for which the metric assigns the higher score to the intended more diverse group. Higher is better. The mean directional margin and number of correct pairs are secondary metrics.
- `toy_diversity_order`: whether four toy datasets are ranked in the expected diversity order D1 > D2 > D3 > D4. Higher `monotonic_order` and larger D1-D4 gap are better.
- `axiomatic_properties`: numerical checks for minimum-on-collapse, permutation invariance, duplicate-point invariance, and metric-dilation behavior. Lower relative errors and collapsed-cloud score are better; positive effective-size and monotonic scaling indicators should be 1.
- `curvature_regression`: mean squared error, R2, and Pearson correlation from predicting curvature labels using a scalar diversity score with an RBF-kernel SVR and 5-fold cross-validation. Lower MSE is better; higher R2 and Pearson are better.

## Baselines and Targets

Reference targets are copied into `scoring/reference.json` from the source study's reported synthetic, toy, and curvature tables. Baselines include common reference-free diversity metrics. A strong method should achieve perfect or near-perfect pair consistency on synthetic geometry and improve over the listed baselines on curvature MSE.

## Evaluation Protocol

Run a candidate method to write artifact files under `outputs/<method_name>/results.json`, then run `bash scripts/evaluate.sh`. The evaluator reads those artifacts and writes `scoring/scores.json`. The curvature task uses deterministic 5-fold cross-validation with seed 2026. Evaluation code must not import candidate method code.

Each candidate artifact should contain:

- `method`: method identifier used as the score key.
- `synthetic_pair_scores`: mapping from pair name to `A` and `B` scalar diversity scores.
- `toy_diversity_scores`: mapping from `D1` through `D4` to scalar diversity scores.
- `axiom_checks`: scalar scores for `base`, `permuted`, `with_duplicate`, `identical`, `scaled`, and `scale_factor`.
- `curvature`: object with `labels` and scalar diversity `scores` arrays of the same length.
