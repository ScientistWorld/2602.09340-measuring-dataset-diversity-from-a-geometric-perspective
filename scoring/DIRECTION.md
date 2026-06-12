# Research Direction

## Research Problem

This benchmark studies reference-free measurement of geometric dataset diversity. The goal is to produce scalar scores that reflect structural richness in point clouds and embeddings, not just global dispersion or label information.

## Core Contribution

The paper's contribution is a topology-aware diversity score based on persistent structure. Future improvements should remain in the family of geometry-aware, reference-free diversity measures that summarize point-cloud structure.

## Approach Scope

Scientists may alter the topological summary, filtration choice, persistence weighting, sparse graph approximation, scale normalization, or aggregation function, as long as each score is computed from the evaluated point cloud itself.

## Out of Bounds

- Switching to supervised predictors trained directly on benchmark labels as the diversity score.
- Using external semantic or class labels to define diversity for these point-cloud experiments.
- Replacing the task with a reference-based distribution-comparison metric that requires another dataset.
- Improving results by changing the benchmark data, labels, or evaluation protocol rather than the scoring method.
