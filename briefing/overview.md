# Overview

- **Paper ID:** 2602.09340
- **Title:** Measuring Dataset Diversity from a Geometric Perspective
- **Domain:** Dataset evaluation / topological data analysis
- **TL;DR:** The paper proposes PLDiv, a persistence-landscape diversity score that measures dataset diversity from geometric structure.

## Short Summary

The paper argues that common diversity metrics based on entropy, similarity spectra, or dispersion miss structural geometry in datasets. It introduces PLDiv, which computes persistent homology, summarizes features with persistence landscapes, and scores diversity by integrating those landscapes. The main experiments show that PLDiv ranks controlled synthetic geometries correctly and predicts curvature labels better than Vendi Score, DCScore, and MagArea. Additional text and image embedding experiments suggest the metric transfers across modalities.

## Key Results (paper)

- Synthetic geometry pairs: PLDiv ranks the intended more diverse cloud higher in all 8/8 pairs (Vendi and MagArea 7/8, DCScore 3/8).
- Curvature regression: PLDiv reports MSE 0.039, compared with 0.052-0.229 for reported baseline variants.
- Image label-diversity correlation: PLDiv reports Pearson correlation 0.998 for both evaluated image embedding models.

## This gym

Each method is a scorer that maps a distance matrix to one number. The evaluators generate every input (synthetic pairs, toy sets, axiom probes, long-tailed clouds, curvature disks) and compute every metric themselves (see `briefing/evaluation.md`). `HARDENING.md` documents how the test was checked against shortcuts and for headroom.
