# R178 · Independent hand checks · 2026-12-23

[Plan](PLAN.md) 1c4d0af. [STO P1–P3](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/proofs/duration.py) at 27f8d868ed16cc121bd908dd641cb5859611d6a4 uses c = 1. The checks below use SI units, a complete spatial integral and the same finite worldline segment throughout.

## F01 · Trace and measure

With x⁰ = ct and u = γ(c,V), insert T^{μν} = c m u^μ u^ν δ³/u⁰. The delta has units m⁻³. The spatial integral of T⁰⁰ is γmc² = E and the spatial diagonal sum integrates to γm|V|². Their difference in that order is mc²/γ, positive for timelike motion and equal to mc² at rest. At speed 3c/5 the two terms are 5mc²/4 and 9mc²/20, giving 4mc²/5.

    I = −∫ trace(T) dt d³r = −(1/c)∫ trace(T) d⁴x = ∫ mc² dτ.

I is in J s. Dropping 1/c in the middle expression introduces an extra speed. This probe-only identity is kinematic, even for prescribed m or driven motion.

## F02 · Count versus duration

For scalar m and the same endpoints I is invariant. The positive accumulated rest angle is I/ℏ and the continuous cycle count I/h. The action convention −I gives the opposite signed phase. An independent proper-time gap ΔE integrates to ∫ΔE dτ/ℏ. Equality with the rest angle on every subsegment requires ΔE = mc² almost everywhere. A known constant multiple gives a scaled count. Agreement on just one segment need not persist on its parts. Adding point traces adds I values on the specified segments. Two equal resting particles observed for T give 2mc²T, so division by mc² does not recover the elapsed time of either one.

## F03 · Fixed-energy control

At fixed E > 0, dτ/dt = mc²/E and dI/dt = m²c⁴/E. The speed approaches c as m goes to zero. At fixed subluminal speed the first ratio stays positive, the second is linear in m and E vanishes. The latter limit is not a finite-energy light ray. A null momentum has zero self-contraction and hence zero point trace. No massive rest clock exists there. A wave can still have nonzero frequency for a timelike observer.

## F04 · Sharp interval

Put L = I/(m_max c²), H = I/(m_min c²). Integrating the mass bounds yields L ≤ τ ≤ H. Without lab duration, rest for any such τ at constant m = I/(c²τ). With known T > 0 require L ≤ T and use [L,min(H,T)]. For each member use the same constant mass and speed c√(1−τ²/T²). The speed is strictly subluminal because L > 0. Equality τ = T requires rest almost everywhere. L and H require maximum and minimum mass respectively almost everywhere, including the fixed-mass singleton.

## F05 · Constrained endpoints

With displacement vector D, |D| < cT, strict concavity of √(1−|V|²/c²) gives τ ≤ J = √(T²−|D|²/c²). Equality requires V = D/T almost everywhere. For 0 < τ ≤ J choose a unit vector n perpendicular to D (arbitrary if D = 0), and take equal lab half-times with

    V± = D/T ± n c√(J²−τ²)/T.

The transverse displacements cancel, and both squared speeds equal c²(1−τ²/T²). Thus [L,min(H,J)] is sharp whenever L ≤ J. At L = J only the straight maximum-mass realization survives. Null or spacelike separation admits no timelike witness.

**Same-I endpoint check.** Let T = 5 s, D = (3 c s,0,0), and m range from M to 2M. Take I = 4Mc² s. Then J = 4 s and [L,H] = [2 s,4 s]. Straight motion at 3c/5 with mass M gives τ = 4 s. Two legs with longitudinal speed 3c/5 and transverse speeds ±2√3 c/5 at mass 2M give |V|²/c² = 21/25 and τ = 2 s. Both hit the same endpoints with the same I. The respective constant energies are 5Mc²/4 and 5Mc², so they do not witness ambiguity at a common prescribed energy. Indeed for constant m and E one has I = Eτ²/T. If m can vary while E stays fixed, Cauchy–Schwarz gives τ² ≤ TI/E with equality only at constant m almost everywhere.
