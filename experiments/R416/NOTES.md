# R416 · Construct a classical oscillator in the field interval

E-371 · Conditional · [plan](PLAN.md) · [checks](check.py) · [journal](../ORR/JOURNAL.md). Coordinator, 2026-12-25 UTC, 03:05–03:06. Inherited source pins in plan. A trial extension of [R405](../R405/NOTES.md). An earlier proposal identified a prescribed phase with an oscillator. Here the internal degree of freedom obeys an equation of motion and contributes to the source.

## F01 · Reparametrize before varying

Use a regular timelike curve x(λ) and an internal scalar Q(λ). With s its proper length in metres and H=√X in m⁻¹, set e=H ds/dλ>0. λ is dimensionless and orientation preserving. Assume smooth timelike dφ throughout the interval, four spacetime dimensions, a fixed metric representative with signature −+++, positive constants f,C,ω and no other couplings. Write S/ℏ as

    C∫H⁴ dV_g + ∫[Q̇²/(2e) − e(f+ω²Q²/2)] dλ.

Here a dot means d/dλ. Each internal quantity is dimensionless. e dλ=dσ is invariant under reparametrization and g→Ω²g since H→H/Ω. This is the ordinary harmonic oscillator in the metric of [R401](../R401/NOTES.md). The action postulates that coupling. It is not selected by the invariance criterion.

## F02 · Clock dynamics

At fixed path and scalar field, variation with fixed Q endpoints gives d(Q̇/e)/dλ=−eω²Q. Writing prime for d/dσ,

    Q″+ω²Q=0,    E=(Q′²+ω²Q²)/2,    E′=0.
    Q=B cos(ωσ+δ),     E=ω²B²/2.

For B>0 the pair (Q,−Q′/ω) traces a circle once per 2π/ω. This is stable in the phase-plane norm for fixed ω and fixed σ. It says nothing about perturbations of the matter environment. Varying ω changes the period while preserving the symmetries.

## F03 · Include the oscillator in both variations

Holding Q(λ) fixed when varying the lapse gives ∂L_line/∂e=−(f+E). Vary first and impose E′=0 afterwards. Substitution of an on-shell averaged Lagrangian before variation would incorrectly lose E. The path and field variations are those of a line with weight f+E. The trajectory equation uses the effective mass m=ℏ(f+E)H/c in kg and a=−(g⁻¹+u⊗u)d ln H, u=dx/ds. For compactly supported scalar test ζ the line contributes

    −∫(f+E)nᵃ∂ₐζ ds,      n=−grad_g φ/H.

On any aligned trajectory u=n the integral is an endpoint term, zero for interior support. For a smooth ensemble with transported E and conserved number, the scalar equation is div[(4CH³)n−ρ(f+E)n]=0. Only aligned or otherwise source-balanced solutions permit the vacuum field without further adjustment. The metric variation in [R417](../R417/NOTES.md) includes H as well.

## F04 · Solution with a regular matter density

Take a flat spatial torus, t in metres, φ=At, A>0 constant in m⁻¹, uniform positive ρ, u=n=(1,0,0,0), x fixed, Q=B cos(ωAt) on each line. All characteristics stay disjoint. The scalar current is constant, the acceleration vanishes and the internal equation holds, with σ=At up to a constant. Choose C=f=ω=B=1, ρ=A³. Then E=1/2, effective load ρ(f+E)/(4CA³)=3/8 and scalar current time component (5/2)A³. Over Δt=4π/A the orbit makes two turns. In this representative the interval is 4π/(Ac) seconds. Only the orbit count is independent of the metric representative without a specified length standard.

This is an exact smooth aligned background with internal variables carried by each labelled fluid element. It does not ensure a stable pressureless continuum under arbitrary spatial perturbations. [R407](../R407/NOTES.md) gives a warning even with a constant effective line weight. No assertion about a localized, isolated object follows from a uniform medium.

## F05 · Silent branches and records

For B=0 the entire internal orbit collapses and there is no crossing. For ω=0 the phase is no longer periodic. H=0 makes the action singular, so the example does not continue to a null trajectory. At positive amplitude, sampling Q at two events a whole number of periods apart cannot count intervening turns. [R418](../R418/NOTES.md) audits observation and [R419](../R419/NOTES.md) tests a separate memory. The oscillator alone supplies no permanent record.

**Result.** In this trial system a comoving oscillator has a dynamical phase advance Δθ=ωΔφ. Neither the action nor the conversion to calibrated seconds follows from O2.
