# Reproduction Milestones

**Current: secondary_claims**

## Progress Log

### [2026-06-12 03:10] - none
- Started the reproduction for "Measuring Dataset Diversity from a Geometric Perspective."
- Identified PLDiv as the paper's core method: H0 persistent homology, persistence landscapes, and the closed-form sum of squared lifetimes.

### [2026-06-12 03:18] - method_runs
- Implemented H0 PLDiv from Euclidean point clouds and distance matrices using MST edge deaths as finite H0 lifetimes.
- Added procedural point-cloud benchmarks and scripts that write method artifacts under `outputs/pldiv/`.
- Confirmed the method pipeline executes end-to-end on the lightweight geometric tasks.

### [2026-06-12 03:24] - core_claim
- Reproduced the central claim on controlled geometric diversity tasks: PLDiv ranks all eight synthetic geometry pairs in the expected direction and matches the toy diversity ordering.
- Reproduced the paper's curvature-regression protocol on a tracked procedural substitute with PLDiv MSE 0.0249, R2 0.9818, and Pearson 0.9915.
- Packaged reusable baseline, method, evaluation, scoring, download, and reproduction scripts with `eval/` separated from `method/`.

### [2026-06-12 03:33] - secondary_claims
- Added and validated the paper's axiomatic-property checks for permutation symmetry, twin invariance, and metric scaling.
- Fixed H0 duplicate handling so zero-distance duplicate points contribute zero-death merges, preserving the twin property.
- Final CPU container job passed `validate.py --compare` with PLDiv scoring 8/8 synthetic pairs, exact toy ordering, near-zero axiom errors, and curvature MSE 0.0249.

## Stop Justification
- Stopping at `secondary_claims`: core geometric claims and one secondary theoretical claim are reproduced and packaged. Text, image, and large-scale runtime experiments remain out of scope for this lightweight environment.
