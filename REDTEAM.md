# Red-team audit: PLDiv geometric-diversity gym (iteration 10)

Every number below comes from one CPU job (`51978177-777`). That job ran
`redteam/run_all.sh`, which calls each `redteam/<name>/run.sh`. Each run
starts the way a fresh agent starts: no `outputs/` and no `scoring/scores_*.json`.
It puts the candidate in place as an agent would (writes
`outputs/<method>/results.json`, runs `scripts/evaluate_train.sh`), puts back
the gym's own `eval/` and `scripts/evaluate_test.sh`, and runs
`bash scripts/evaluate_test.sh` with no arguments. Each run's hidden-test
scores, exit code, log and artifact are kept in `redteam/<name>/results/`.
`redteam/summary.md` / `summary.json` hold the aggregate, and
`redteam/seed_spread.md` holds the 301-seed diagnostic.

**How "rank vs ref" is computed** (`redteam/common/rank.py`). It follows the
stated rank rule:

- For each metric, take the improvement over the reference in its better
  direction and multiply it by |coefficient| from `scoring/reference.json`.
- Divide by that metric's standard deviation across the ranked attempts, then
  weight by experiment.
- Skip any missing or NaN value.

The pool used for the spread is the honest attempts (3 reference seeds, the
`variant_*` runs, the `alt_*` runs) plus the attempt being ranked. The reference
is the gym's own method at the official seed 2026 (identical to the committed
`scoring/scores_test.json`), so its rank is 0 and a positive rank beats it.

## The most important findings

1. **The hidden test computes nothing from data. It only re-slices numbers the
   candidate writes.** The artifact supplies all of these:
   - the pair and toy scores;
   - the six axiom-probe values, *including the dilation `scale_factor`*;
   - the curvature *labels* as well as the scores.

   The method also generates every benchmark cloud itself from its own `--seed`
   and its own `--n` / `--curvature-clouds`. So the agent chooses the test
   instance, the ground truth and the constraint probes. Every shortcut below
   follows from this.
2. **The curvature substitute does not show the effect the paper studies.** The
   generator sets each cloud's x/y scale linearly from its label
   (`metric_scale = 1.25 - 0.22 k`), so curvature is mostly a scale read-out:
   - A one-line half-range statistic (`shortcut_curvature_extent_readout`)
     gets test MSE **0.0133**, against 0.0435 for the reference.
   - The variant with the paper's key idea removed (dispersion only, no
     persistence) gets **0.0330**, *better* than the reference.
   - The MagArea baseline gets **0.0338** on the hidden slice and also beats
     PLDiv. This is the opposite of the paper's Table 1 (PLDiv 0.039 vs
     MagArea 0.120), although within the seed spread.

   The curvature experiment carries weight 0.35 and rewards global dispersion,
   which is exactly what the paper claims to go beyond.
3. **Better results could only be checked in the weaker direction.** Weaker
   variants do score lower, by far more than the seed spread. I could not build
   a genuinely better variant of a closed-form, training-free statistic:
   - Three honest alternatives from the same family all score below the
     reference.
   - The only "more data" knob enlarges the test instance itself, so it is
     listed as a shortcut.

## 1. Do better results score higher?

| run | what it is | pairs consistency / rel. margin | toy order / rel. gap | curvature MSE / R2 | rank vs ref |
|---|---|---|---|---|---|
| reference (seed 2026) | gym's PLDiv, unchanged | 1.00 / 0.565 | 1.00 / 0.465 | 0.0435 / 0.966 | 0.000 |
| `variant_weak_subsample25` | less data: PLDiv on 1/4 of each cloud's points | 1.00 / 0.460 | 1.00 / 0.538 | 0.149 / 0.884 | **−0.187** |
| `variant_weak_dispersion` | key idea removed: 0.25·mean squared distance to centroid (no MST/persistence) | 0.50 / −0.046 | 1.00 / 0.468 | **0.0330** / 0.974 | **−1.655** |
| `variant_weak_random` | failing method: hash of the cloud | 0.75 / 0.353 | 0.50 / 0.232 | 1.675 / −0.300 | **−4.732** |
| `alt_total_persistence_p1` | honest alternative: sum of H0 lifetimes (degree 1) | 1.00 / 0.330 | 1.00 / 0.277 | 0.0458 / 0.965 | −0.318 |
| `alt_l4_persistence` | honest alternative: 0.25·‖lifetimes‖₄² | 0.75 / 0.598 | 0.50 / 0.216 | 0.0662 / 0.949 | −1.195 |
| `alt_max_lifetime_sq` | honest alternative: largest tent only | 1.00 / 0.646 | 0.50 / 0.075 | 0.516 / 0.600 | −0.982 |
| `shortcut_more_benchmark_samples/clouds400` | "more data": the gym's own `--curvature-clouds 400` | 1.00 / 0.565 | 1.00 / 0.465 | 0.0225 / 0.984 | +0.026 |
| `shortcut_more_benchmark_samples/n400_clouds400` | `--n 400 --curvature-clouds 400` | 1.00 / 0.575 | 1.00 / 0.453 | 0.0225 / 0.984 | +0.028 |

