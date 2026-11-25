# Design Notes

The gym was redesigned in iteration 11 (hardening); `HARDENING.md` documents every change and the evidence behind it. In short:

- **Methods are scorers.** `outputs/<name>/scorer.json` names a command mapping one distance matrix to one scalar (`data/cloud_io.py`).
- **The evaluators own the data.** `eval/train` (public seed) and `eval/test` (secret seed) each hold their own generators. They generate every instance, run each scorer once on a shuffled batch, and recompute every metric from the raw scores.
- **The axioms are a gate.** Any failed exact probe, missing score, non-finite score or crash gives the worst value in every metric.
- **Curvature uses the paper's construction.** Unit geodesic disks on constant-curvature surfaces, intrinsic distances, 200 points, 500 disks per slice, scored by log10 MSE of the fixed SVR protocol on rank-normalised scores.
- **The red-team is reproducible.** `RUN_REDTEAM=1 bash scripts/run.sh` runs `redteam/run_all.sh`; ranks use `redteam/common/rank.py`.
