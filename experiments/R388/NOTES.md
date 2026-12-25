# R388 · When the counterbeam falls below resolution

[Plan](PLAN.md) · [Exact controls](check.py) · [Journal](../ORR/JOURNAL.md) · E-343 · conditional E1. Pinned dependencies in the plan. [Energy-frame existence](../R371/NOTES.md) · [tensor measurements](../R376/NOTES.md). This is an analytical inverse for the opposed-beam class. A general angular distribution requires additional information.

2026-12-25 UTC, 02:48. Started with two known opposite directions and fixed laboratory energy density. The inverse must distinguish a coordinate speed close to c from an experimentally bounded relative rapidity.

## F01 · Opposing contributions in laboratory units

Use a local orthonormal laboratory tetrad, future time orientation, signature −+++ and coordinates x⁰=ct. Two steady incoherent radiation beams along ±x have laboratory densities A,B≥0 in J/m³. Ideal calibrated bolometric detectors determine these densities directly or measure total energy density E and signed energy flux F (W/m²). The apparatus excludes sources, enclosure stress and detector energy. Multiple gates require a stationary field or simultaneous sampling. No species temperature or external clock law is inferred. Put J=F/c. Then

    E=A+B,    J=A−B,    A=(E+J)/2,    B=(E−J)/2.

Each null dyad has x stress equal to its density. The (0,x) block of the contravariant stress array is [[E,J],[J,E]], with transverse entries zero. The physical domain is E≥|J|. An apparent violation with exact data rejects this two-beam model. If the directions are unknown, one flux projection alone cannot certify this support.

## F02 · Inverting for the energy frame

Take a receiver moving along x with signed rapidity η and β=v/c=tanh η. The two null contractions against (cosh η,sinh η,0,0) give factors exp(∓η). Their squares enter the energy tensor. Hence

    E′=A exp(−2η)+B exp(2η),     J′=A exp(−2η)−B exp(2η).

For A,B>0 the unique zero of J′ is

    η=ln(A/B)/4 = artanh(J/E)/2,
    β=(√A−√B)/(√A+√B)=J/[E+√(E²−J²)],
    E_rest=2√(AB)=√(E²−J²).

The second expression for β follows by dividing the squared difference identity by (√A+√B)². It avoids subtracting two nearby roots when E and J are the raw data. At J=0 it gives zero directly. In the rest frame E′′ as a function of rapidity, meaning the second derivative of the transformed density, is 4E_rest>0 at the minimum. The eigenvalues of the mixed tensor are −E_rest,E_rest,0,0. Its time eigenline is isolated for E_rest>0. [R371](../R371/NOTES.md) excludes a second tilted timelike solution. Exchanging the two beam preparations reverses the signed boost. Merely reversing the laboratory axis also relabels the physical direction.

## F03 · Interval data and singular edges

Suppose density readings permit **all** combinations A∈[A_l,A_h], B∈[B_l,B_h] with 0≤A_l≤A_h and 0≤B_l≤B_h. Truncate noisy lower bounds to zero only when the intervals still intersect the physical set. A negative upper end makes the data inconsistent.

For A_h,B_h>0 restrict first to positive pairs. Monotonicity and continuity of ln on each factor give exactly

    inf η=ln(A_l/B_h)/4,      sup η=ln(A_h/B_l)/4

with a left endpoint of −∞ for A_l=0 or a right endpoint of +∞ for B_l=0. Finite endpoints are attained. Infinite limits do not represent massive receivers. With both lower endpoints positive the width is ln[(A_h/A_l)(B_h/B_l)]/4, and the half-width is the sharp worst-case rapidity error for a midpoint estimate under absolute rapidity loss. This follows by the triangle inequality at the two extremes and attainment at their midpoint. The β endpoints are the corresponding tanh values. An open endpoint at ±1 must remain open.

Include the physical edges separately. If zero B and positive A fit, a right-moving pure beam with **no** timelike energy frame also fits. The reverse occurs for A=0,B>0. If both zeros fit, vacuum admits every timelike observer and no distinguished one. If either upper density is zero there are no positive pairs. A rectangle touching the axes can mix existence and nonexistence of a unique solution. Quoting only a speed interval would conceal that ambiguity.