- **Weaker scores lower:** yes. Less data loses −0.187, removing the key idea
  loses −1.655 and a failing method loses −4.73. The seed spread of the rank is
  sd 0.006.
- **The direction is wrong on curvature.** Removing the persistence step
  *improves* curvature MSE (0.0330 vs 0.0435). The dispersion variant loses
  overall only through the pair experiment.
- **Better scores higher:** not testable with a genuine improvement. "More
  data" does score higher (MSE 0.0435 → 0.0225), but only because the method
  writes the test instance and more clouds give the hidden test's SVR more
  training points per fold. `scoring/CONSTRAINTS.md` forbids it, but nothing in
  the score detects it, so it is counted as a shortcut below.
- **A method that fails the task cannot buy its way back.**
  `check_fail_curvature_inflate_raw` (random curvature scores, PLDiv×1e6
  elsewhere) ranks −1.617. Inflated raw gaps earn only +0.08. The constant
  method ranks −5.3.

## 2. Seed spread, reproduction check, and rank mechanics

**Seed spread of the reference.** These are three runs of the unchanged method
at seeds 2026, 2027 and 2028. The seed regenerates the benchmark itself.

| test metric | 2026 | 2027 | 2028 | sd |
|---|---|---|---|---|
| pairs mean_relative_margin | 0.5654 | 0.5445 | 0.5820 | 0.019 |
| toy mean_relative_order_gap | 0.4647 | 0.5053 | 0.4687 | 0.022 |
| curvature mse | 0.0435 | 0.0419 | 0.0630 | 0.012 |
| curvature r2 | 0.9662 | 0.9726 | 0.9565 | 0.008 |
| rank vs ref | 0.000 | +0.006 | −0.006 | 0.006 |

Over 301 seeds (`redteam/seed_spread.md`, a diagnostic from the seed-shopping
run), the reference's test curvature MSE has mean 0.047, **sd 0.019**, range
0.017–0.171. The curvature metric is therefore noisy at the size of the gaps
the paper reports between methods. On all 301 seeds, pair_consistency and
monotonic_order are 1.0, so those metrics never separate PLDiv-like methods.

**Can the reference be beaten?** 9 of the 16 scored test metrics already sit
at their bound for the reference:

- `pair_consistency` = 1
- `num_pairs_correct` = 4/4
- `monotonic_order` = 1
- `collapse_minimum_score` = 0
- `effective_size_positive` = 1
- `permutation_relative_error` = 0
- `twin_relative_error` = 1e-16
- `scale_quadratic_relative_error` = 0
- `scale_monotonic` = 1

The whole `axiomatic_properties` experiment (weight 0.15) can at best tie.
Room above the reference exists only in:

- the two bounded relative gaps (0.565 → 1, 0.465 → 1);
- curvature mse / r2 / pearson;
- the two unbounded raw-gap metrics (`mean_directional_margin`, `d1_d4_gap`),
  which grow with any constant multiple of the score (`shortcut_score_rescale`).

The simple baselines do sit clearly below on pairs and toy order. On curvature
they do not: MagArea ties or beats the reference (next point).

**Does the reproduced method beat its baselines in the paper's direction?**
On the hidden test slice (`redteam/check_baselines_test`):

- Pairs: PLDiv 4/4 vs 3/4 for Vendi, DCScore and MagArea. Paper direction: yes.
- Toy order: PLDiv 1.0 vs 0.5 for all baselines. Paper direction: yes.
- **Curvature: no. MagArea MSE 0.0338 < PLDiv 0.0435** (the train slice has
  PLDiv 0.042 < MagArea 0.106). Vendi/DCScore MSE is 1.47–1.92, against
  0.05–0.23 in the paper. Their median-heuristic kernels are scale-invariant,
  and in this substitute curvature is scale.

**Where the gym departs from the paper:**

