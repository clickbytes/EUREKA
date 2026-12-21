# Session 07 · What survives calibration and a change of boundary?

21 December 2026 · [P093 paper](../papers/P093/paper.pdf) · [equation sheet](../papers/P093/final-equations.png) · [registry](../papers/P093/registry.json) · [bibliography and access](session-07-sources.md)

## The direct comparison

In one lab use a rest reading u and readings v,w at independently measured kinetic gaps 0<a<b in joules. The detector in each state may have its own stable offset and positive gain. If it responds affinely to M/(M+K), then

$$
N=ab(v-w),\qquad B=b(u-v)-a(u-w),\qquad M=N/B.
$$

Require u>v>w and B>0. M is inertia energy in J, distinct from mass in kg. Compare the same receiver before and after a separately measured net retained rest energy Q>0. For a common energy unit,

$$
\boxed{\lambda=\frac{N_2B_1-N_1B_2}{QB_1B_2}}.
$$

A result above one selects the strict homogeneous slope over the strict additive slope within P070. Below one the ordering reverses for positive slopes. Equality tests unit conversion slope, leaving the absolute energy origin open. This test assumes the same root kinetic law within each state. If the measured signal follows the full partial derivative, that derivative is 1−λ+λD, with D=M/(M+K). A stable positive affine instrument absorbs the extra constants. Using mass conversion itself to infer Q destroys the test.

## Five decisions

| ID and record | Decisive premise and consequence | Falsification attempt |
|---|---|---|
| E-076 [R140](../experiments/R140/proof.md) | Independent closed boxes and one actual rest reading give a sharp interval by intersecting the energy-ratio and reading-ratio images at each common M. | Gaps 1,3 J and readings [9,11],7,5 yield [1,3] J. Splitting the reference permits false divergence. |
| E-077 [R141](../experiments/R141/proof.md) | The slope above is independent of the two instrument calibrations. The mechanical check at fixed velocity is cΔp/(γβQ) for β≠0. | At β=4/5 and slope 2 the radiation-only solution requires a negative Q/6 in one direction. No alternative source law is supplied. |
| E-078 [R142](../experiments/R142/proof.md) | Pointwise null gradients become constant under equality of all calibrated separation balances. Replication alone leaves homogeneous functions of charges. | Two convex energies differ by −κXY/(X+Y). Even exchange at equal amounts misses the difference. |
| E-079 [R143](../experiments/R143/proof.md) | Under the process norm, strict convexity or saturation selects the root. When the homogeneous transfer law and native U hold, horizontal factor t equals observed shape κ times λ. | Every finite root record allows a later tangent. A smooth flat solution survives regularity alone. Distinct positive process shares cannot both satisfy the same moving norm when coupled to one g. |
| E-080 [R144](../experiments/R144/proof.md) | Multiplying hydrostatic balance by radius yields a pressure moment with boundary terms. Full stationary closure cancels the radiation stress via walls. | A constant pressure shift leaves the SIRA mass increment unchanged. Opposite shears produce opposite transverse momenta at identical scalar pressure. |

R143 also eliminates coordinate time from acceleration readings and from two simultaneous process counts. Monotonicity, zero powers, rate singularities and the recoverable duration for known unequal shares are explicit in the proof. Neither calculation removes time as a physical variable.

## Audit

Base 639f62d on main after PR 1. Clean checkout, 11 initialized physics labs at pins. No external writes. [Baseline including versions](../experiments/R140/baseline.txt) reproduces the incoming board exactly. Manually compared the equation sheets and registry expressions to the checks and inspected the proofs.

* P080/R127 checks light sums, curvature, a signed boost and finite rank examples. The general component-count and row-space claims need the graph and linear algebra arguments.
* P088/R135 checks the perspective Hessian, exchange derivatives and polynomial examples. Completeness of the homogeneous residual class requires the connected-fibre proof.
* P092/R139 checks inversion, signs via the symbolic derivative, rescaling, secants and the fourth-point witness. It assumes the response. None of the three scripts verifies arbitrary TeX.
* P093 pages 1–4 inspected as rendered images. F01 and F03 use the detector algebra, F02 the two monotonicity tests and attained bounds, F04 the secant and work identities, F05 the pulse counterexample. R141 needed a corrected scale fixture as recorded in its run. Graph and finite control checks do not prove physical coupling or empirical novelty.
* [First replay](../experiments/R141/audit/initial-integration.txt) skipped studies without a paper registry. [Corrected replay](../experiments/R141/audit/analytical.txt) includes them. [Board](../experiments/R141/audit/board.txt) and [both graphs](../experiments/R141/audit/graph.txt) passed. Only analytical workflows ran. All independent routes are coordinator self-checks. No external reviewer, simulation, fitting or new measurements.

[Local lab feedback](../integrations/feedback/session-07.md) · [SEED-G export](../integrations/feedback/session-07.seed-g.json) · [Five constants](../atlas/parameter-c.md)

## Next five

~~~mermaid
flowchart TD
 A["P093/F03 · identify native energy zero or prove ambiguity"] -->|calibration| E["P093/F02 · common nonlinear energy map"]
 B["P093/F05 · construct an explicit two-frame source"] -->|momentum ledger| C["P086/F05 · wall impulse from changing traction"]
 D["P088/F05 · reconstruct separation energy from potentials"] -->|net retained Q| B
 E -->|surviving slopes| B
~~~

[Proposals](../docs/NEXT-FIVE.md) are untested. The [incoming list](../docs/session-06-priorities.json) preserves all ten earlier proposals. Three returning reserve questions received a lower feasibility score for this cycle to prioritize the linked tests. Earlier [deferred work](../docs/deferred-priorities.json) remains available.