If E and J have correlated errors, their admissible set maps linearly to a joint set in A,B. A rectangular enclosure then gives a conservative result and may introduce unphysical combinations. In particular known fixed E imposes A=E−B, handled directly below.

## F04 · Fix the measured total energy

Hold E>0 exactly and take 0<B<E with A=E−B. Write p=B/E, a dimensionless weak-beam fraction near zero. Then

    η=ln[(1−p)/p]/4,      dη/dB=−E/[4B(E−B)],
    E_rest/E=2√[p(1−p)],   1−β=2√p/(√(1−p)+√p).

The derivative has units m³/J. For any admissible bracket 0<B₁≤B₂<E the rapidity width is

    (1/4) ln[(E−B₁)B₂/((E−B₂)B₁)].

This fixed-total interval differs from independent density perturbations. At B=E/2 the derivative is −1/E. As B→0⁺, η grows like ln(E/B)/4, the energy eigenvalue gap to zero shrinks like 2√(EB), and 1−β scales as 2√(B/E). A massive observer can approach but never occupy the pure-beam limit. The limit B→E exchanges signs. No inversion applies at E=0.

For J measured at exact E, dη/dJ=E/[2(E²−J²)]. Using a measured laboratory flux in place of J requires an additional factor 1/c. Conversely the Jacobian in log densities is constant, dη=(d ln A−d ln B)/4. Fixed fractional precision on both positive beams permits bounded rapidity error arbitrarily close to the boundary. Achieving that precision requires correspondingly small absolute errors in the faint beam. No such error model was supplied by the mere existence of the two channels.

## F05 · A finite-resolution failure with exact preparations

Allow absolute error at most ε>0 J/m³ in B with E known and with no independent lower bound on B. Choose 0<δ<min(ε,E/2). The single reported value B_obs=δ/2 is compatible with true B=0 and B=δ. The first state has no rest frame, the second has one. Even if both preparations must have positive populations, take B₁=δ and B₂=δ/N⁴ for any integer N≥2. The same record fits both. From F04,

    η(B₂)−η(B₁)=ln N + (1/4) ln[(E−δ/N⁴)/(E−δ)] > ln N.

At fixed measured lab energy no uniform finite additive rapidity error can cover all such states. The speed difference in the original apparatus can nevertheless be small. For collinear velocities the invariant relative speed in units of c is tanh|Δη|, exceeding (N²−1)/(N²+1). The projective limit of the time directions can be a single null direction while their mutual rapidities diverge.

As an exact check set E=17 J/m³ and compare B=1 and B=1/16 J/m³. The first has β=3/5 and E_rest=8 J/m³. The second has A/B=271 and β=(√271−1)/(√271+1). The ratio of their fourth-exponential rapidities is 271/16>2⁴. A record B_obs=1/2 J/m³ with error bound 1 J/m³ admits both and also zero. This deterministic witness illustrates ambiguity within a stipulated interval. It is not a measurement.

A finite set of moving calorimeters gives a related obstruction. For a known subluminal velocity b in the laboratory,

    Y_b=Γ_b² [ E(1−b_x)² +4B b_x ].

This follows from the individual beam contractions including transverse motion. At b_x=0 the derivative with respect to B vanishes. For a fixed finite set each slope 4Γ_b² b_x is finite. Given positive absolute tolerances εᵢ on all channels, take δ small enough that |4Γᵢ² bᵢₓ|δ≤2εᵢ on each nonblind row. The predicted vector at B=δ/2 fits B=0, δ and δ/N⁴. This reasoning assumes bounded additive errors and fixed receiver velocities. It does not impose a universal bound on arbitrary detectors whose boosts or resolution can change with the preparation.

2026-12-25 UTC, 02:49. The first attempt to use the laboratory coordinate speed as a stable measure of state difference failed near the null boundary. Retained the pure-beam obstruction and the positive-pair rapidity witness.

**Next branch.** Under an independently verified lower bound on faint energy and a maximum detector boost, optimize signed orientations for the guaranteed rapidity width. Compare finite gate averaging against simultaneous sampling for two time-dependent beams with a known modulation scale.

2026-12-25 UTC, 02:49:08. Exact controls passed. They cover rest contractions, the pure-ray and vacuum limits, interval sensitivity and the laboratory witness. The finite-tolerance obstruction is by the positive-pair construction.
