seeds: 301; shopped seed (best visible train score): 155

| test metric | mean | sd | min | median | max | seed 2026 (pctile) | seed 155 (pctile) | corr(train, test) |
|---|---|---|---|---|---|---|---|---|
| synthetic_geometry_pairs.pair_consistency | 1.0000 | 0.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 (100) | 1.0000 (100) | nan |
| synthetic_geometry_pairs.mean_relative_margin | 0.5532 | 0.0242 | 0.4809 | 0.5538 | 0.6245 | 0.5654 (70) | 0.5504 (45) | -0.10 |
| toy_diversity_order.monotonic_order | 1.0000 | 0.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 (100) | 1.0000 (100) | nan |
| toy_diversity_order.mean_relative_order_gap | 0.4810 | 0.0252 | 0.4120 | 0.4819 | 0.5425 | 0.4647 (27) | 0.5370 (99) | 0.31 |
| curvature_regression.mse | 0.0473 | 0.0194 | 0.0168 | 0.0427 | 0.1714 | 0.0435 (53) | 0.0332 (16) | -0.03 |
| curvature_regression.r2 | 0.9639 | 0.0173 | 0.8454 | 0.9674 | 0.9874 | 0.9662 (43) | 0.9732 (72) | -0.16 |
| curvature_regression.pearson | 0.9836 | 0.0081 | 0.9264 | 0.9853 | 0.9945 | 0.9840 (38) | 0.9873 (66) | -0.14 |

seeds with test pair_consistency = 1: 301/301; with test monotonic_order = 1: 301/301
