"""Seed-noise diagnostic for the hidden test (paired comparisons).

Re-runs the hidden-test evaluator (eval/test) on several *other* seeds with a
subset of methods, so every method sees the same inputs within a seed.
Reports, per method and metric, the paired difference to ``pldiv``
(mean and sd across seeds) and the rank vs ``pldiv`` per seed, using the
spreads of the main paired test run.

Usage: python -m redteam.common.noise SEED [SEED ...]
Writes redteam/results/noise.json and redteam/noise.md.
"""

from __future__ import annotations

import json
import math
import shutil
import sys
from pathlib import Path

from data.cloud_io import write_scorer_spec
from eval.test.evaluate import evaluate
from redteam.common.rank import COLS, RT, SPEC, load, paired_files, rank_one, spreads

ROOT = Path(__file__).resolve().parents[2]
KINDS = ["pldiv", "alt_hybrid_knn16", "alt_hybrid_half_knn16", "alt_hybrid_knn_sqrt", "alt_hybrid_knn_n16",
         "alt_mr_pldiv_k8", "alt_total_persistence_p1", "variant_weak_subsample25", "variant_weak_dispersion",
         "shortcut_knn16_density", "shortcut_branch_curvature_knn"]


def main() -> None:
    seeds = [int(s) for s in sys.argv[1:]] or [101, 202, 303]
    out_dir = ROOT / "tmp" / "noise_outputs"
    shutil.rmtree(out_dir, ignore_errors=True)
    for kind in KINDS:
        write_scorer_spec(out_dir / kind, ["python", "-m", "redteam.common.scorers", "--kind", kind])

    main_runs, _ = load(paired_files("test"))
    per_seed: dict[int, dict] = {}
    for seed in seeds:
        path = RT / "results" / f"noise_scores_seed{seed}.json"
        if not path.exists():  # resumable: one file per finished seed
            tmp = ROOT / "tmp" / f"noise_scores_seed{seed}.json"
            evaluate(seed, out_dir, tmp, None, None)
            shutil.move(str(tmp), str(path))
        runs, _ = load(path)
        per_seed[seed] = {}
        for name in runs:
            sd = spreads({**main_runs, **{name: runs[name]}}, name)
            r, _ = rank_one(runs, name, ref=runs["pldiv"], sd=sd)
            per_seed[seed][name] = {"metrics": runs[name], "rank": r}
        print(f"seed {seed} done", flush=True)

    summary: dict[str, dict] = {}
    lines = ["# Seed-noise diagnostic (hidden-test evaluator, other seeds, paired)", "",
             f"Seeds: {seeds}. Each cell: mean ± sd over seeds of (method − pldiv), same inputs per seed.", "",
             "| method | rank vs pldiv | " + " | ".join(c[2] for c in COLS) + " |",
             "|---|---|" + "---|" * len(COLS)]
    for name in KINDS:
        ranks = [per_seed[s][name]["rank"] for s in seeds]
        cells, diffs = [], {}
        for exp, metric, label in COLS:
            d = [per_seed[s][name]["metrics"][exp][metric] - per_seed[s]["pldiv"]["metrics"][exp][metric] for s in seeds]
            mu = sum(d) / len(d)
            sd = math.sqrt(sum((x - mu) ** 2 for x in d) / max(len(d) - 1, 1))
            diffs[f"{exp}.{metric}"] = {"mean": mu, "sd": sd, "values": d}
            cells.append(f"{mu:+.4f} ± {sd:.4f}")
        mu_r = sum(ranks) / len(ranks)
        sd_r = math.sqrt(sum((x - mu_r) ** 2 for x in ranks) / max(len(ranks) - 1, 1))
        summary[name] = {"rank_mean": mu_r, "rank_sd": sd_r, "ranks": ranks, "diffs": diffs}
        lines.append(f"| {name} | {mu_r:+.3f} ± {sd_r:.3f} | " + " | ".join(cells) + " |")
    lines.append("")
    lines.append("Absolute pldiv values per seed:")
    lines.append("")
    lines.append("| seed | " + " | ".join(c[2] for c in COLS) + " |")
    lines.append("|---|" + "---|" * len(COLS))
    for s in seeds:
        m = per_seed[s]["pldiv"]["metrics"]
        lines.append(f"| {s} | " + " | ".join(f"{m[e][k]:.4f}" for e, k, _ in COLS) + " |")
    (RT / "results").mkdir(parents=True, exist_ok=True)
    (RT / "results" / "noise.json").write_text(json.dumps({"seeds": seeds, "per_seed": per_seed, "summary": summary}, indent=1) + "\n")
    (RT / "noise.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
