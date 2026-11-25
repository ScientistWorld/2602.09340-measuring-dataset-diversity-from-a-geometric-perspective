# Problem Definition

## Research Question

How can the structural diversity of a dataset be measured from its geometry, rather than only from entropy, feature dispersion, or pairwise-similarity summaries?

A diversity score here is a single number computed from one dataset, given as the matrix of pairwise distances between its points. It needs no reference dataset and no labels.

## Why It Matters

Dataset diversity affects robustness, fairness, generalization, and the risk of homogenization in generated data. A useful score should detect meaningful geometric variation (clusters, bridges, loops, manifolds, curvature, how evenly points spread) and not just how far points are from their centre. It should also behave like a diversity measure:
- reordering points or adding exact duplicates changes nothing;
- spreading all points apart increases diversity;
- a cloud of identical points is the least diverse.

## Success Criteria

A successful score:
- ranks controlled datasets in the expected order of geometric richness, including when only a few dozen points are available;
- grows as points move out of a compact cluster into a spread-out tail;
- carries enough geometric information to predict the curvature of the surface a point cloud was sampled from;
- satisfies the basic diversity axioms exactly.

It does all of this with one fixed function applied identically to every dataset.
