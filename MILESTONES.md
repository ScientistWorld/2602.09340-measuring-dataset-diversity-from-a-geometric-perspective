# Reproduction Milestones

**Current: secondary_claims**

## Progress Log

### [2026-11-25 23:55] - secondary_claims (hardening, iteration 11)
- Rebuilt the test so the evaluator generates every input (secret test seed) and calls each method's scorer, recomputing every metric from raw per-dataset scores. The test now has exact axiom gating and worst-value failure semantics, and deletes stale score files.
- Replaced the scale-coupled curvature substitute with the paper's own construction (unit geodesic disks on constant-curvature surfaces, intrinsic distances). Added small-sample pairs and toy tests and the paper's long-tail effective-size illustration.
- Red-team (CPU job 9832a6be-f70): every REDTEAM.md shortcut is closed or not expressible. A genuinely better variant ranks +0.32 (+0.29 +- 0.045 over other seeds). Weaker variants and simple rules rank below the reference. PLDiv beats dispersion and all baselines on pairs and curvature. Details in HARDENING.md.

### [2026-06-12 04:37] - secondary_claims
- Completed final verification audit for gym readiness.
- Removed generated `jobs/` and `trajectory/` artifacts from git tracking while preserving reusable source, data, evaluation, and scoring files.
- Revalidated the workspace with `python validate.py --compare`; the milestone remains `secondary_claims`.

### [2026-06-12 04:33] - secondary_claims
- Re-audited the completed workspace with two delegated checks covering method integrity and evaluation/scoring separation.
- Confirmed exact H0 PLDiv is implemented via MST lifetimes and the closed-form persistence-landscape area, while non-paper kNN approximation is excluded from official claims.
- Re-ran `python validate.py --compare` locally; scoring, import separation, train/test wiring, and artifact-based evaluation checks all passed.

### [2026-06-12 04:29] - secondary_claims
- CPU container verification job `ad1c4603-906` completed successfully with exit code 0.
- The packaged environment regenerated outputs, train/test scores, and `validate.py --compare` reported all scoring and structure checks passed.
- Final verification is complete at `secondary_claims`.

### [2026-06-12 04:25] - secondary_claims
- Final verification cleanup checked scoring validation, import separation, train/test wiring, method-agnostic documentation, and reusable evaluation scripts.
- Made the evaluator enumerate arbitrary candidate artifacts and cleaned from-scratch-visible wording so it no longer leaks method-specific terminology.
- Kept the milestone at `secondary_claims` and submitted a CPU container verification job for the updated evaluator.

### [2026-06-12 04:19] - secondary_claims
- Audited scoring integrity and removed the kNN-MST approximation from official sparse-PLDiv claims because it is not the paper's epsilon sparse-Rips method.
- Kept the milestone based on exact H0 PLDiv, synthetic/toy geometry results, curvature-regression reproduction, and axiom checks.
- Submitted a CPU container verification job to regenerate scores with the cleaned exact-PLDiv-only scoring schema.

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
- Completed at milestone `secondary_claims`.
