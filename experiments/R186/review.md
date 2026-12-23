# R186 · Independent hand checks · 2026-12-23

[Plan](PLAN.md) d706671. [STO moving calorimeter](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/docs/moving-calorimeter.md) at 27f8d868ed16cc121bd908dd641cb5859611d6a4 supplies the transfer comparison. Use energy units for momentum multiplied by c. All directions are in the laboratory.

## F01 · Packet norm

The final energy and scaled momentum are E+W and Pẑ+Wm. Their invariant gives

    D = Q(2U+Q) = 2W(E−Pt) + W²(1−|m|²).

Each term is in J². Since E>P and |m| ≤ 1, W > 0 gives D > 0 and the positive final mass branch Q = √(U²+D)−U > 0. For a transverse single ray versus two equal opposing transverse rays, t = 0 for both and D increases by W² for the pair. Both controls require μ ≤ 0. A single forward ray gives 2W(E−P), a backward ray 2W(E+P) only if μ = −1. A null packet requires all positive-weight rays aligned.

## F02–F03 · Geometry and extrema

Necessity of |m| ≤ 1 and t ≥ μ follows by convexity. At fixed t, let h = √(1−t²). The rays tẑ ± h e, with e a transverse unit vector along the desired transverse mean, generate every transverse magnitude r ≤ h by weights (1±r/h)/2. At h = 0 use the sole axial direction. Opposing transverse components need not be antipodal full rays.

The minimum D is 2W(E−P), attained by the forward ray. When P = 0 every single direction minimizes. The largest D minimizes the final momentum magnitude. Set the transverse mean to zero, then choose t = max(μ,−P/W). The remaining magnitude is max(P+μW,0), giving

    D_max = (E+W)²−U²−max(P+μW,0)².

If P+μW > 0, equal beams at t = μ give D_max = 2(E−Pμ)W + (1−μ²)W². Otherwise the receiver can stop by using t = −P/W. The line segment between the optimal mean and ẑ is attainable, and its final axial momentum increases continuously from the minimum to P+W. This realizes every gain in between. In particular with μ = −1 a head-on ray maximizes only until W = P. For W > P it overshoots rest.

## F04 · Inverse bounds

Both envelopes increase strictly. For prescribed Q > 0, compute D = Q(2U+Q), B = E−Pμ > 0 and C = 1−μ² ≥ 0. The upper endpoint is W_hi = D/[2(E−P)]. For the lower endpoint use

    W_edge = D/[B + √(B²+CD)],       W_stop = U+Q−E.

The rationalized edge root works also at C = 0. Use W_stop only when positive and P+μW_stop ≤ 0. Otherwise use W_edge. For μ < 0 and P > 0 the transition occurs at W* = −P/μ, Q* = E+W*−U. At the join both D_max expressions agree along with slopes 2(E+W*) because the residual momentum vanishes. The inverse has no sign ambiguity. Every W in the closed interval works by the preceding construction.

For μ = 1 there is only one ray and the endpoints coincide. For μ = −1 the lower bound is D/[2(E+P)] up to the join, then W_stop. For P = 0 one has E = U. If μ ≤ 0 the minimum cost is Q via zero mean, otherwise the edge formula applies. For μ = 0 and P = 0 both expressions agree. Q = 0 requires W = 0, excluded under the strict plan. No mean need be defined for a vanishing packet.

## F05 · Distinct preparations

Fixed vector momentum requires m = 0 and μ ≤ 0. Then W_P = √(E²+D)−E. Matched velocity requires m = (P/E)ẑ and μ ≤ P/E, giving W_V = EQ/U. The corresponding cap-feasible two-ray realization need not be the source's specific pair of longitudinal rays. Head-on requires μ = −1 and costs W_H = D/[2(E+P)]. W_P ≤ Q ≤ W_V. The head-on cost is not always below W_P. For D > 0, W_H ≤ W_P exactly when √(E²+D) ≤ E+2P.

Take U = 4, P = 3, E = 5, Q = 1 in joules. Then D = 9 and the unrestricted W interval is [9/16,9/4] J. The head-on, fixed-momentum and matched-velocity costs are 9/16, √34−5 and 5/4 J. At μ = 0 the lower endpoint becomes √34−5, at μ = 3/5 it becomes 5/4, and at μ = 1 it reaches 9/4. The matched pair has final energy 25/4 and scaled momentum 15/4, whose squared difference is 25 J². The unrestricted stopping switch is Q* = 4 J, W* = 3 J. For Q = 6 J the stopping cost is 5 J and the single backward pulse costs 21/4 J. At W = 1 J, the transverse ray and balanced pair give D = 10 and 11 J² respectively.

If a comoving battery inside the apparatus loses exactly the received four-momentum, there is no external gain for the combined boundary. Neither the cap nor this invariant specifies a thermal fraction.
