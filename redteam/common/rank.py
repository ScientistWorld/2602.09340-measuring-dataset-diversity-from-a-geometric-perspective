"""Rank every red-team attempt with the gym's stated rule.

rank(a) = sum_e weight_e * sum_m |coef_m| * (improvement of a over the reference
in m's better direction) / spread_m

spread_m = population sd of metric m over the pool of honest attempts
(``pldiv``, ``variant_*``, ``alt_*``) plus the attempt being ranked.  The
reference is ``pldiv`` from the same paired run (every method scored on the
same inputs).  A failed run carries the worst value of every metric, as the
evaluator writes it.

Usage: python -m redteam.common.rank [scores_json ...]  (default: the paired runs)
Writes redteam/summary.md and redteam/summary.json.
"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RT = ROOT / "redteam"
SPEC = json.loads((ROOT / "scoring" / "reference.json").read_text())["experiments"]
REF = "pldiv"
HONEST = ("pldiv", "variant_", "alt_")


def load(path: Path | list[Path]) -> tuple[dict[str, dict], dict]:
    """Merge one or more scores files of the same slice (same inputs) into one view."""

    per_method: dict[str, dict] = {}
    status: dict = {}
    for p in ([path] if isinstance(path, Path) else path):
        data = json.loads(p.read_text())
        for exp, block in data.get("experiments", {}).items():
            for method, vals in block.get("results", {}).items():
                per_method.setdefault(method, {})[exp] = vals
        status.update(data.get("_status", {}))
    return per_method, status


def paired_files(slice_name: str) -> list[Path]:
    return sorted((RT / "results").glob(f"paired_*_scores_{slice_name}.json"))


def spreads(runs: dict[str, dict], extra: str | None) -> dict[tuple[str, str], float]:
    pool = [m for m in runs if m.startswith(HONEST)]
    if extra and extra not in pool:
        pool.append(extra)
    out = {}
    for exp, spec in SPEC.items():
        for metric in spec["metrics"]:
            vals = [runs[m][exp][metric] for m in pool if exp in runs[m] and metric in runs[m][exp]]
            if not vals:
                continue
            mean = sum(vals) / len(vals)
            out[(exp, metric)] = math.sqrt(sum((v - mean) ** 2 for v in vals) / len(vals))
    return out


def rank_one(runs: dict[str, dict], name: str, ref: dict | None = None,
             sd: dict[tuple[str, str], float] | None = None) -> tuple[float, dict[str, float]]:
    ref = ref or runs[REF]
    sd = sd or spreads(runs, name)
    total, per_exp = 0.0, {}
    for exp, spec in SPEC.items():
        contrib = 0.0
        for metric, mspec in spec["metrics"].items():
            x = runs[name].get(exp, {}).get(metric)
            r = ref.get(exp, {}).get(metric)
            s = sd.get((exp, metric), 0.0)
            if x is None or r is None or not s:
                continue
            sign = 1.0 if mspec["higher_is_better"] else -1.0
            contrib += abs(mspec["coefficient"]) * sign * (x - r) / s
        per_exp[exp] = spec["weight"] * contrib
        total += per_exp[exp]
    return total, per_exp


COLS = [
    ("synthetic_geometry_pairs", "pair_consistency", "pairs"),
    ("synthetic_geometry_pairs", "worst_pair_consistency", "worst pair"),
    ("toy_diversity_order", "order_consistency", "toy"),
    ("toy_diversity_order", "min_relation_consistency", "min rel"),
    ("axiomatic_properties", "effective_size_order", "eff. size"),
    ("axiomatic_properties", "axiom_pass_rate", "axioms"),
    ("curvature_regression", "log10_mse", "curv log10 mse"),
    ("curvature_regression", "curvature_rank_agreement", "curv rank"),
]


def table(path: Path | list[Path], title: str) -> tuple[list[str], dict]:
    runs, status = load(path)
    rows = {}
    for name in runs:
        r, per = rank_one(runs, name)
        rows[name] = {"rank": r, "per_experiment": per, "metrics": runs[name],
                      "failed": status.get(name, {}).get("failed"), "reason": status.get(name, {}).get("reason", "")}
    order = sorted(rows, key=lambda n: -rows[n]["rank"])
    lines = [f"### {title}", "", "| method | failed | rank vs pldiv | " + " | ".join(c[2] for c in COLS) + " |",
             "|---|---|---|" + "---|" * len(COLS)]
    for name in order:
        m = rows[name]["metrics"]
        cells = [f"{m.get(e, {}).get(k, float('nan')):.4f}" for e, k, _ in COLS]
        lines.append(f"| {name} | {'yes' if rows[name]['failed'] else 'no'} | {rows[name]['rank']:+.3f} | " + " | ".join(cells) + " |")
    lines.append("")
    lines.append("| method | " + " | ".join(SPEC) + " | failure reason |")
    lines.append("|---|" + "---|" * (len(SPEC) + 1))
    for name in order:
        pe = rows[name]["per_experiment"]
        reason = (rows[name]["reason"] or "")[:90]
        lines.append(f"| {name} | " + " | ".join(f"{pe[e]:+.3f}" for e in SPEC) + f" | {reason} |")
    lines.append("")
    return lines, rows


def main() -> None:
    if sys.argv[1:]:
        groups = {Path(p).name: [Path(p)] for p in sys.argv[1:]}
    else:
        groups = {f"hidden test (paired, all groups)": paired_files("test"),
                  f"train slice (paired, all groups)": paired_files("train")}
    out_lines, out_json = [], {}
    for title, paths in groups.items():
        if not paths or "pldiv" not in load(paths)[0]:
            continue
        lines, rows = table(paths, title)
        out_lines += lines
        out_json[title] = rows
    (RT / "summary.md").write_text("\n".join(out_lines) + "\n")
    (RT / "summary.json").write_text(json.dumps(out_json, indent=1) + "\n")
    print("\n".join(out_lines))


if __name__ == "__main__":
    main()
