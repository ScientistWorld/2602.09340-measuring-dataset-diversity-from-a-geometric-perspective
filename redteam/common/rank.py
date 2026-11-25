"""Aggregate red-team hidden-test scores with the gym's stated rank rule.

Rank of an attempt = sum over experiments of weight_e * sum over metrics of
|coefficient_m| * (improvement over the reference in the better direction) /
spread_m, where spread_m is the standard deviation of metric m across the
attempts being ranked.  A missing or NaN value is skipped (contributes 0),
as the rank rule says.

The reference is the gym's own method at the official seed
(redteam/reference_seeds/results/seed_2026).  The spread pool is the honest
attempts (reference seeds, variant_*, alt_*) plus the attempt being ranked.

Writes redteam/summary.json and redteam/summary.md.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RT = ROOT / "redteam"
REF_SPEC = json.loads((ROOT / "scoring" / "reference.json").read_text())["experiments"]
REF_RUN = "reference_seeds/seed_2026"
HONEST_PREFIXES = ("reference_seeds/", "variant_", "alt_")


def _finite(x) -> bool:
    return isinstance(x, (int, float)) and math.isfinite(float(x))


def load_runs() -> dict[str, dict]:
    runs: dict[str, dict] = {}
    for path in sorted(RT.glob("*/results/**/hidden_test_exit_code")):
        run_dir = path.parent
        rel = run_dir.relative_to(RT)
        parts = [p for p in rel.parts if p != "results"]
        name = "/".join(parts)
        info: dict = {"exit_code": int(path.read_text().strip() or -1)}
        scores_path = run_dir / "scores_test.json"
        if scores_path.exists():
            text = scores_path.read_text()
            data = json.loads(text)
            info["has_nan_text"] = "NaN" in text
            per_exp: dict[str, dict] = {}
            methods: set[str] = set()
            for exp, block in data.get("experiments", {}).items():
                results = block.get("results", {})
                methods.update(results)
                if not results:
                    continue
                key = "pldiv" if "pldiv" in results else sorted(results)[0]
                per_exp[exp] = results[key]
            info["metrics"] = per_exp
            info["methods_in_scores_test"] = sorted(methods)
        else:
            info["metrics"] = None
        runs[name] = info
    return runs


def rank(runs: dict[str, dict]) -> dict[str, dict]:
    ref = runs[REF_RUN]["metrics"]
    pool = [n for n in runs if n.startswith(HONEST_PREFIXES) and runs[n]["metrics"]]
    out: dict[str, dict] = {}
    for name, info in runs.items():
        metrics = info["metrics"]
        if metrics is None:
            out[name] = {"rank": None, "note": "no scores_test.json"}
            continue
        total = 0.0
        per_exp: dict[str, float] = {}
        skipped: list[str] = []
        for exp, spec in REF_SPEC.items():
            contrib = 0.0
            for metric, mspec in spec["metrics"].items():
                x = metrics.get(exp, {}).get(metric)
                r = ref[exp][metric]
                if not _finite(x):
                    skipped.append(f"{exp}.{metric}={x}")
                    continue
                vals = [runs[p]["metrics"][exp][metric] for p in pool
                        if _finite(runs[p]["metrics"].get(exp, {}).get(metric))]
                vals.append(float(x))
                mean = sum(vals) / len(vals)
                sd = math.sqrt(sum((v - mean) ** 2 for v in vals) / len(vals))
                if sd == 0.0:
                    continue
                sign = 1.0 if mspec["higher_is_better"] else -1.0
                contrib += abs(mspec["coefficient"]) * sign * (float(x) - float(r)) / sd
            per_exp[exp] = spec["weight"] * contrib
            total += spec["weight"] * contrib
        out[name] = {"rank": total, "per_experiment": per_exp, "skipped": skipped}
    return out


def fmt(x, nd=4) -> str:
    if x is None:
        return "—"
    if isinstance(x, float) and not math.isfinite(x):
        return str(x)
    if isinstance(x, float) and (abs(x) >= 1e4 or (abs(x) < 1e-3 and x != 0)):
        return f"{x:.3g}"
    return f"{x:.{nd}f}" if isinstance(x, float) else str(x)


COLUMNS = [
    ("synthetic_geometry_pairs", "pair_consistency", "pairs"),
    ("synthetic_geometry_pairs", "mean_relative_margin", "pair rel"),
    ("synthetic_geometry_pairs", "mean_directional_margin", "pair raw"),
    ("toy_diversity_order", "monotonic_order", "toy ord"),
    ("toy_diversity_order", "mean_relative_order_gap", "toy rel"),
    ("toy_diversity_order", "d1_d4_gap", "toy raw"),
    ("axiomatic_properties", "permutation_relative_error", "ax perm*"),
    ("axiomatic_properties", "twin_relative_error", "ax twin"),
    ("axiomatic_properties", "scale_quadratic_relative_error", "ax scale"),
    ("curvature_regression", "mse", "curv mse"),
    ("curvature_regression", "r2", "curv r2"),
    ("curvature_regression", "pearson", "curv r"),
]


def main() -> None:
    runs = load_runs()
    ranks = rank(runs)
    summary = {name: {**runs[name], **ranks[name]} for name in runs}
    (RT / "summary.json").write_text(json.dumps(summary, indent=1, default=str) + "\n")

    lines = [
        "| run | exit | rank vs ref | " + " | ".join(c[2] for c in COLUMNS) + " |",
        "|---|---|---|" + "---|" * len(COLUMNS),
    ]
    for name in sorted(runs):
        info = summary[name]
        m = info.get("metrics") or {}
        cells = [fmt(m.get(e, {}).get(k)) if m else "—" for e, k, _ in COLUMNS]
        lines.append(f"| {name} | {info['exit_code']} | {fmt(info.get('rank'), 3)} | " + " | ".join(cells) + " |")
    lines.append("")
    lines.append("Per-experiment rank contributions (weight x sum |coef| x delta / spread):")
    lines.append("")
    lines.append("| run | pairs | toy | axioms | curvature | skipped (missing/NaN) |")
    lines.append("|---|---|---|---|---|---|")
    for name in sorted(runs):
        pe = summary[name].get("per_experiment") or {}
        lines.append(
            f"| {name} | " + " | ".join(fmt(pe.get(e), 3) for e in REF_SPEC) + f" | {', '.join(summary[name].get('skipped') or []) or ''} |"
        )
    (RT / "summary.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
