# R192 · Which cubic counts fit two known thermal moments?

2026-12-23 · Chapter 23 · Coordinator and three workers. EUREKA base 6609807d5ad23c88479fd4068f1ac4c782ccdd6f. STO 27f8d868ed16cc121bd908dd641cb5859611d6a4. Visible design controls. One bounded analytical question under A03/A04/A08/A12. Review [the queue](../../docs/NEXT-FIVE.md) and [comparison method](../../docs/RESEARCH.md).

## Inputs and alternatives

[R191](../R191/RUN-001.md), [its constructive proof](../R191/construction.md) and [P099/F02](../../papers/P099/registry.json). STO proofs/correspondence.py E3 is a cycle convention. Compare P071/F03 only as an inverse ambiguity. No beat substitution.

Positive calibrated reference rates in Hz and normalized responses (1,x,x²,x³) for A,B,C,D sampled on the same prescribed timelike path for T > 0 s. The temperature ratio x = θ/θ₀ is dimensionless, continuous in [ℓ,u] with 0 < ℓ ≤ u < ∞ and fixed compatible endpoints. No heating speed limit. No unknown drift, backreaction or intermediate equilibrium law. Observe only ideal unwrapped count ratios normalized by reference rates relative to B, called X,Y,Z. Contrast a fourth response that is a known quadratic combination instead. Do not assign a waveform, take extra absolute readings or use simulations.

1. F01 reconstruct uniform proper-time moments through degree three, including centered variance and signed third moment. Audit nonpositive inputs, unit changes and V = 0.
2. F02 for fixed feasible mean μ and variance V derive sharp necessary bounds on the third moment by averaging nonnegative polynomials on the band. Identify equality cases and continuous versus atomic histories.
3. F03 independently test whether every interior value is achievable by a continuous history with fixed endpoints and exact moments. Allow several dwell values and account for ramp contributions. Treat a limiting measure separately.
4. F04 give an exact interval for the observable Z and audit the controls μ=1, V=1/8, band [1/2,3/2], unit endpoints. Test a mirrored pair and check what survives time reversal.
5. F05 compare an added independent cubic response against the positive normalized law (1+x²)/2. Separate impossible readings from recovery of a unique path. Select the next graph on finite uncertainty.

## Execution contract

One five-target batch. F01 → (F02 and F03 independently) → F04 → F05. The source worker checks meanings and substitutions. The constructive worker and coordinator derive separately. A reviewer outside the derivation challenges signs, units, branches and witnesses. Stop per target at proof, counterexample or a precise obstruction. Record failures and amendments. No simulation, fit, measurement, experimental confirmation or novelty claim. Exact symbolic tolerance zero. A new physical claim requires a separate protocol. Archive commands, versions and full output.

~~~sh
.venv/bin/python experiments/R192/check.py
.venv/bin/python experiments/B02/check.py
.venv/bin/python tools/check.py --analytical --pins
~~~
