# R358 · Calibrating the bulk motion

[Plan](PLAN.md) · [Exact controls](check.py) · E-313 · conditional E1. STO 27f8d868ed16cc121bd908dd641cb5859611d6a4 via [R308](../R308/NOTES.md). Same homogeneous massive population as [R355](../R355/NOTES.md). An observer measures ideal worldline increments on a local equal-time census. No remote light travel delays enter this reading.

## F01 · Relative observer

Let U and W be the gas number-frame and observer four-velocities, normalized to −c². In the observer frame U=(Γ_rel c,Γ_rel v_rel), so Γ_rel=−U·W/c². If a third frame gives dimensionless speeds b for the gas and w for a collinear observer, this becomes γ_b γ_w(1−bw). Opposite motion increases the factor, comotion gives one, and an observer overtaking the gas sees the drift reverse. In all cases R_W=A/Γ_rel by R355. Two observers measuring the same stationary population must satisfy R_W Γ_rel=A.

## F02 · Mean degeneracy

For fixed 0<R≤1, any 1≤Γ_rel≤1/R works. Necessity follows from A≤1. Sufficiency follows by taking g=1/(RΓ_rel) isotropically as in [R356](../R356/NOTES.md). Consequently |v_rel|/c≤√(1−R²), with equality only for cold particles. R=1 selects rest and zero internal motion. The sign of velocity is lost.

## F03 · Number current inversion

Measure J=(cn,j), j=n⟨v⟩_W in m⁻² s⁻¹. For positive density and massive particles with subluminal velocities this current is future timelike. In its rest frame J=(cn*,0). Thus

    n*=√(n²−|j|²/c²),   v_rel=j/n,   Γ_rel=n/n*,   A=Rn/n*.

Zero current density n=0 leaves the frame undefined. A null beam has no such rest frame. This procedure recovers the number frame, which can differ from the energy frame or the complete box velocity in a flowing gas.

## F04 · Conditional temperature

Only for a single classical dilute species in rest equilibrium with known m import the [kinetic premise](../R318/NOTES.md). With θ=k_BT*/(mc²)>0 the radial momentum factor p²dp implies

    h(g) ∝ g√(g²−1) exp(−g/θ),   g≥1.
    A = ∫ h(g) dg/g = K₁(1/θ)/K₂(1/θ)    (h normalized).

To see this put g=cosh t. The numerator becomes (K₂−K₀)/2 and denominator (K₃−K₁)/4 by the integral K_j(z)=∫₀^∞ exp(−z cosh t)cosh(jt)dt. Integrating the derivative of exp(−z cosh t)sinh(jt) gives K_(j+1)−K_(j−1)=2jK_j/z. The [monotonicity proof](../R356/NOTES.md) selects one θ for 0<A<1. The endpoint A=1 is a cold limit. The cold expansion g≈1+p²/(2m²c²) and Gaussian variance mk_BT* per axis give A≈1−3θ/2. For θ≫1 the scaled radial integrals reduce to ∫x exp(−x)dx and ∫x² exp(−x)dx, giving A∼1/(2θ). Thus the ultrarelativistic census scales as 1/(2Γ_rel θ). Without equilibrium [R357](../R357/NOTES.md) leaves the distribution open. STO trace counting supplies no independent thermometer here.

## F05 · Selection bias

At rest take equal populations at g=1 and g=2 with isotropic directions. The unbiased R=3/4 becomes 1/2 if the response vanishes below g=2. The selected current still has zero spatial part. In general a response η(p) returns ⟨ηr⟩/⟨η⟩ if the denominator is positive. Constant efficiency cancels. Inverse weighting requires known positive efficiency throughout the support. Missing slow particles can mimic extra heat even after the boost correction. A local detector needs its angular acceptance, flux weighting and clock calibration specified before testing the identity.