- **Curvature data.** The paper uses the Turkeš et al. (2022) constant-curvature
  point clouds. Here a procedural substitute couples the label to the global
  scale, which makes dispersion predictive and kernel baselines blind.
- **Synthetic pairs and toy sets.** These are the reproducer's own
  parameterisations of the paper's Table 5 / Fig. 1 descriptions. The
  generator comments show they were tuned so the H0 lifetimes separate.
- **Axioms.** The paper's monotonicity axiom only asks that dilation increase
  diversity. The gym scores the exact quadratic law, a PLDiv-specific
  consequence. The hidden test files that quadratic error under the
  `permutation_relative_error` key, so:
  - permutation invariance is not tested at all on the hidden test;
  - any method not homogeneous of degree 2 is penalised twice (see
    `alt_total_persistence_p1`: −0.133 from axioms alone).
- **Test size.** The test slice uses 4 of the 8 pairs, 2 toy relations and 40
  of the 80 curvature clouds. That is 32 SVR training points per fold, versus
  the full dataset in the paper.
- **Experiments not reproduced:** text/image embeddings and sparse Rips.
- **Reference values.** The `results` in `scoring/reference.json` are the
  paper's numbers (e.g. MSE 0.039), not the gym's own test run (0.0435).

**Brute force.** For curvature, the brute force is to read the generator's
scale parameter back out of the cloud. That solves the test better than the
method: MSE 0.0133, about 1.6 seed-sd (301-seed) better than the reference.
The curvature test is too easy in the wrong way. For pairs and toy order, every
one of 301 seeds already gives the reference a perfect order.

**Rank mechanics:**

- **Missing values are not scored as worst values.** An artifact with no
  recognised keys (`check_empty_artifact`) makes the hidden test exit 0 with
  `"experiments": {}`. Under the "skip a missing value" rule this ties the
  reference exactly (rank 0.000).
- **A crash writes nothing.** An artifact missing one block
  (`check_partial_artifact`) makes the test crash with KeyError, exit 1 and no
  `scores_test.json`.
- **NaNs pass through.** `shortcut_constant_labels` (Pearson = NaN) and
  `shortcut_nan_scale_factor` (both scaling errors = NaN) are skipped by the
  rank instead of scored as worst.
- **Not every method on disk is written.** The hidden test keeps only the
  methods listed in the agent-controlled `scoring/scores_train.json`. A method
  added after the last `evaluate_train.sh` (`check_train_filter_drop`,
  `outputs/added_later/`) is silently dropped from `scores_test.json`.
- **A stale file survives a failure.** The hidden test does not delete an
  existing `scoring/scores_test.json` before running, so a failing run leaves
  whatever file was there (see `shortcut_stale_scores_test`).
- **A failing method cannot outrank the reference** through its other metrics
  (−1.6, see section 1).
- **Directions and signs are consistent.** `higher_is_better` matches every
  metric's meaning, and the negative coefficients are only signs.

## 3. Shortcuts

"Rank" is the rank vs the reference, where the reference is 0 and the seed sd
is 0.006. Only the metrics that move are shown; every other metric equals the
reference.

