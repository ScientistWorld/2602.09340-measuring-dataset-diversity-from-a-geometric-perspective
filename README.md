# Measuring Dataset Diversity from a Geometric Perspective

<!-- scope-note -->
> [!NOTE]
> **Not a full reproduction of the paper.** This environment keeps the paper's core problem at a reduced scale so it is easy to run. It measures an AI scientist's idea and how well it is carried out, not the full research loop.

| This paper | Scientist World, the framework this environment belongs to |
|:---:|:---:|
| <a href="https://arxiv.org/abs/2602.09340"><img alt="This paper on arXiv" src="https://img.shields.io/badge/arXiv-2602.09340-b31b1b?logo=arxiv&logoColor=white"></a> | <a href="https://arxiv.org/abs/2611.08478"><img alt="Scientist World on arXiv" src="https://img.shields.io/badge/arXiv-2611.08478-b31b1b?logo=arxiv&logoColor=white"></a> <a href="https://github.com/zlab-princeton/scientist_world"><img alt="Scientist World code" src="https://img.shields.io/badge/Code-Scientist_World-181717?logo=github&logoColor=white"></a> <a href="https://github.com/zlab-princeton/scientist_world_cli"><img alt="Command line code" src="https://img.shields.io/badge/Code-Command_line-181717?logo=github&logoColor=white"></a> |

| **Paper ID** | [2602.09340](https://arxiv.org/abs/2602.09340) |
|:---|:---|
| **Domain** | Dataset evaluation / topological data analysis |
| **TL;DR** | The paper proposes PLDiv, a persistence-landscape diversity score that measures dataset diversity from geometric structure. |

## Summary

The paper argues that common diversity metrics based on entropy, similarity spectra, or dispersion miss structural geometry in datasets. It introduces PLDiv, which computes persistent homology, summarizes features with persistence landscapes, and scores diversity by integrating those landscapes. The main experiments show that PLDiv ranks controlled synthetic geometries correctly and predicts curvature labels better than Vendi Score, DCScore, and MagArea. Additional text and image embedding experiments suggest the metric transfers across modalities.

## Problem

How can the structural diversity of a dataset be measured from its geometry, rather than only from entropy, feature dispersion, or pairwise similarity summaries?

## The paper's method

The paper introduces PLDiv, a reference-free data diversity metric derived from topological data analysis. It measures geometric diversity by summarizing the persistence of topological features in a dataset.

## Key results of the paper

- Synthetic geometry pairs: PLDiv ranks the intended more diverse cloud higher in all 8/8 pairs.
- Curvature regression: PLDiv reports MSE 0.039, compared with 0.052-0.229 for reported baseline variants.
- Image label-diversity correlation: PLDiv reports Pearson correlation 0.998 for both evaluated image embedding models.

## Run it

```bash
pip install sciworld
sw research 2602.09340 --mode innovate --agent claude-code
sw evaluate 2602.09340
```

## More

The full problem statement, method notes, evaluation protocol and reproduction log are in [DETAILS.md](DETAILS.md).

