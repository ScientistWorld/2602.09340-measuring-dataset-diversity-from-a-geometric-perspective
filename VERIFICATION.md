# Verification Report (iteration 11, hardening)

- **Milestone:** secondary_claims (synthetic pairs, toy order, axioms with the long-tail illustration, and curvature regression are reproduced; text, image and sparse-Rips experiments are not).
- **Reference:**
  - `scoring/scores_train.json`, `scoring/scores_test.json` and `scoring/scores.json` were produced by `scripts/run.sh` in CPU job `9832a6be-f70` from the final evaluator and method code.
  - `python validate.py`, `python validate.py --compare` and `python validate.py --post-design` all pass.
- **Hidden-test integrity, headroom and shortcut checks:** see `HARDENING.md` and `redteam/summary.md`.
- **Ready for gym use:** yes.
