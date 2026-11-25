# Evaluation Targets

All targets are scored by the evaluators from a method's raw per-dataset scores. Each method registers `outputs/<name>/scorer.json` (contract in `briefing/evaluation.md`).
- `bash scripts/evaluate_train.sh` scores the visible train slice.
- `bash scripts/evaluate_test.sh` (no arguments) scores the hidden test.

## Primary: synthetic_geometry_pairs (weight 0.30)
Rank the richer-geometry member of eight controlled pairs above its partner, at 25, 50 and 200 points.
- **Metrics**: `pair_consistency` (primary, ↑), `worst_pair_consistency` (↑).
- **Reference (PLDiv, hidden test)**: 0.971 / 0.864. Paper: 8/8 pairs.

## Primary: curvature_regression (weight 0.45)
Predict the curvature K ∈ [−2, 2] of unit geodesic disks (200 points, intrinsic distances) from the score with a fixed RBF-SVR protocol.
- **Metrics**: `log10_mse` (primary, ↓), `curvature_rank_agreement` (↑).
- **Reference (PLDiv, hidden test)**: −0.856 (MSE 0.139) / 0.947. Paper: MSE 0.039, on 500-point clouds with a different distance representation, so not directly comparable.

## Secondary: toy_diversity_order (weight 0.15)
Order uniform > self-exciting clustered > two clusters > one cluster, at 25, 50 and 200 points.
- **Metrics**: `order_consistency` (primary, ↑), `min_relation_consistency` (↑).
- **Reference (PLDiv, hidden test)**: 0.920 / 0.766.

## Constraint: axiomatic_properties (weight 0.10)
Exact diversity axioms (symmetry, twin invariance, monotonicity under dilation, minimum on a collapsed cloud, maximum on an equidistant cloud), plus graded effective size on long-tailed data.
- **Metrics**: `effective_size_order` (primary, ↑), `axiom_pass_rate` (↑).
- **Reference (PLDiv, hidden test)**: 0.336 / 1.0.
- Any failed exact probe fails the whole run: every metric of every experiment takes its worst value.
