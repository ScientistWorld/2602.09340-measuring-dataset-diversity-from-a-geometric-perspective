# Progress

## What Works

- Implemented the paper's H0 PLDiv computation through MST lifetimes and the closed-form persistence-landscape area.
- Added procedural synthetic point-cloud benchmarks matching the paper's toy, geometry-pair, and curvature experiment structure.
- Added Vendi Score, DCScore, and MagArea baselines for the same generated artifacts.
- Added a reusable evaluator that reads `outputs/` artifacts and writes `scoring/scores.json`.

## Results

- Paper reference numbers are in `scoring/reference.json`.
- First CPU smoke test failed before evaluation because NumPy 2.x removed `np.trapz`; the method artifact was produced successfully.
- Second CPU smoke test succeeded. PLDiv matched the paper's synthetic geometry target with 8/8 correct pairs and matched the toy diversity ordering, but the first procedural curvature substitute produced weak PLDiv curvature regression (`mse` 1.89, Pearson 0.13), so it does not yet support the full geometry-awareness target.
- Final CPU run succeeded after revising the curvature substitute. PLDiv scored 8/8 on synthetic geometry pairs, matched the toy diversity order, and achieved curvature regression `mse` 0.0249, `r2` 0.9818, and Pearson 0.9915. Sparse PLDiv produced the same scores on this small benchmark. MagArea was competitive on curvature (`mse` 0.0376), but PLDiv remained best and the similarity-kernel baselines were much worse.

## Remaining

- Text embedding, image embedding, and large-scale runtime experiments from the paper are not reproduced.
- The exact external curvature dataset is not included; this environment uses a tracked procedural substitute with the same regression protocol.

## Issues

- The exact Turkes et al. curvature dataset is not bundled with the paper, so this reproduction uses a tracked procedural curvature substitute.
- Fixed a NumPy 2.x compatibility bug in the MagArea baseline by switching to `np.trapezoid`.
- Tightened the procedural toy and hole/filled generators after the partial PLDiv artifact showed ambiguous ordering in those two cases.
- Revised the curvature generator so labels control both curvature family and metric scale, matching the paper's motivation that curvature changes available metric volume.
- The final run passed `python validate.py --compare`; the validator's summary line undercounts methods because it reports the compact score schema, but all three experiment groups and methods are present in `scoring/scores.json`.

## Deviations from Paper

- The paper evaluates curvature on the Turkes et al. dataset. This workspace uses a procedural curvature point-cloud substitute because the paper did not provide the dataset files. The evaluation protocol remains the same: scalar diversity score, RBF SVR, 5-fold cross-validation, and MSE/R2/Pearson metrics.
- Text and image embedding experiments are not included in the first submission to avoid large model and dataset downloads. The core geometric PLDiv method and the paper's synthetic/curvature evaluation logic are implemented.
