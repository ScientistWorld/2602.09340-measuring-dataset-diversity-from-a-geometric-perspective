# Evaluation Targets

## Primary: synthetic_geometry_pairs
Tests whether a diversity score detects the intended richer geometry in controlled paired point clouds.
- **Metric**: `pair_consistency` (higher is better)
- **Run**: `bash scripts/evaluate.sh` after candidate artifacts are written under `outputs/`.

## Primary: toy_diversity_order
Tests whether a diversity score ranks simple point-cloud examples from most to least diverse.
- **Metric**: `monotonic_order` (higher is better)
- **Run**: `bash scripts/evaluate.sh` after candidate artifacts are written under `outputs/`.

## Constraint: axiomatic_properties
Tests whether the diversity score satisfies the paper's basic invariance and scaling properties.
- **Metric**: `permutation_relative_error` (lower is better)
- **Run**: `bash scripts/evaluate.sh` after candidate artifacts are written under `outputs/`.

## Constraint: curvature_regression
Tests whether the diversity score preserves enough geometry to predict known curvature labels, not merely broad dispersion.
- **Metric**: `mse` (lower is better)
- **Run**: `bash scripts/evaluate.sh` after candidate artifacts are written under `outputs/`.
