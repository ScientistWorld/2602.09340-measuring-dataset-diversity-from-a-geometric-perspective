# Paper's Method

## Key Contribution

The paper introduces PLDiv, a reference-free data diversity metric derived from topological data analysis. It measures geometric diversity by summarizing the persistence of topological features in a dataset.

## Approach

Given a point cloud or embedding set, the method builds a Vietoris-Rips filtration and computes persistent homology. In the reproduced experiments it uses H0 features, where finite lifetimes correspond to component merge distances in the filtration. The persistence diagram is converted conceptually into persistence landscapes, and PLDiv is the sum of the landscape integrals. The closed form used in code is:

`PLDiv(X) = 1/4 * sum_i (death_i - birth_i)^2`.

For H0, all finite births are zero and the finite death times are exactly the minimum-spanning-tree edge lengths of the distance graph, so the implementation computes Euclidean pairwise distances, extracts MST lifetimes, and applies the closed form. The paper's epsilon sparse-Rips scalability variant is documented in the paper but is not claimed as reproduced here.

## Main Claims

Benchmark primary claim: PLDiv captures geometric and topological structural diversity better than existing diversity metrics on controlled synthetic point clouds and curvature-labeled point clouds.

Secondary claims: PLDiv satisfies core diversity axioms, is interpretable through persistence lifetimes, works across text and image embeddings, and can be approximated with sparse filtrations for improved scalability. This reproduction validates the axiom and curvature-regression claims; text, image, and sparse-runtime experiments remain future work.
