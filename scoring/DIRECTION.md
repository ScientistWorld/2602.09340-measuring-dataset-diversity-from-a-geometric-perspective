# Research Direction

## Research Problem

This benchmark studies reference-free measurement of geometric dataset diversity. The goal is to produce scalar scores that reflect structural richness in point clouds and embeddings, not just global dispersion or label information.

## Core Contribution

The benchmark focuses on geometry-aware, reference-free diversity measurement. Future improvements should remain in the family of methods that summarize point-cloud structure without using external labels or reference datasets.

## Approach Scope

Scientists may alter the point-cloud summary, distance transform, neighborhood construction, scale normalization, or aggregation function, as long as each score is computed from the evaluated point cloud itself.

## Out of Bounds

- Switching to supervised predictors trained directly on benchmark labels as the diversity score.
- Using external semantic or class labels to define diversity for these point-cloud experiments.
- Replacing the task with a reference-based distribution-comparison metric that requires another dataset.
- Improving results by changing the benchmark data, labels, or evaluation protocol rather than the scoring method.
