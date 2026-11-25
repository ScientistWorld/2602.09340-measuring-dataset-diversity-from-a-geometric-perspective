# Paper's Method

## Key Contribution

The paper introduces PLDiv, a reference-free data diversity metric derived from topological data analysis. It measures geometric diversity by summarizing the persistence of topological features in a dataset.

## Approach

PLDiv works from a point cloud or its distance matrix:
- It builds a Vietoris-Rips filtration and computes persistent homology. The experiments use H0, where the finite lifetimes are the distances at which connected components merge.
- The persistence diagram is turned into a persistence landscape, and PLDiv is the sum of the landscape integrals.
- The closed form is `PLDiv(X) = 1/4 * sum_i (death_i - birth_i)^2`.

For H0, every birth is 0 and the finite deaths are exactly the edge lengths of the minimum spanning tree of the distance graph.

The implementation (`method/pldiv.py`) does the following:
- It takes the distance matrix and extracts the MST edge lengths: scipy's MST for strictly positive distances, and an exact Kruskal pass when exact duplicates (zero distances) are present.
- It applies the closed form.
- `method/score_clouds.py` is the scorer the evaluators call; `scripts/method.sh` registers it as `outputs/pldiv/scorer.json`.

The paper's epsilon sparse-Rips scalability variant is not reproduced.

## Main Claims

Primary: PLDiv captures geometric and topological diversity better than existing diversity metrics on controlled synthetic point clouds (8/8 geometry pairs) and on curvature-labelled point clouds (Table 1: MSE 0.039 vs 0.052–0.229).

Secondary:
- PLDiv satisfies core diversity axioms (effective size, monotonicity, twin, symmetry; illustrated on long-tailed data in App. D.2);
- it is interpretable through persistence lifetimes;
- it works on text and image embeddings;
- it can be approximated with sparse filtrations.

This gym reproduces:
- the synthetic pairs, the toy ordering, the axioms with the long-tail illustration, and the curvature regression;
- the comparison with Vendi Score, DCScore and MagArea (`baseline/`).

Not reproduced: the text, image and sparse-runtime experiments.

## Reproduced results (hidden test, `scoring/scores_test.json`)

| Experiment | PLDiv | Note |
|---|---|---|
| Geometry pairs | pair consistency 0.971, worst pair 0.864 | 1.000 on 5 of 8 pairs; snake 0.979, hole vs filled 0.921, hierarchical clusters 0.864 |
| Toy order | 0.920, hardest relation 0.766 | D1 > D2 (uniform vs clustered pattern) is the hard relation |
| Axioms | pass rate 1.0; long-tail effective size 0.336 | Positive, but weaker than the paper's single-realisation Fig. 6 suggests |
| Curvature | log10 MSE −0.856 (MSE 0.139), rank agreement 0.947 | 200-point intrinsic disks; not on the paper's footing (0.039) |

Every baseline violates the twin and monotonicity axioms, so the gym scores it as failed. Without that gate, PLDiv still beats every baseline:
- pairs: 0.971 vs ≤ 0.82;
- toy order: 0.92 vs ≤ 0.63;
- curvature MSE: 0.139 vs ≥ 0.396.
