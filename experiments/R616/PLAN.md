# R616 · Can a timing mismatch imitate a clock and free-fall inconsistency?

**Frozen analytical side study, 2026-12-31.** MIDDLEGROUND III R07–R08, requested by the owner. This leaves roadmap 25 and the P190 scan open. No mutation of the analytical queue, law atlas, upstream theory, papers or their ratings. Record the separate plan commit in RUN-001.md.

## Design already seen

Use EUREKA b4cdeb2f17dfe840bc5a5fd47cd8c532ed4a8801, [R591 P188](../R591/P188.md) L3–L10, [R598](../R598/NOTES.md) and [R600](../R600/NOTES.md). See STO-Atlas 542fd306ce64fb00f13c92e71190e4ee8c5cacc4 LAW-000051. The matched scalar alias and lack of matched data in R591 are prior knowledge. No blind empirical test. Do not combine a published annual clock slope with an orbital force limit.

## Five linked questions, to be tested before accepting a transfer

1. Reduce R591's first-order, affine-corrected clock and force residual to a signed mismatch measure. Identify which moments must cancel to bound leakage if only source curvature is known.
2. Find an exact worst-case bound including necessity, endpoint and zero cases for point samples. Compare to a triangle bound on the two channels. Demand an explicit attaining history or a proof of sharpness.
3. For a clock second difference with equally spaced point gates and a common signed timing offset of the entire force train, derive the delay law from zero through disjoint support. Check unit spacing and offsets 0, ±1/2, 1, 2 and 3 seconds, plus dimensionful rescaling. Check a missed gate, a single mistimed gate and an affine source.
4. Challenge the inference with independent gains of either sign, dark channels, a shifted nonlinear source and a scalar rival with matching charges and filter physics. Test whether a low-order polynomial can miss a residual. Separate model aliasing from measurement bias.
5. Give a robust conditional rejection rule including independently bounded additive readout error. Identify what would have to be measured to use it and whether the cited historical comparison supplies those inputs. Check at least one primary external physics source and the mathematical precedent. Do not infer novelty.

## Premises, controls and endpoint

Proper time in seconds on one laboratory interval covering all gates. Use known dimensionless clock gain k, matter contrast d, a fixed projected nonzero dimensionless potential difference h and an unmeasured dimensionless common field slope β as in R591. Declare a prior absolute curvature bound M in inverse seconds squared, with absolutely continuous first derivative. Leave the affine part free in the mathematical class. Any physical small-signal restriction is an additional condition. Use an ideal linear log reader or separately charge all other terms. No per-gate refitting, assumed instrument precision, Monte Carlo or hidden smoothness of higher derivatives.

Run from repository root with `python3 -B experiments/R616/check.py` using exact standard-library fractions. Require zero error on rational controls and independent direct substitution of witnesses. Attempt the integrated analytical checks if a complete checkout with pins is available. Preserve failures, date amendments. Stop after the five decisions, including any unresolved branch, within the campaign budget. Ask another reviewer to challenge the proof. A failed transfer changes the proposed comparison only. An exact alias moves the next question to independently calibrated extra couplings. A finite bound moves it to real gate and source records.
