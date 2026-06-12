# Scientist Constraints

## Data

Use the tracked procedural generators in `data/synthetic_generators.py` with the same seeds, sample counts, labels, and train/evaluation protocol used by `scripts/evaluate.sh`. Do not add external datasets, alter the target ordering of synthetic pairs, or change curvature labels.

## Evaluation

Use `scripts/evaluate.sh` unchanged for reported scores. The evaluator must read candidate artifacts from `outputs/` and write `scoring/scores.json`; it must not import candidate method internals.

## Resource Scope

Do not improve scores by increasing the benchmark sample counts, adding learned embedding models, or using supervised access to labels when producing diversity scores. The diversity score for each point cloud must be computed from that point cloud alone.

## Compliance Checklist

- [ ] Uses the provided procedural benchmark data without changing seeds, labels, or target pair order.
- [ ] Reports scores from the unmodified `scripts/evaluate.sh` pipeline.
- [ ] Computes each diversity score from the point cloud only, without fitting to evaluation labels.
- [ ] Does not add external datasets or pretrained models to improve this benchmark.
