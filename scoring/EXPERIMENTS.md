# Experiment Overview

Every experiment scores one fixed scalar diversity score, applied to distance matrices that the evaluator generates. All experiments' inputs arrive together in one shuffled batch.

## synthetic_geometry_pairs
Tests whether the score ranks the member of a controlled pair with the richer geometric organisation (loops, bridges, clusters, manifolds, voids) above its less varied partner at comparable spatial scale. Each pair is tested over many independent samples, with as few as 25 points as well as 200, so the score has to be reliable as well as right on average. A separate metric checks that no kind of structure is systematically missed.

## toy_diversity_order
Tests whether the score follows an intuitive ordering: a uniformly scattered set, then a self-exciting clustered pattern, then two clusters, then one compact cluster. The test covers many samples and small as well as moderate sample sizes.

## axiomatic_properties
Tests whether the score behaves like a diversity measure:
- **Exact constraint.** The score is unchanged by reordering points or adding exact duplicates. It rises when all distances are stretched and falls when they shrink. It is lowest for a cloud of identical points and at least as high for equally spaced points of the same diameter. Any violation fails the whole run.
- **Graded.** Diversity should grow as points leave a compact cluster for a spread-out tail.

## curvature_regression
Tests whether the score carries enough geometric information to predict the curvature of the surface a point cloud was sampled from, under a fixed regression protocol that the evaluator owns. The clouds are disks of the same intrinsic size on surfaces of different constant curvature, so curvature has to be read from the geometry, not from global scale. A secondary metric checks the direction: negatively curved data should score as more diverse.
