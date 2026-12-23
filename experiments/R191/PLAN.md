# R191 · How small can the temperature span be?

2026-12-23 · Atlas 22 · Design only · Coordinator with three workers. A04, A08 and A12. Freeze this plan in its own commit before collecting results. The controls below are visible development inputs.

## Inputs and comparison

EUREKA base d95bb8384a85ec7a195121215ffc1438e39ac633. [P099/F02, F04, F05](../../papers/P099/registry.json), [R190 run](../R190/RUN-001.md), [F03 smooth construction](../R190/smooth.md) and [source audit](../R190/sources.md). STO 27f8d868ed16cc121bd908dd641cb5859611d6a4, proofs/correspondence.py E3 for the full-cycle convention. Use [P071/F03](../../papers/P071/registry.json) only as a comparison of inverse ambiguities. No fixed-momentum beat Jacobian supplies a temperature response. Compare the [ranked queue](../../docs/NEXT-FIVE.md) before execution.

Use a continuous dimensionless local temperature ratio x = θ/θ₀ on one prescribed timelike path over known proper duration T > 0 s, θ₀ > 0 K. Known band 0 < ℓ ≤ x ≤ u < ∞ and fixed compatible endpoints x_i,x_f. No derivative limit, monotonicity restriction or intermediate equilibrium law. Fix other inputs and neglect backreaction. The ideal real counts Nⱼ = ∫₀ᵀ νⱼ dτ are unwrapped phase increments divided by 2π. Assume positive calibrated reference frequencies νⱼ₀ in Hz. Normalize each local rate by its reference value. Compare (1,x,x²) with (1,x,(1+x)/2) in A,B,C order. Under each law allow every admissible history.

Observe only X = (ν_B₀/ν_A₀)N_A/N_B and Y = (ν_B₀/ν_C₀)N_C/N_B, both exact. Do not recover extra moments from absolute counts or infer an imposed waveform. The target is the infimum of max θ − min θ in K over compatible continuous paths, plus a statement of attainment or infeasibility. Separate bounds on a proposed containing interval from conclusions about extrema actually visited.

## Five targets

F01 compares both laws. F02–F04 address the quadratic arm. F05 treats the affine arm using only the constraints it actually provides. Use [m,M] in dimensionless x units throughout.

1. **F01 · Invert the readings.** Derive which uniform proper-time moments the calibrated ratios determine under each law. Compare with B-weighted means. Test nonpositive data, zero variation and incompatible endpoints. Identify quantities that are insensitive to the ordering of events.
2. **F02 · Necessary bounds.** For a proposed subinterval [m,M] within the known band, derive the strongest necessary constraints from the first two moments, both endpoints and positivity. Distinguish an interval of zero width from a variable history. Audit any equality that would require jumps.
3. **F03 · Sufficiency.** Independently try to build a continuous or smooth history with the specified endpoints and exact moments in that subinterval. Allow more than two dwell values. Separate exact matching from an approximating sequence. If matching fails, state the remaining obstruction.
4. **F04 · Narrowest span.** Use only reviewed feasibility conditions to optimize the width over possible intervals. Include asymmetric band limits, fixed endpoint separation, a mean at an edge and the collapsed band. State when a minimizing path exists. Convert to kelvin.
5. **F05 · Comparison and next graph.** Report feasibility, infimum and attainment under the affine alternative, or identify the obstruction. Do not import a second moment from the quadratic arm. Use the R190 interactive controls with (X,Y) = (1,9/8) and (1,1), both with x_i = x_f = 1 and band [1/5,9/5]. Distinguish rejection of a law from a bound within it. Choose a next question about additional response information or finite measurement error only after adjudication.

~~~mermaid
flowchart LR
 A["P099/F02, F05"] --> B["F01 · what is observed"]
 B --> C["F02 · necessary constraints"]
 B --> D["F03 · constructive sufficiency"]
 C --> E["F04 · optimum and attainment"]
 D --> E
 E --> F["F05 · alternate law and next question"]
~~~

## Protocol

One five-target analytical batch. Source audit, constructive worker, independent hand reviewer and coordinator. Complete F02 and F03 independently. Stop each target at proof, exact counterexample or a precise obstruction. If F03 remains open label any F04 result as necessary only. No fitting, simulation, numerical quadrature, experimental or priority claim. Exact symbolic tolerance zero. Preserve failed attempts and amendments. Create the chapter check during execution and capture versions, pins and full output.

~~~sh
.venv/bin/python experiments/R191/check.py
.venv/bin/python experiments/B02/check.py
.venv/bin/python tools/check.py --analytical --pins
~~~
