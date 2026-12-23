# Session 19 · Can one calibration explain every window?

[Chapter 30](../atlas/sto.html#R199-F01) · [Three-page guide](sto-v0.3.0/findings.pdf) · [Working paper P101](../papers/P101/paper.pdf) · [E-156](EVIDENCE.md) · [R199 proof](../experiments/R199/RUN-001.md)

**Each pair of windows can admit its own calibration even when no single calibration fits all three.** For a finite collection of independent windows in the model below, every failure has a witness involving at most three windows. The bound is sharp.

## A table to try by hand

| Observed count in cycles | First | Second | Third |
|---|---:|---:|---:|
| A | 1 | 1 | 1 |
| B | 1 | 2 | 3 |
| C | 2 | 3 | 7/2 |

Try to write C = αA + βB with the same positive coefficients throughout. Windows 1 and 2 give (1,1). Windows 1 and 3 give (5/4,3/4). Windows 2 and 3 give (2,1/2). Each choice fails on the omitted window. One shared calibration would require the middle C count to be the average of its neighbors, which would be 11/4 instead of 3.

## What was assumed?

[R197](../experiments/R197/RUN-001.md) supplied the proposed responses to positive energies Λ, v and Λ + v. These laws require extra assumptions. All three species count the same events in a local proper-time window. Each has a stable positive factor ρ in Hz/J. A common positive gain can differ across windows. Divide the first two counts by their factors and substitute in the third. The common gain cancels, leaving α = ρC/ρA and β = ρC/ρB. Any positive pair with compatible true counts can be realized using independent constant energy histories.

Each unwrapped count lies in its own closed positive interval. These bounds form a product, with no constraint tying errors together. For fixed α and β, intersect the predicted sum interval with the allowed C interval. Any point in the intersection is attainable by interpolating between the two pure readings’ lower and upper limits. Each window therefore cuts out a convex region in the positive coefficient plane.

Why three? In a smallest failing collection, select a calibration for each deletion. With at least four deletions, their planar points augmented by a last coordinate 1 are linearly dependent. Split a dependence into positive and negative terms and normalize. The same point is a convex combination of two disjoint groups. For each window one group consists entirely of points that satisfy it, producing a common fit and a contradiction. See [F02–F03](../experiments/R199/RUN-001.md).

## When equality matters

Let ε be the common half-width on the natural log of each count relative to a cycle. Write q = exp(2ε). The nominal sum H = αA + βB needs C/q ≤ H ≤ qC in every column. For the three-window example, 2H₂ = H₁ + H₃ gives 6/q ≤ (11/2)q. At equality the coefficients (5q/4, 3q/4) work.

| Data and calibration | Exact compatible half-widths |
|---|---|
| Table above with stable unknown weights | ε ≥ ln(12/11)/4 |
| A = (1,1), B = (1,2), C = (2,5) with stable unknown weights | ε > ln(5/4)/4 |
| Same two windows with α = β = 1 | ε ≥ ln(5/3)/2 |
| Same two windows with a free mixed gain per window | ε ≥ 0 |

In the second row, H₂ < 2H₁ because α > 0. Equality at the limiting budget would require α = 0. The [construction](../experiments/R199/construction.md) proves sufficiency above the threshold. In the last row, the gains 1 and 5/3 absorb the discrepancy exactly. The atlas control at R199/F04 shows why the equality sign changes.

## A direct formula for the limiting budget

Page 6 of P101 gives a second calculation using only the reported ratios x = B/A and y = C/A after the original count intervals have been eliminated. Each ordered pair with increasing x gives strict bounds on K = exp(4ε). Repeated coordinates and deviations from the line joining two outer points give weak bounds.

Let U be the largest strict bound or zero if none occur. Let W be the largest weak bound including 1. Then **ε infimum = ln(max(U,W))/4**. Equality works precisely when W > U. The table above has x = (1,2,3). The outer line has middle height 11/4, so the ratio of 3 to that height is 12/11. Every strict bound is smaller than one. See [supplement cf8393f](../experiments/R199/PLAN-F03.md) and [the proof](../experiments/R199/direct-review.md) for the full expression and a tie that rejects equality.

## Scope and reproducibility

These are exact examples with visible inputs. They provide no experimental evidence for the proposed clock responses. The comparison uses [STO at 27f8d86](../experiments/R199/sources.md), full commit 27f8d868ed16cc121bd908dd641cb5859611d6a4, and EUREKA baseline 64332c6897b6a259f5c44f9e35a42936bd876edd. [Plan ac57612](../experiments/R199/PLAN.md) preceded execution. The three-window control and a tighter interval control were added during review.

The original interval [5,6] permits the corner (1,5,6). The corrected illustration uses [5,11/2] and admits (2,3,5) while excluding all four pure corners. The original control remains in the replay. [Independent review](../experiments/R199/review.md) · [Commands and output](../experiments/R199/verification.txt) · [Atlas checks](../experiments/R199/atlas-check.md)

~~~sh
.venv/bin/python experiments/R199/check.py
.venv/bin/python experiments/B02/check.py
.venv/bin/python tools/check.py --analytical --pins
~~~

## Where the test stops

Suppose the third window combines the first two disjoint windows. The rows (1,1,1), (1,2,3), (2,3,4) satisfy C = A + B. Yet the union ratio B/A would have to be a weighted average of 1 and 2 with positive weights. The value 3 rules that out. [R200](../experiments/R200/PLAN.md) asks how to enforce shared exposures with uncertain readings.
