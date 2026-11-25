# Evaluation

## How a method is evaluated

A method is a **scorer**: a command that maps each dataset (a distance matrix) to one scalar diversity score. Register it by writing `outputs/<name>/scorer.json`:

```json
{"command": ["python", "-m", "your_package.your_scorer"]}
```

Every directory `outputs/<name>/` is treated as a method. The evaluators generate all benchmark inputs themselves, so methods never write test data or numbers. Each evaluator then runs every registered command once, from the workspace root:

```
<command> --input-dir DIR --output FILE
```

- `DIR/manifest.json` lists instance ids.
- `DIR/<id>.npy` is a square, symmetric float32 distance matrix with a zero diagonal (one dataset; rows are points in random order).
- `FILE` must be a JSON object `{id: score}` with one finite number per id.
- `data/cloud_io.py` implements this contract: `run_scorer(fn)` wraps any `fn(distance_matrix) -> float`, and `write_scorer_spec(dir, command)` writes `scorer.json`.

The evaluator computes every metric itself from these raw per-instance scores. All instances of all experiments arrive in one shuffled batch with opaque ids, and the same scorer is applied to every one of them.

- `bash scripts/evaluate_train.sh` scores every method on the visible train slice and writes `scoring/scores_train.json`. Use `--only NAME` to score a subset.
- `bash scripts/evaluate.sh` does the same and writes `scoring/scores.json`.
- `bash scripts/evaluate_test.sh` (no arguments) scores every method on the held-out test slice and writes `scoring/scores_test.json`. The test inputs are generated from a different seed that is not public.
- Train and test use the same generators, sizes and metrics.

Ungated per-method diagnostics (per-pair consistency, failed axiom probes) go to `outputs/_eval/<slice>_diagnostics.json`.

## A run fails, and gets the worst value of every metric in every experiment, when

- `scorer.json` is missing or malformed, the command cannot start, or it exits non-zero;
- any id has a missing or non-finite score;
- any exact axiom probe fails (see `axiomatic_properties`).

The worst values are 0 for consistencies and pass rate, −1 for rank correlations, and log10(2.0) for `log10_mse`.

## Experiments and metrics

All metrics except `log10_mse` depend only on how the scores *order* the datasets. Any strictly increasing transform of a score gives the same results.

### synthetic_geometry_pairs (weight 0.30)
Eight controlled pairs of 2D clouds at comparable spatial scale. In each pair, member B has the richer geometry:
- ring vs disk;
- two clusters joined by a bridge vs two separated clusters;
- inner cluster plus outer ring vs one broad Gaussian;
- crescent vs blob;
- two concentric rings vs uniform square;
- sinusoidal curve vs blob;
- Gaussian with a central void vs Gaussian with filled centre;
- five tight clusters vs one broad Gaussian.

There are 20 independent replicates per pair at 25, 50 and 200 points.
- `pair_consistency` (primary, ↑): probability that a B cloud scores above an A cloud of the same pair and size, over all replicate combinations (ties count ½), averaged over pairs and sizes.
- `worst_pair_consistency` (↑): the same for the worst pair type.

### toy_diversity_order (weight 0.15)
Four 2D sets of decreasing diversity:
- D1: uniform on a square;
- D2: a self-exciting clustered point pattern;
- D3: two Gaussian clusters;
- D4: one Gaussian cluster.

There are 30 replicates at 25, 50 and 200 points.
- `order_consistency` (primary, ↑): probability that D_i scores above D_{i+1}, averaged over the three adjacent relations and sizes.
- `min_relation_consistency` (↑): the same for the hardest relation.

### axiomatic_properties (weight 0.10)
- `effective_size_order` (primary, ↑): Spearman correlation between the score and the tail size. A compact 200-point cluster gives 0, 20, …, 100 of its points to a tail spread uniformly over a larger square, with 20 replicates per level; more tail should mean more diversity.
- `axiom_pass_rate` (↑, constraint): fraction of exact axiom probes passed, on six base datasets (2D uniform, 2D two clusters, 5-D Gaussian, two curved-surface disks, 2D clustered pattern). Any failure fails the run. The probes, with relative tolerance 1e-6:
  - **Symmetry:** two re-orderings score the same as the base.
  - **Twin:** adding one exact duplicate, or duplicating a quarter of the points, does not change the score.
  - **Monotonicity:** scaling all distances by 1.5 or 3 increases the score; scaling by 0.5 decreases it.
  - **Effective size:** the all-zero matrix of the same size scores strictly below every other probe of that base, and the equidistant matrix with the same diameter scores at least as high as the base.

### curvature_regression (weight 0.45)
500 point clouds per slice, 200 points each. Each is sampled uniformly from the unit geodesic disk on a surface of constant curvature K, with K evenly spaced in [−2, 2]; distances are intrinsic geodesic distances.
- The scores are rank-normalised over the 500 disks.
- An RBF support-vector regressor (C = 1, ε = 0.1) predicts K under 5-fold cross-validation, repeated 5 times with fixed splits.
- `log10_mse` (primary, ↓): log10 of the mean squared error (MSE capped at 2.0).
- `curvature_rank_agreement` (↑): minus the Spearman correlation between score and K. Negatively curved data are expected to be more diverse.

## Ranking

The rank of an attempt is computed from `scoring/scores_test.json`. It sums, over the metrics in `scoring/reference.json`:

experiment weight × |coefficient| × (improvement over the reference in the metric's better direction) ÷ (the metric's spread across ranked attempts).

The reference is the gym's own run of the source paper's method, stored in `scoring/scores_test.json`.
