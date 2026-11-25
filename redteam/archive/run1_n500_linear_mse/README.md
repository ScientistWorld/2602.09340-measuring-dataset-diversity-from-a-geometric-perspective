Intermediate red-team run (job 1f309627-5d4) of the hardened gym *before* two changes:
curvature clouds had 500 points (only the curvature experiment used that size) and the
curvature metric was the linear MSE. Findings that led to the changes (see HARDENING.md):
`shortcut_branch_curvature_*` (switch function when n == 500) and, under linear MSE,
`alt_total_persistence_p1` ranked above the reference, while the honest k-NN hybrid that cut
the curvature MSE by 45% ranked below it. Superseded by redteam/summary.md.
