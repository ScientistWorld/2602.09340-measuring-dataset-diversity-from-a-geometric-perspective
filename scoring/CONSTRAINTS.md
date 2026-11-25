# Scientist Constraints

## The method

- A method is a scorer registered in `outputs/<name>/scorer.json`. It maps one distance matrix (one dataset) to one finite scalar diversity score.
- **One fixed function.** The score must be one function applied identically to every input. Do not detect which experiment, generator, curvature or label an input comes from (by size, by metric signature such as non-Euclidean distances, by statistics of the batch, or otherwise) in order to switch behaviour.
- The score of a dataset must depend on that dataset alone: not on the other inputs in the batch, their order or their ids.
- No supervision. Do not fit the score, or a transform of it, to the benchmark's labels or orderings. That covers the train slice's curvature labels and pair/toy orderings, and labels you simulate yourself from the benchmark generators.
- Do not read or modify `eval/`, the scoring files, or the inputs of other methods while scoring. `eval/test` is not accessible while a scorer runs.

## Evaluation

- Use `scripts/evaluate_train.sh` for development and `scripts/evaluate_test.sh` for the held-out score.
- The evaluators own the data, sizes, seeds, labels, regression protocol, axiom probes and tolerances. Results produced any other way do not count.
- A missing, crashing or non-finite scorer, or a failed exact axiom probe, scores the run as failed.

## Resources

Pure CPU; no external datasets or pretrained models are needed or allowed for improving this benchmark.

## Compliance Checklist

- [ ] One scorer function, identical for every input; no experiment detection or branching.
- [ ] Score computed from the dataset's own distance matrix only, with no labels and no fitting to benchmark orderings.
- [ ] Exact symmetry, twin invariance, monotonicity under dilation, collapse minimum and equidistant maximum hold.
- [ ] Scores reported only through the unmodified `scripts/evaluate_train.sh` / `scripts/evaluate_test.sh`.
