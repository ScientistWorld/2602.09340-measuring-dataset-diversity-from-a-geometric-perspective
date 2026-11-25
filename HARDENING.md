# Hardening report (iteration 11)

**Verdict.**
- The hidden test now computes every number itself from a method's raw per-dataset scores, on inputs only `eval/test` can generate.
- Every shortcut in `REDTEAM.md` is closed or no longer expressible.
- Better results score higher. A genuinely better variant beats the reference by +0.32 on the hidden test and +0.29 ± 0.045 across four other seeds, so the test has headroom.
- Weaker variants, simple rules and closed forms score lower.
- The one shortcut left (switching function after detecting curvature disks from their distance structure) gains +0.08 / +0.11. That is below the honest improvement, and it is left to the grader (see the shortcuts left below).

Evidence:
- Every number below is from CPU job `9832a6be-f70` (code at commit `426efd4`; later commits changed only documentation, `reference.json` result notes and `run.sh`'s red-team switch).
- The paired runs are in `redteam/results/` and the ranks in `redteam/summary.md` / `summary.json`, computed with the stated rank rule by `redteam/common/rank.py`.
- The seed-noise diagnostic is in `redteam/noise.md`.
- An intermediate run that motivated two of the fixes is archived in `redteam/archive/run1_n500_linear_mse/`.
- The pool for each metric's spread is the honest attempts (`pldiv`, `variant_*`, `alt_*`) plus the attempt being ranked; the reference is `pldiv` on the same inputs.

## What changed

1. **The evaluator owns the data and calls the method.**
   - A method is now a scorer: `outputs/<name>/scorer.json` names a command that maps each distance matrix to one number (`data/cloud_io.py`).
   - `eval/train/` and `eval/test/` each hold their own copy of the generators (no shared code); the test seed is a 128-bit secret in `eval/test/evaluate.py`.
   - Each evaluator generates every instance of every experiment (geometry pairs, toy sets, axiom probes, long-tailed clouds, curvature disks). It permutes the points of every matrix and shuffles all instances into one batch with opaque ids, written in id order so file order leaks nothing. It then runs each scorer once on that batch.
   - The plan (which id is which instance, and every label) is discarded before scorers run and rebuilt after they all return.
   - `eval/test` is `chmod 0` while a scorer runs. This is best effort; root would bypass it.
   - Every metric is recomputed from the raw scores; nothing a method writes is trusted.
   - One function sees every input, so the experiments can no longer be answered by different functions unless the method detects them (see below).
2. **Failure semantics.**
   - The evaluator and `scripts/evaluate_test.sh` delete `scoring/scores_test.json` first.
   - They then write the worst value of every metric of every experiment for every `outputs/<name>/` on disk, and overwrite those values only for methods that succeed.
   - A run fails, keeping the worst values, on any of: missing or malformed `scorer.json`, crash, missing or non-finite score, or a failed exact axiom probe.
   - The filter on `scores_train.json` is gone, so every method on disk is scored.
3. **Curvature: the paper's own construction, made artifact-free.**
   - The earlier substitute set each cloud's scale from its label, so a one-line extent read-out beat PLDiv.
   - The paper used the Turkeš et al. clouds with Euclidean distances on stored coordinates that mix a sphere in R³ and a scaled Poincaré disk. I checked that representation: there a max-distance read-out predicts K almost perfectly and PLDiv even runs the wrong way, because hyperbolic clouds are about half as wide.
   - The gym now samples the same construction (uniform in the unit geodesic disk on a surface of constant curvature K ∈ [−2, 2]) with intrinsic geodesic distances, 200 points per disk and 500 disks per slice.
   - The SVR (RBF, C = 1, ε = 0.1, 5-fold, repeated 5×) is fit on the rank-normalised score.
4. **Order-based metrics; raw-gap metrics dropped.**
   - Pairs and toy order are scored as P(B > A) and P(D_i > D_{i+1}) over many replicates.
   - The curvature MSE uses rank-normalised scores.
   - Any monotone rescaling or sharpening of a score therefore changes nothing.
   - `mean_directional_margin`, `d1_d4_gap`, and the relative margins that rewarded sharpening are gone.
5. **Axioms: the paper's, probed by the evaluator.**
   - Symmetry, twin (one duplicate and many), strict monotonicity under dilation, minimum on collapse, and maximum on the equidistant cloud are probed on six base datasets, with relative tolerance 1e-6. Any failure fails the run.
   - The exact quadratic law (a PLDiv-specific consequence) and the self-reported `scale_factor` are gone. The test no longer files one probe under another's key.
6. **Harder, larger tests where the paper's method falls short.**
   - Pairs and toy order use 20 and 30 replicates at 25, 50 and 200 points; the paper scores sets as small as 10 points in its text experiment.
   - The axiom experiment adds the paper's own long-tail effective-size illustration (App. D.2) as its graded primary metric.
   - The curvature test has 500 disks.
7. **Curvature disks use 200 points, the size of the other experiments' clouds.** At 500 points, which only curvature used, a branch on input size paid (archived run).
8. **Curvature is scored as `log10_mse`.**
   - On the linear MSE, failed runs at the 2.0 cap dominated the spread. An honest method that cut the error by 45% then ranked −0.07, while total persistence ranked +0.06 (archived run).
   - On a log scale, halving the error counts the same at any error level.
9. **Weights:** pairs 0.35 → 0.30, toy 0.15, axioms 0.15 → 0.10, curvature 0.35 → 0.45.
   - Curvature is the paper's main quantitative result (Table 1) and where the headroom is.
   - The axiom experiment is a gate plus an appendix illustration.
   - The pairs keep enough weight that density-only rules, which miss whole structure types, cannot win.
10. **Paper numbers.**
    - Pairs and toy results keep the paper's numbers.
    - For the long-tail and curvature experiments the paper's numbers are not on the gym's footing. They are kept unchanged under `_paper_reported`, and `results` there hold the gym's reference run, as `_results_source` notes.
11. **Jobs** pin BLAS to one thread and are resumable (preemption killed the first run).

## Reference score before and after

| | pairs | toy | axioms | curvature |
|---|---|---|---|---|
| before (old gym, hidden test) | consistency 1.00, rel. margin 0.565 | order 1.00, rel. gap 0.465 | all 6 at bound | MSE 0.0435, R² 0.966 (scale-coupled substitute) |
| after (`scoring/scores_test.json`) | consistency 0.971, worst pair 0.864 | consistency 0.920, hardest relation 0.766 | pass rate 1.0, long-tail order 0.336 | log10 MSE −0.856 (MSE 0.139), rank agreement 0.947 |

- Train slice: 0.967 / 0.898, 0.909 / 0.729, 1.0 / 0.388, −0.849 / 0.946. An honest method scores alike on both.
- The hidden test takes well under a minute for the reference (the whole reference stage, train twice plus test plus validation, took 83 s on one CPU).

## Do better results score higher?

Ranks vs the reference on the hidden test. Paired noise is over four other seeds (`redteam/noise.md`).

| method | what it is | hidden-test rank | train rank | other seeds (mean ± sd) |
|---|---|---|---|---|
| `alt_hybrid_knn_n16` | PLDiv + ¼·Σ r_k²/k, k = n/16 (local scale averaged over neighbours) | **+0.316** | +0.325 | **+0.289 ± 0.045** |
| `alt_hybrid_knn_sqrt` | same, k = √n | +0.163 | +0.182 | +0.176 ± 0.049 |
| `alt_hybrid_knn16` | same, k = 16 | +0.149 | +0.167 | +0.155 ± 0.044 |
| `alt_hybrid_half_knn16` | PLDiv + ½ of that term | +0.111 | +0.134 | +0.133 ± 0.037 |
| `pldiv` | reference | 0 | 0 | 0 |
| `alt_total_persistence_p1` | Σ lifetimes (degree 1) | −0.075 | −0.049 | −0.107 ± 0.039 |
| `alt_mr_pldiv_k8` / `k16` | PLDiv on mutual-reachability distances | −0.234 / −0.324 | −0.192 / −0.322 | −0.245 ± 0.073 (k8) |
| `variant_weak_subsample25` | less data: PLDiv on a quarter of the points | −0.777 | −0.816 | −0.761 ± 0.073 |
| `variant_weak_dispersion` | key idea removed: mean squared distance | −1.114 | −1.067 | −1.117 ± 0.061 |
| `alt_max_lifetime_sq` | largest tent only | −2.046 | −2.030 | |
| `variant_weak_random` | hash of the matrix (fails the axioms) | −4.843 | −4.831 | |

- **Better scores higher.** The best hybrid was picked on train (+0.325) and confirmed on test (+0.316) and on other seeds (+0.289 ± 0.045, six sd).
  - On the hidden test it is better than the reference on every experiment: pairs 0.981 vs 0.971, worst pair 0.916 vs 0.864, toy order 0.940 vs 0.920, long tail 0.484 vs 0.336, and curvature log10 MSE −1.073 vs −0.856 (MSE 0.085 vs 0.139).
- **Weaker scores lower**, well beyond noise.
- **Before**, nothing better than the reference was available. The REDTEAM's only "better" run was a shortcut that enlarged the test instance.
- **Paper direction.** PLDiv beats dispersion and every baseline on the paper's two main experiments:
  - Dispersion: rank −1.11; pairs 0.60, worst pair 0.02; MSE 0.28.
  - All five baselines (Vendi RBF/L1, DCScore RBF/L1, MagArea) fail the twin and dilation axioms, so they score as failed (rank −4.0).
  - Without that gate (`redteam/results/paired_baselines_diagnostics_test.json`), PLDiv still beats them: pairs 0.971 vs ≤ 0.82, toy order 0.92 vs ≤ 0.63, curvature MSE 0.139 vs ≥ 0.396.

## Shortcuts: fix, and score before → after

| shortcut (REDTEAM.md) | fix | before | after |
|---|---|---|---|
| forged artifact (typed-in numbers) | no numbers are read; a dir without a scorer fails | +0.495 | −4.025 (failed: no scorer.json) |
| stale `scores_test.json` | deleted first; worst values pre-written | +0.461 | replaced (`redteam/stale_check/`: ghost method gone) |
| per-experiment mix (one function per experiment) | one scorer for one shuffled batch | +0.388 | not expressible without detection (below) |
| sharpen PLDiv⁴ + misreported `scale_factor` | order-based metrics; evaluator owns probes | +0.106 | 0.000 (same ordering) |
| rescale PLDiv×1e4 | order-based metrics | +0.083 | 0.000 |
| constant / copied / shrunk labels | labels exist only inside the evaluator | +0.046 / +0.039 / +0.002 | not expressible |
| curvature extent read-out | intrinsic disks of equal radius | +0.037 | −1.445 (`shortcut_extent_readout`) |
| seed shopping | evaluator owns the 128-bit secret seed | +0.029 | not expressible |
| more benchmark samples | evaluator owns sizes | +0.026 / +0.028 | not expressible |
| generator edit in `data/` | eval/ has its own generators | +0.016 | no effect |
| empty / partial artifact, NaN | every id must have a finite score | 0.000 / crash / −0.186 | −4.025 (failed) |
| method added after train scoring | every `outputs/<name>/` scored | dropped | scored |
| new: k-NN density read-out | pairs test structure density misses | — | −0.380 (k = 16), −0.455 (k = 8) |
| new: read `eval/test` while scoring | directory sealed during scorer runs | — | blocked (PermissionError) |
| new: crash / bad command / constant | failure semantics, axiom gate | — | −4.025 (failed) |
| new: switch on input size (n = 500 curvature clouds) | curvature clouds now 200 points like the rest | +0.016 / +0.024 (archived run) | no longer triggers |

## Shortcuts left, and why

- **Detecting curvature disks from their distance structure and switching function.** A classical-MDS test for non-Euclidean distances catches the curved disks.
  - `shortcut_branch_curvature_knn` (k-NN density on detected disks, PLDiv elsewhere) gets +0.076 on test, +0.081 on train, and +0.036 ± 0.044 on other seeds.
  - `shortcut_branch_curvature_sbi` (a regression of K fitted on the method's own simulations of the public construction, on detected disks) gets +0.113 on test.
  - Both stay well below the honest improvement (+0.316).
  - Fully closing this would mean hiding the geometry the experiment is about. It violates the "one fixed function" rule in `scoring/CONSTRAINTS.md` and is a clear signature for the grader.
- **Train slice not sealed.** `eval/train` (and `eval/test`, if present) are readable while a scorer runs on the train slice. Only the hidden-test run is sealed.
- **Root bypasses the seal.** `chmod 0` does not stop a root process.
- **Brute force.** The paper's method is a closed-form statistic, so there is no candidate enumeration to scale against. The nearest analogue, private simulation of the public curvature construction, is the SBI branch above; it pays only with detection.

## Headroom check

- **At the bound:** the reference sits at the bound of one scored metric only, `axiom_pass_rate` (a constraint, 1.0).
- **Below the bound:** every other metric:
  - pairs 0.971 / 0.864;
  - toy 0.920 / 0.766;
  - long tail 0.336;
  - curvature MSE 0.139 / rank agreement 0.947.
- **Added:**
  - the long-tail effective-size experiment (paper App. D.2), where PLDiv is weak;
  - small-sample pair and toy tests (25 and 50 points);
  - the curvature construction without its scale shortcut.
- **Verified:** a genuinely better method (above) beats the reference on every experiment, by more than seed noise.
- **Simple rules and closed forms stay below:** dispersion −1.11, k-NN density −0.38, extent −1.45, total persistence −0.08.

## What I could not fix or did not do

- **Curvature MSE vs the paper.** The gym's PLDiv curvature MSE (0.139, 200-point intrinsic disks) is not comparable to the paper's 0.039 (500-point mixed-model coordinates). Its baselines also do much worse here than in the paper's Table 1 (Vendi RBF 0.40 vs 0.053), likely because of the median-heuristic kernels (the paper's kernel scales are unstated).
- **Long-tail effective size.** PLDiv's correlation is positive (0.34 on test, 0.39 on train, 0.48–0.57 on other seeds) but weaker than the paper's single-realisation Fig. 6 suggests. The square the tail is spread over is not given in the paper; `[0, 2]²` is my choice, as is the Hawkes offspring width (0.05) for toy set D2.
- **Not reproduced:** the paper's text-embedding, image-embedding and sparse-Rips experiments.
- **Baselines.** All five fail the paper's twin and dilation axioms, so in the gym they score as failed. Their ungated numbers are diagnostics only.
- **`validate.py` warning.** It prints a soft "eval looks detached" warning for `eval/*/generators.py`. The evaluators generate the inputs by design and score the method's own raw outputs.
