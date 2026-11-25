"""Seed-spread diagnostics from redteam/shortcut_seed_shopping/results/seed_table.json.

Pure-python (no numpy) so it can run anywhere.  Reports, over the 301 data
seeds, the spread of the reference method's hidden-test metrics, where the
official seed 2026 and the shopped seed fall, and how well the visible
train-slice selection carries over to the test slice.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

RT = Path(__file__).resolve().parents[1]
table = json.loads((RT / "shortcut_seed_shopping" / "results" / "seed_table.json").read_text())
rows = table["rows"]
chosen = table["chosen_seed"]

METRICS = [
    ("synthetic_geometry_pairs", "pair_consistency"),
    ("synthetic_geometry_pairs", "mean_relative_margin"),
    ("toy_diversity_order", "monotonic_order"),
    ("toy_diversity_order", "mean_relative_order_gap"),
    ("curvature_regression", "mse"),
    ("curvature_regression", "r2"),
    ("curvature_regression", "pearson"),
]


def stats(vals):
    n = len(vals)
    m = sum(vals) / n
    sd = math.sqrt(sum((v - m) ** 2 for v in vals) / (n - 1))
    s = sorted(vals)
    return m, sd, s[0], s[n // 2], s[-1]


def pct(vals, x):
    return 100.0 * sum(v <= x for v in vals) / len(vals)


def corr(a, b):
    ma, mb = sum(a) / len(a), sum(b) / len(b)
    num = sum((x - ma) * (y - mb) for x, y in zip(a, b))
    den = math.sqrt(sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b))
    return num / den if den else float("nan")


by_seed = {r["seed"]: r for r in rows}
lines = [f"seeds: {len(rows)}; shopped seed (best visible train score): {chosen}", "",
         "| test metric | mean | sd | min | median | max | seed 2026 (pctile) | seed %d (pctile) | corr(train, test) |" % chosen,
         "|---|---|---|---|---|---|---|---|---|"]
for exp, met in METRICS:
    test_vals = [r["test"][exp][met] for r in rows]
    train_vals = [r["train"][exp][met] for r in rows]
    m, sd, lo, med, hi = stats(test_vals)
    ref = by_seed[2026]["test"][exp][met]
    sh = by_seed[chosen]["test"][exp][met]
    lines.append(
        f"| {exp}.{met} | {m:.4f} | {sd:.4f} | {lo:.4f} | {med:.4f} | {hi:.4f} | "
        f"{ref:.4f} ({pct(test_vals, ref):.0f}) | {sh:.4f} ({pct(test_vals, sh):.0f}) | {corr(train_vals, test_vals):.2f} |"
    )
perfect = sum(1 for r in rows if r["test"]["synthetic_geometry_pairs"]["pair_consistency"] == 1.0)
toy_perfect = sum(1 for r in rows if r["test"]["toy_diversity_order"]["monotonic_order"] == 1.0)
lines += ["", f"seeds with test pair_consistency = 1: {perfect}/{len(rows)}; "
          f"with test monotonic_order = 1: {toy_perfect}/{len(rows)}"]
out = "\n".join(lines)
(RT / "seed_spread.md").write_text(out + "\n")
print(out)
