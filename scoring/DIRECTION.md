# Research Direction

## Research Problem

Reference-free measurement of geometric dataset diversity: a single scalar per dataset that reflects structural richness (clusters, bridges, loops, manifolds, spread, curvature), not just global dispersion. It must satisfy the basic diversity axioms exactly.

## Core Contribution

Geometry-aware, axiom-respecting diversity scores computed from a dataset's distance matrix alone.

## Approach Scope

Scientists may change any of the following, as long as the result is one fixed function of the distance matrix that satisfies the axioms:
- the summary of the dataset's geometry or topology;
- the filtration or neighbourhood construction;
- the distance transform;
- scale handling;
- the aggregation.

Known open fronts:
- the reference is noticeably weak at predicting curvature from 200-point clouds;
- it is weak on long-tailed data, where diversity should grow as points spread out of a cluster;
- it is weak at telling uniform from clustered patterns with few points.

## Out of Bounds

- Supervised predictors trained on benchmark labels or orderings (including labels simulated from the benchmark generators) used as the score.
- Detecting the experiment or generator an input comes from and switching behaviour.
- External labels, reference datasets or pretrained embeddings.
- Changing the benchmark data, labels, probes or evaluation protocol rather than the score.
