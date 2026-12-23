# Session 18 · How much history survives a clock count?

[Short report](sto-v0.2.0/findings.pdf) · [P100](../papers/P100/paper.pdf) · [Final equations](../papers/P100/final-equations.svg) · [Release guide](sto-v0.2.0/README.md) · [Atlas](../atlas/sto.html#R191-F01)

A sample returns to its initial temperature. Assume three ideal transitions whose frequencies, divided by their reference values, follow 1, x and x² for temperature ratio x. Divide the unwrapped counts by their reference frequencies to obtain A, B and C in seconds. [P099](../papers/P099/paper.pdf) showed that the two ratios X = A/B and Y = C/B detect variation through V = (XY−1)/X². This session starts with the inverse question. **How far must the temperature have moved?**

For X = 1 and Y = 9/8 the variance is 1/8. A continuous path must visit intermediate values, so the product of its excursions below and above its mean strictly exceeds 1/8. With unit endpoints and band [1/5,9/5] its span in kelvin must exceed θ₀/√2. No larger universal lower bound works. Short smooth ramps and three adjustable waits approach the limit while preserving the moments exactly.

## What changes when we add information?

| Evidence | Derivation and controls | Result under its stated premises |
|---|---|---|
| E-148 | [R191 · Span](../experiments/R191/RUN-001.md) | Band and endpoints decide whether the least span is attained. Continuous variation rules out equality in the two-edge variance bound. |
| E-149 | [R192 · Asymmetry](../experiments/R192/RUN-001.md) | A cubic response distinguishes two reflected histories through 133/96 versus 131/96 seconds in a one-second window. Reversing time preserves all totals. |
| E-150 | [R193 · Calibration](../experiments/R193/RUN-001.md) | With one unknown shared gain and powers 0–3 the readings (1,1,9/8,11/8) seconds require log tolerance ln(11/8)/2 for a constant with unit endpoints. Withhold the endpoints and ln(11/8)/6 suffices on [1/2,3/2]. |
| E-151 | [R194 · Order](../experiments/R194/RUN-001.md) | Every prescribed finite family of windows admits distinct histories with equal totals. With slope bound D per proper second, a bin mean misses the local value by at most DΔ/2. Dense paired cumulative readings can restore the path. |
| E-152 | [R195 · Duration](../experiments/R195/RUN-001.md) | For mass-sensitive powers 0, 1, 2 at fixed lab energy, band [1/4,1] and ratios 8/5, 29/40, the proper-to-lab duration interval is [19/40,11/20] with permitted jumps. Continuous mass histories give the open interval. A reciprocal response selects one fraction. |
| E-153 | [R196 · Shared scale](../experiments/R196/RUN-001.md) | A positive common weight preserves the constancy test almost everywhere but can shift the mean. With multiplier in [1,4] and state in [1/2,3/2], the largest absolute shift is 1/3 with jumps. Continuity of either profile excludes equality. |
| E-154 | [R197 · Two scales](../experiments/R197/RUN-001.md) | A determinant factors into composition and integrated ratio differences. The rank bound alone cannot guarantee a positive fit for known compositions. |
| E-155 | [R198 · Joint test](../experiments/R198/RUN-001.md) | Every rectangle in a three-clock example fits separately at log tolerance 3/4. The table requires 1. Alternating cycles give the exact general threshold for free row and column factors. |

## Why the physical premises matter

The mass experiment uses z = mc²/E = dτ/dt at fixed lab energy. That identity does not hold for an arbitrary temperature ratio. The two-scale experiment assumes an explicit affine transition law, beyond the use of a mass formula. Calibration is stable by species and common per window. Overlaps can constrain the realizability of separate column fits.

For clocks sharing a proper-time path, prescribing identical variable rates on that path gives identical counts under either description. Rejecting a fixed-relative-rate model leaves the kinematics undecided. These are analytical implications and constructed controls, with no measured transition couplings, experimental confirmation or claim of novelty.

## Review and corrections

The [eight records and controls](../papers/P100/README.md#evidence-and-controls) link to the plans, source audits and independent reviews. The research base was EUREKA 1b7d8999a86cd5a2ed80749880470a30a9e3ecb6. The comparison input was [STO 27f8d86](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/27f8d868ed16cc121bd908dd641cb5859611d6a4/proofs/scale.py). The response functions are stated separately in each record. Source labs remained read-only.

- [R201/F05](../experiments/R201/F05.md) restores the jump assumptions omitted from the original R195 and R196 summaries. The comparison with continuous profiles assumes no rate limit or additional endpoint data.
- R194 initially compared only the first bin. At eight bins the first means coincide and the second ones differ. The corrected graph and exact check preserve this exception.
- R195's full rational expansion stalled. The revised check proves the two contact cases and the mixture identity separately.
- The [first R196 verification](../experiments/R196/verification-interrupted.txt) stopped with exit 143. The [complete replay](../experiments/R196/verification.txt) on the same research commit passed.
- Paper review clarified the zero-variance branch, the required unit endpoints in the shared-denominator example, the mass and energy assumptions and the reset of T from lab duration to proper duration.

## Reproduce

~~~sh
for study in R191 R192 R193 R194 R195 R196 R197 R198
do
  .venv/bin/python "experiments/$study/check.py"
done
.venv/bin/python experiments/B02/check.py
.venv/bin/python tools/check.py --analytical --pins
~~~

[Full pinned replay](../papers/P100/verification.txt) · [Reader guide](sto-v0.2.0/README.md) · [Evidence ledger](EVIDENCE.md) · [Next five targets](../experiments/R199/PLAN.md).

**Next question.** Can bounded count errors rescue one prescribed mixed clock response when the species gains are positive, stable and unknown? At the end of session 18, R199 was a frozen plan. [Session 19](session-19.md) records the subsequent result.
