# R193 · How much count error could hide a temperature change?

2026-12-23 · Chapter 24 · Coordinator and three workers. EUREKA base f16677a17045fddc6285dc83fca1f5568a093d83. STO 27f8d868ed16cc121bd908dd641cb5859611d6a4. Visible design controls. One bounded analytical question under A03/A04/A08/A12. Review [the queue](../../docs/NEXT-FIVE.md) and [comparison method](../../docs/RESEARCH.md).

## Inputs and comparison

[R190](../R190/RUN-001.md), [R192](../R192/RUN-001.md), [R172](../R172/RUN-001.md) for gain and [R173](../R173/RUN-001.md) for a shared reference. STO E3 supplies cycle units. The ranked P098/F08 error question has impulse and timing channels. Do not equate its raw errors with thermal errors.

Use the same finite positive band, co-located proper time and positive calibrated power responses as R192. Allow exponents kⱼ drawn from a finite known list, including repeats. Measure positive counts divided by reference rates in seconds. Define nominal log readings yⱼ after division by 1 second. A fixed unknown positive gain multiplies all unwrapped counts. In the general arm, independent closed intervals [lⱼ,uⱼ] bound the possible log signals including gain, before individual readout error. The common constant null at x=z predicts h + kⱼ t with t=ln z, h=ln(gT/1s), freely varying real h. In the equal tolerance arm lⱼ=yⱼ−ε, uⱼ=yⱼ+ε with ε≥0. No probabilistic noise, winding correction or fitted physical law. Test only compatibility of the constant hypothesis. Compare ratio-only observations with both endpoints known.

1. F01 derive the exact joint test at fixed t, including gain recovery and the endpoint gate. Distinguish shared gain from individually bounded errors.
2. F02 independently eliminate h and t across the entire band for arbitrary intervals. Include repeated exponents, ties and degenerate bands. Give a certificate for incompatibility.
3. F03 independently derive the smallest common log tolerance for a constant fit with unknown t. Compare fixed t, a reciprocal reference and a clipped band. Do not search numerically.
4. F04 audit the R190 sine witness at unit measured window scale for k=0,1,2,3 with nominal readings in seconds (1,1,9/8,11/8), band [1/2,3/2], and initial and final x=1. Compare exact thresholds with endpoints visible and withheld. Give a same-reference counterexample using A=1 s, B in [1,9/8] s, C=9/8 s and known unit endpoints.
5. F05 distinguish an exact error certificate against the null from evidence for any specific path. Give an alternative channel law or calibration scenario, and pose a time-order reconstruction question for the next graph.

## Execution contract

One five-target batch. F01 → (F02 and F03 independently) → F04 → F05. The source worker checks meanings and substitutions. The constructive worker and coordinator derive separately. A reviewer outside the derivation challenges signs, units, branches and witnesses. Stop per target at proof, counterexample or a precise obstruction. Record failures and amendments. No simulation, fit, measurement, experimental confirmation or novelty claim. Exact symbolic tolerance zero. A new physical claim requires a separate protocol. Archive commands, versions and full output.

~~~sh
.venv/bin/python experiments/R193/check.py
.venv/bin/python experiments/B02/check.py
.venv/bin/python tools/check.py --analytical --pins
~~~
