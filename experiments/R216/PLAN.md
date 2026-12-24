# R216 · How much relative calibration distinguishes two sharing patterns?

Proposed 2026-12-24, EUREKA coordinator and independent reviewers. Reserve P106 and chapter 35 only after review. Record the frozen plan hash and environment in the execution log. [P105](../../papers/P105/paper.tex) and [R214](../R214/RUN-001.md) at 8e1e664 supply both models, including the examples below. [R200](../R200/sources.md) records the source comparison against STO 27f8d868ed16cc121bd908dd641cb5859611d6a4. Inputs visible before execution. No external data or simulations.

## System and decision

Observe three gated windows and the union on one proper-time history. Use the same strictly positive exclusive pieces and either all three pairs alone or a single triple overlap. Every piece has two positive finite actions in J s. Stable species factors in Hz/J give cycles. The third response obeys C=αA+βB with fixed positive dimensionless coefficients. Check this relation for each column before testing the pattern. All readings here are exact.

A dimensionless gain multiplies the whole integrated column. Bound each local gain relative to the union gain by [1/t,t], t≥1. Equivalently use its reciprocal on the same interval. One choice must fit both channels. In a separate comparison, bound all four gains independently about one common reference. Ratios then share a denominator. Do not mix these two error models or infer a duration, instantaneous rate or empirical clock law.

## Five linked targets

1. F01. Express the two normalized share vectors in terms of three reciprocal relative gains. Recover corrected actions, gains and every measured column from a feasible point.
2. F02. Eliminate the gains or give an exact decision procedure for both arms at fixed rational t. Distinguish closed calibration bounds from strictly positive pieces. A feasible closure with a forced zero piece fails.
3. F03. Take A_U=1, B=A, C=A+B and local A=(1/10,4/5,4/5). Determine the infimum t admitting the common arm and whether it is attained. Reverse the challenge with A=(4/5,4/5,4/5) and the pair arm. Give certificates below, at and above each finite transition.
4. F04. Derive a general threshold method for unequal positive B/A. Test t=1, tied ratios, exchange of channels, permutations and the unrestricted limit. Include the R214 u=5/2 obstruction for the pair arm, even under arbitrarily large finite gain freedom.
5. F05. Compare the shared-reference model with the independent relative intervals. Give a separating example or a proof of equivalence. Retain the common scale explicitly. Document any residual ambiguity.

## Tests and stopping rule

Thirty minutes. Use exact rational inequalities with no rounding tolerance. For each of the two witnesses, check both arms and both error models at t=1 and at least three additional rational settings bracketing any finite threshold. Require a second derivation or a direct independent feasibility test on the underlying positive pieces. Record disagreements, singular cases and missing controls. If elimination stalls, publish only the verified decision procedure or an explicit obstruction. A failed control prevents promotion of the affected statement.

Create experiments/R216/check.py during execution. Run it with .venv/bin/python and log versions and complete output. Replay experiments/R214/check.py, experiments/B02/check.py and tools/check.py --analytical --pins with the same interpreter. Classify each reviewed result CONDITIONAL, REFUTED or NEEDS_REVIEW. Keep dated amendments here and evidence in a separate run log.

## Amendment · 2026-12-24

The reserved number P106 was used by R217. Allocate the next free paper number when R216 is reviewed. The questions, tests and stopping rule are unchanged. The owner placed the [reconstruction program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) ahead of this run.
