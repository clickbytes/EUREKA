# Session 21 · Two windows and their union

[Chapter 31](../atlas/sto.html#R200-F01) · [P102](../papers/P102/paper.pdf) · [Report](sto-v0.4.0/findings.pdf) · [Exact proof](../experiments/R200/RUN-001.md) · [E-167](EVIDENCE.md)

**A common positive calibration can be tested exactly even when two observations share a measured union.** The new constraint is an ordered ratio intersection, not simply consistency of three independent columns.

## Physical assumptions and exact counts

Three proposed clocks respond to positive energies Λ, v and Λ+v under one stable positive response factor per species. The first two windows are disjoint events in proper time and the third covers precisely their union. A positive dimensionless readout gain can differ by window, acting on all three counts in that window. After eliminating the actions the true unwrapped counts must satisfy

    C_j = α A_j + β B_j,       N_3 = r_1 N_1 + r_2 N_2,
    α, β, r_1, r_2 > 0,       N_j = (A_j, B_j, C_j).

Dividing by A gives x=B/A and y=C/A. All points lie on y=α+βx. The union x must be strictly between the two constituent x values, or all three (x,y) must coincide. These conditions suffice. The proof constructs positive gains, action integrals and constant energy histories over two positive proper durations. It does not identify their absolute calibration or duration.

## New results under bounded count errors

For each positive box, eliminate the shared denominator A. The exact ratio image is the six-sided domain

    B⁻/A⁺ ≤ x ≤ B⁺/A⁻,
    C⁻/A⁺ ≤ y ≤ C⁺/A⁻,
    (C⁻/B⁺)x ≤ y ≤ (C⁺/B⁻)x.

A common line cuts out one interval of x per column. Exact compatibility requires a joint ordered choice from those three intervals. All cross-interval comparisons reduce to affine constraints on α and β after cancellation. Thus two strict-order branches and one common-point branch form a finite linear feasibility test. [F03–F04](../experiments/R200/RUN-001.md).

For common natural-log half-width ε, put q=exp(2ε). The nominal ratio bands have factors 1/q to q. If the nominal pure ratios already bracket the union strictly or all coincide, the P101 independent-window threshold transfers directly because its symmetric count correction preserves B/A. Otherwise a limiting fit lies on a zero-coefficient or adjacent-tie boundary. On either order the four boundary branches use logarithms of C/A and C/B at seven graph nodes. Each arc contributes ln d+k ln q with k=0 or 1. Its cycle imposes q≥(∏d)^(-1/∑k) when ∑k>0. Find each branch threshold by the maximum over simple cycles and take the minimum across the eight boundary branches. Equality is allowed exactly when the fully tied graph attains that threshold. The [independent derivation](../experiments/R200/review.md) and [threshold review](../experiments/R200/threshold-review.md) establish the construction and contact rule.

## Exact controls

| Counts in constituent columns | Union column | Compatible half-width |
|---|---|---|
| (1,1,2), (1,2,3) | (1,3,4) | ε > ln(3/2)/4 |
| (1,1,2), (1,3,7/2) | (1,2,3) | ε ≥ ln(12/11)/4 |
| (1,1,2), (1,1,2) | (1,4,5) | ε ≥ ln(4)/4 |
| (1,1,3), (1,2,1) | (1,8,1) | ε > ln(12)/6 |

The last example has a stronger obstruction than independent calibration and pure ratio order tested separately. For q<√8 only order first, union, second is possible. It requires 3/q≤y_union≤(2q)(q/8), hence q³≥12. The graph cycle has three box arcs. At q=9/4 both separate tests pass, yet q³<12 and the shared-exposure fit is excluded. At q=∛12 a weak fit with zero slope and a tied end exists. The fully common ratio point remains impossible, so equality fails.

Equal known column gains produce the separate linear count-sum system in [F05](../experiments/R200/F01-F05.md). For exact constituents (1,1,2),(1,2,3) and a union four times their sum, arbitrary gains fit at zero, while equal gains require ε≥ln2.

## Evidence and scope

Plan 1f25e00 preceded execution at 5b0cd9712051de03a7d83067d850e2f39c451477. STO comparison 27f8d868ed16cc121bd908dd641cb5859611d6a4. [Source audit](../experiments/R200/sources.md) · [Joint-code review](../experiments/R200/joint-review.md) · [Exact controls](../experiments/R200/check.py) · [Pinned replay](../experiments/R200/verification.txt). The interval implementation was corrected after independent review found structurally unequal but algebraically identical roots could evade a strict contact test. The regression remains recorded. The proof applies to the stipulated responses and ideal count boxes. No observations, fit, simulation or novelty claim.

The next analytical question concerns partially overlapping windows with a measured intersection. [R212 plan](../experiments/R212/PLAN.md).
