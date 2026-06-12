# Reproduction Milestones

**Current: core_claim_plus**

## Progress Log

### [2026-06-12 03:36] - secondary_claims
- Implemented and scored H0 PLDiv on synthetic geometry pairs, toy diversity ordering, and a curvature-regression substitute using the paper's SVR protocol.
- Added numerical checks for the paper's effective-size, permutation symmetry, twin invariance, and quadratic scaling claims.
- Packaged reusable scripts, evaluator, scoring targets, and environment files.

### [2026-06-12 04:05] - core_claim_plus
- Continuation audit found the implementation and evaluator separation are sound.
- Reset active milestone to `core_claim_plus` while a CPU container job regenerates stale scores with the newly added effective-size axiom metrics.

## Stop Justification
- Pending verification job should restore `secondary_claims` once `scores.json` includes the effective-size axiom metrics and baseline scores.
