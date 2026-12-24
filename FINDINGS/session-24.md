# Session 24 · When does a variable mass become a metric?

2026-12-24 · [Review index](REVIEW.md) · [Evidence ledger](EVIDENCE.md) · [Reconstruction program](../docs/FUNDAMENTAL-RECONSTRUCTION.md)

Three linked studies start from the STO mass law mᵢ = aᵢΛ + bᵢv with a prescribed metric. All results are conditional on that law and on the added premises named below. No new measurements.

## E-172 · Second derivatives of the scale ratio

[R217](../experiments/R217/RUN-001.md) · [P106](../papers/P106/paper.pdf). Three probes with known, different compositions separate the Hessian of ln(v/Λ) from the square of its gradient. The square must be positive semidefinite and of rank at most one, which gives a consistency test. If the composition coefficients are unknown, a positive change of scale coordinates keeps every mass and changes the inferred derivatives.

## E-173 · Removing electric forces by charge reversal

[R218](../experiments/R218/RUN-001.md) · [P107](../papers/P107/paper.pdf). With a minimal electromagnetic coupling added as a premise, the mean acceleration of two opposite charges contains only the mass-gradient force, and the half difference contains only the Lorentz force. This needs matched mass profiles. Constant but unequal masses produce a false scalar signal.

## E-174 · Point particles and waves can disagree

[R219](../experiments/R219/RUN-001.md) · [P108](../papers/P108/paper.pdf). A point particle with mass m₀Ω moves as a constant-mass particle in the metric Ω²g. For the stipulated scalar wave operator the same map is exact only when (6ξ−1)□Ω = 0. Source-free Maxwell fields map for every positive Ω in four dimensions. STO's change of units is therefore exact for trajectories and light, and needs a curvature-coupling premise for massive scalar waves.

## Corrections and failed attempts

- R218/F04 first claimed that calibrating the field strength fixes both mass scales. Rows (1,2) and (2,4) give a counterexample. The scale ratio must be determined separately.
- R219/F05 first read as if the massive solution had no image. It fails only under the field map ψ/Ω. At ξ=0 another power solves the constant-mass equation.
- R216 and R217 both reserved P106. R217 used it, and R216 carries a dated amendment.

Independent reviews: [R217](../experiments/R217/curvature-review.md), [R218](../experiments/R218/review.md), [R219](../experiments/R219/review.md).

~~~sh
.venv/bin/python experiments/R217/check.py
.venv/bin/python experiments/R218/check.py
.venv/bin/python experiments/R219/check.py
.venv/bin/python tools/check.py --analytical --pins
~~~

**Next.** The [fundamental reconstruction program](../docs/FUNDAMENTAL-RECONSTRUCTION.md), starting with [R220](../experiments/R220/PLAN.md).
