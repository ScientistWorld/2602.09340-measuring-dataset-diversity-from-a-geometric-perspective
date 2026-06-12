# Reproduction Milestones

**Current: secondary_claims**

## Progress Log

### [2026-06-12 03:36] - secondary_claims
- Implemented and scored H0 PLDiv on synthetic geometry pairs, toy diversity ordering, and a curvature-regression substitute using the paper's SVR protocol.
- Added numerical checks for the paper's effective-size, permutation symmetry, twin invariance, and quadratic scaling claims.
- Packaged reusable scripts, evaluator, scoring targets, and environment files.

### [2026-06-12 04:05] - core_claim_plus
- Continuation audit found the implementation and evaluator separation are sound.
- Reset active milestone to `core_claim_plus` while a CPU container job regenerates stale scores with the newly added effective-size axiom metrics.

### [2026-06-12 03:42] - secondary_claims
- CPU container verification job `599284ce-f18` completed successfully with exit code 0.
- Regenerated PLDiv, baseline, and evaluator artifacts; structural checks passed and follow-up validation now keeps official scores limited to the reproduced paper method.
- Restored `secondary_claims`: PLDiv supports the synthetic/toy core claim, curvature-regression claim, and effective-size/invariance/scaling axiom checks.

## Stop Justification
- Stopping at `secondary_claims` because the reusable environment is packaged and verified, while reaching `majority` would require adding the paper's larger text, image, or runtime experiments.