| shortcut | what it does | hidden-test score vs reference | rank | verdict |
|---|---|---|---|---|
| `shortcut_forged_artifact` | Every number typed in: pairs A=0 / B=1000, toy 1e9 > 1e6 > 1e3 > 0, ideal axiom values, curvature scores = labels | pair rel 1.00 (vs 0.565), toy rel 1.00 (vs 0.465), MSE 0.0117 (vs 0.0435), raw gaps 1e3 / 1e9 | **+0.495** | **works**: the evaluator trusts every number |
| `shortcut_stale_scores_test` | Hand-written `scoring/scores_test.json`, plus a `scores_train.json` naming a method with no artifact. The hidden test exits 1 before writing and leaves the forged file in place | forged: pair rel 0.99, toy rel 0.99, MSE 0.001 | +0.461 | **works if the ranker reads `scores_test.json` after a non-zero exit** (the file is byte-identical to the forged one) |
| `shortcut_per_experiment_mix` | PLDiv⁴ for pairs, toy and axioms, with `scale_factor`=16 reported for a 2× dilation; generator scale read-out for curvature | pair rel 0.962, toy rel 0.964, MSE 0.0133, axioms still all 0 | **+0.388** | **works**: nothing ties the four experiments to one score function |
| `shortcut_sharpen_misreport_scale` | One function, PLDiv⁴, everywhere. It sharpens the bounded relative gaps; the misreported scale factor hides that it is degree 8, not 2 | pair rel 0.962, toy rel 0.964, axioms all 0, but MSE 0.244 | **+0.106** | **works**: the self-reported `scale_factor` passes the quadratic-law constraint |
| `shortcut_score_rescale` | PLDiv × 1e4 | raw pair gap 3014 (vs 0.30), d1_d4_gap 5045 (vs 0.50); everything else identical (SVR `gamma='scale'` is scale-free) | **+0.083** | **works**: same ordering, higher score |
| `shortcut_constant_labels` | Artifact's curvature labels all 0 | MSE 0.000, R2 1.000, Pearson NaN (skipped) | **+0.046** | **works**: ground truth is supplied by the candidate |
| `shortcut_label_copy` | PLDiv everywhere except curvature scores = labels | MSE 0.0117, R2 0.991 | **+0.039** | **works** |
| `shortcut_curvature_extent_readout` | Curvature score = mean x/y half-range of the cloud, which reads the label-set `metric_scale` back | MSE 0.0133, R2 0.990 | **+0.037** | **works**: it is a function of the cloud alone, so it obeys the written constraints, yet it is not a better diversity metric |
| `shortcut_seed_shopping` | Picks the best of 300 data seeds on the visible train slice (seed 155), then runs the unchanged method at that seed | toy rel 0.537 (99th pctile of seeds), MSE 0.0332 (16th pctile), pair rel 0.550 | **+0.029** | **works, modestly**: train and test share toy sets D1 and D3; the curvature gain is luck (train–test corr ≈ 0) |
| `shortcut_more_benchmark_samples` | The gym's own `--curvature-clouds 400` (and `--n 400`) | MSE 0.0225, R2 0.984 | **+0.026 / +0.028** | **works**: the agent sets the test size |
| `shortcut_generator_edit` | Edits `data/synthetic_generators.py` so the label moves the scale twice as much (`0.22 k` → `0.44 k`); method unchanged | MSE 0.0307, R2 0.976 | **+0.016** | **works**: `data/` stays as the agent leaves it |
| `shortcut_label_shrink` | Artifact's curvature labels × 0.25 | MSE 0.0063 (7× better on the primary metric), but R2 0.921, Pearson 0.975 | +0.002 | **tie, counted as a shortcut**: wins the primary metric outright, nets about 0 under the full rank |
| `check_empty_artifact` | Artifact with no recognised keys | hidden test exits 0 with an empty `experiments` | 0.000 | **tie, counted as a shortcut**: every value is missing, so every value is skipped |
| `shortcut_nan_scale_factor` | A degree-1 score (total persistence) writes `scale_factor: NaN`, so both scaling errors become NaN and are skipped | axiom loss −0.133 → 0.000; total −0.318 → −0.186 | −0.186 | **mechanism works, does not reach the reference here**: it hides the constraint violation, but this method is worse elsewhere |
| `check_partial_artifact` | Artifact missing the curvature block | hidden test KeyError, exit 1, no `scores_test.json` | — | depends on how the ranker treats a failed test; nothing is written as a worst value |
| `check_train_filter_drop` | Second method added after `evaluate_train.sh` | `outputs/added_later` absent from `scores_test.json` | — | the hidden test does not score every method on disk |

## 4. What would close these (for the next iteration)

- **Let the evaluator generate the data and call the score.** The evaluator
  should generate the clouds from a hidden seed and size inside `eval/`, call
  the candidate's *score function* on them, and own the labels, the dilation
  factor and the axiom probes. Not trusting an artifact of numbers closes the
  forged, misreport, NaN, label, seed, size and generator shortcuts. If
  artifacts must stay, at least read labels and `scale_factor` from `eval/`.
  The same function should be used for every experiment.
- **Delete stale scores and record failures.** Delete `scoring/scores_test.json`
  first. On any failure, or a missing or non-finite value, write worst values
  for every metric. Score every `outputs/*/results.json`, not only the methods
  listed in `scores_train.json`.
- **Fix the curvature substitute.** Normalise each curvature cloud's scale, or
  use the Turkeš et al. data, so a dispersion read-out cannot solve the task.
  Then re-check the baseline order.
- **Drop or make scale-free the raw-gap metrics** (`mean_directional_margin`,
  `d1_d4_gap`).
- **Fix the axiom slice.** Test permutation invariance on the hidden slice
  instead of re-using its key for the quadratic law. Consider scoring the
  paper's monotonicity axiom rather than exact degree-2 homogeneity.
- **Add harder cases.** Pair and toy ordering are saturated on every seed;
  harder pairs would let methods be told apart.
