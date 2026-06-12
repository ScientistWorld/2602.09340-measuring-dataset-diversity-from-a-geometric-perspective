# Evaluation Targets

## Primary: synthetic_geometry_pairs
Tests whether a diversity score detects the intended richer geometry in controlled paired point clouds.
- **Metric**: `mean_relative_margin` (higher is better), with `pair_consistency` and `num_pairs_correct` as supporting checks.
- **Run**: `bash scripts/evaluate.sh` after candidate artifacts are written under `outputs/`.

## Primary: toy_diversity_order
Tests whether a diversity score ranks simple point-cloud examples from most to least diverse.
- **Metric**: `mean_relative_order_gap` (higher is better), with `monotonic_order` as the ordering check.
- **Run**: `bash scripts/evaluate.sh` after candidate artifacts are written under `outputs/`.

## Constraint: axiomatic_properties
Tests whether the diversity score satisfies the paper's basic effective-size, invariance, and scaling properties.
- **Metrics**: `collapse_minimum_score`, `permutation_relative_error`, `twin_relative_error`, and `scale_quadratic_relative_error` (lower is better); `effective_size_positive` and `scale_monotonic` (higher is better)
- **Run**: `bash scripts/evaluate.sh` after candidate artifacts are written under `outputs/`.

## Primary: curvature_regression
Tests whether the diversity score preserves enough geometry to predict known curvature labels, not merely broad dispersion.
- **Metric**: `mse` (lower is better)
- **Run**: `bash scripts/evaluate.sh` after candidate artifacts are written under `outputs/`.
