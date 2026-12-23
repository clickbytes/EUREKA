# R188 · Independent hand checks · 2026-12-23

[Plan](PLAN.md) 5823371. [R187](../R187/review.md) supplies the angular construction. Both bodies start at rest in one laboratory. Write r = |m|, h = 1−r², l = max(0,μ), A = D(2V−D) and B = Q(2U+Q). A,B are in J².

## F01 · Signs and boundary

After complete exchange the scaled momenta are −Wm and +Wm. The two positive-energy shells give

    (V−D)² = (V−W)²−W²r²,     (U+Q)² = (U+W)²−W²r².
    A = 2VW−hW²,               B = 2UW+hW².

The packet norm cancels in A+B = 2(U+V)W. The donor needs V−W > Wr, equivalently W < V/(1+r), not just a nonnegative squared mass. The total four-momentum remains (U+V,0) in energy units. The sum of the two rest energies alone can fall without reducing that invariant.

## F02 · Donor inverse

On the physical interval V−hW > 0, so A increases strictly with W. Its positive physical root is

    W = A/[V+√(V²−hA)].

The radicand is (V−D)²+r²A > 0. For h > 0 the other quadratic root exceeds V. At W = V/(1+r) the expression for A reaches V², so 0 < A < V² gives strict donor admissibility. At fixed D, ∂W/∂r = −rW²/(V−hW). The maximum unrestricted W is D at r = 0 and the minimum is A/(2V) at r = 1. Every r in [l,1] occurs using equal rays with axial cosine r and opposite transverse directions. At r = 1 use one ray. The cap μ = 1 leaves only this endpoint.

## F03 · Receiver and deficit

At fixed A the receiver invariant B = 2(U+V)W−A increases with W. Thus Q ranges from √(U²+UA/V)−U to √(U²+2(U+V)W(l)−A)−U, including both endpoints. For numerical cancellation-free algebra one can write Q = B/(U+√(U²+B)). Efficiency is this expression divided by D. The two recoils independently give

    D−Q = r²W² [1/(2V−W−D) + 1/(2U+W+Q)].

The denominators are final lab energy plus rest energy for each object. Both are positive. Hence 0 < Q ≤ W ≤ D and unit efficiency for positive transfer requires r = 0, feasible exactly when μ ≤ 0. At r = 1 the packet norm vanishes but the recoil deficit does not.

## F04 · Receiver inverse and open endpoint

For Q > 0, W_Q(r) = B/[U+√(U²+hB)] increases strictly in r, with derivative rW²/(U+hW). Substitution into A = 2(U+V)W_Q−B then gives the strictly increasing donor loss

    D_Q(r) = A/[V+√(V²−A)].

Use only admissible r. At W = V/(1+r), B reaches V(2U+V−Vr)/(1+r). Because the receiver B is increasing in W, the exact condition is

    l ≤ r ≤ 1,      r < r* = [V(2U+V)−B]/(V²+B).

If r* ≤ l there is no solution, including equality. If r* > 1, equivalently B < UV, the donor interval is [D_Q(l),D_Q(1)]. If l < r* ≤ 1 it is [D_Q(l),V). The limit D → V is excluded even at r* = 1. For a prescribed pair (D,Q), compute W = (A+B)/[2(U+V)] and r² = 1−(B−2UW)/W². Require l² ≤ r² ≤ 1, W > 0 and V−W > Wr with r the nonnegative root. This reconstructs both shells on the specified branch. Zero Q requires zero transfer and falls outside the plan.

**Sharp strictness check.** With V = 5, U = 4 and Q = 2 in joules, B = 20 = UV and r* = 1. The single-ray solution would have W = 5/2 and residual energy equal to momentum magnitude in energy units. Its donor rest energy is zero. At μ ≤ 0 the allowed losses are [2,5) J, while μ = 1 gives none. A positive donor remnant cannot be recovered by choosing the other square-root sign.

## F05 · Small exchange and finite control

At fixed U,V,r take D → 0 from above. Expanding D−W and W−Q separately via the recoil denominators gives

    W = D − r²D²/(2V) + O(D³),
    Q = D − (r²D²/2)(1/V+1/U) + O(D³).

The implicit constants carry inverse energy squared. At r = 0 all corrections vanish exactly. With V = 5, U = 4, D = 1 in joules, A = 9 and the forward ray gives W = 9/10, B = 36/5 and Q = √(116/5)−4. The donor check is (41/10)²−(9/10)² = 16. The receiver check is (49/10)²−(9/10)² = 116/5. A balanced pair instead gives W = Q = 1 when μ ≤ 0. The total laboratory energy stays 9 J in either preparation.

Boosting a given exchange preserves V,U,D,Q but changes the packet energy and angular description. The initial-rest formulas apply in the original common rest frame. Imposing the same numerical cap in a new laboratory without transforming the rays can select different exchanges. No routing efficiency or heat partition follows from the invariant calculation.
