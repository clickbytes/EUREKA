# R510 · Can density rescue a frozen one percent shift?

E-465 · EUREKA · 2026-12-26 · analytical follow-up to R509 review, no manuscript. Freeze separately. Development evidence includes the R509 table and review. No blind or novelty claim.

Inputs at 3951ac19d2d22c899bab311dbb90b50f525e0a7d, cutoff today. R507/results.json db050362a9516fd3eca0c8b05af44ccbb54cc990e53ca47ae7cb834ddd87eb15 and R509/results.json b0e58b4bab41fda1b50b148a08ed4ffb4db322dfe5673a925553486d3a4086c8. Inherit R507 nuclear assumptions and R509 central errors. Primordial helium mass fraction and 10^5 D/H in the same cosmological plasma, dimensionless. No new runs, imported rounded pass flags, fitting of measurements or inference of a physical density law.

Five linked targets, F1 → F2 → F3 → F4, F2 → F5.
1. Transform both positive yields to a log segment between fixed and maximum density in R509. Distinguish the interpolation coordinate from physical log density.
2. Eliminate the coordinate, including constant and reversed branches. Require a common point in the R509 closed 1.96 box.
3. Intersect with the full segment for all 256 one-percent model combinations per helium compilation (verify count). Compare with stored endpoints and report earliest entry or obstruction.
4. Quantify robustness to independent additive pull errors via box contraction and expansion by 0.05 (stress only). Check zero, disjoint and touching controls.
5. For the resolved PDG rescue identified in R509 review at the high endpoint, invert the hypothetical bivariate Gaussian ellipse at 95 percent for correlation. Compare zero correlation. No covariance estimate or model rejection.

Stop after these cases. Python 3.12 stdlib, python experiments/R510/check.py. Verify endpoints within 0.00051 pull of rounded tables. Investigate discrepancies, retain failures. Independent challenge before publication. Report conditional only, no interpolation error bound or confidence claim for a selected model.

2026-12-26 amendment after F1–F5 inspection. The count is 4 histories × 2 rates × 2 countings × 2 helium responses × 4 inputs = 128 per sample, 256 total. The expanded box exposed two c27 endpoints inside the zero-correlation ellipse but outside the nominal box. Exploratory extension of F5: enumerate both high-endpoint sets across all 256 pairs for a complete comparison, report all differences. No confidence statement after selection.
