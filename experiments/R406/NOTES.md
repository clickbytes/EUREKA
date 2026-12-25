# R406 · A propagating field and a stationary velocity mode

E-361 · Conditional · [plan](PLAN.md) · [checks](check.py) · [journal](../ORR/JOURNAL.md). Parent [R405](../R405/NOTES.md), c01397e. Protocol 35538a3. Source pins in the plan. The scalar, matter coupling and phase reading are trial premises. This exact first variation about a constant state addresses the linearized system alone.

**Progress, 2026-12-25 UTC.** 02:58:53 checked the five targets. Earlier development anticipated a static mode. A shortcut holding the number density fixed while letting the velocity divergence vary would violate the matter continuity equation. We retain both. 02:59:35 completed the first variation. 02:59:50 `.venv/bin/python -B experiments/R406/check.py` passed. Elapsed 57 seconds. The check covers the longitudinal algebra and exact modes. The full gradient constraint is by hand.

## F01 · Which sign does the current carry?

Use signature (−+++), coordinates in metres and t=c times laboratory seconds. Write X=−∂ᵃφ ∂ₐφ>0, H=√X, nᵃ=−∂ᵃφ/H. In the action S/ℏ take C∫X² d⁴x with C>0 and a smooth ensemble of material worldlines with individual contribution −f∫H ds, f>0 constant. Here ds is the proper length. A test variation ζ of compact support gives δX=−2∂ᵃφ ∂ₐζ and δH=nᵃ∂ₐζ. Keeping the lines fixed in this variation, summing with line density ρ and integrating by parts gives

    4C ∂ₐ(X∂ᵃφ) + f ∂ₐ(ρ nᵃ) = 0,
    ∂ₐ[(4C H³−fρ)nᵃ] = 0.

The second equation follows by multiplying the first by −1 and using ∂ᵃφ=−Hnᵃ. In particular the density enters with a minus in the second form. The zeroth component and spatial components of n both matter. The second current does not equal the conserved particle current if there is relative motion. No division by 4C H³−fρ is allowed at its zero.

## F02 · Matter equations and units

Before crossings the smooth stream has future unit four-velocity u with u²=−1, rest number density ρ and no pressure. Fixed particle labels and the trajectory equation for mass ℏ f H/c give

    ∂ₐ(ρuᵃ)=0,
    uᵇ∂ᵦuᵃ = −(gᵃᵇ+uᵃuᵇ)∂ᵦ ln H.

Here ∂ ln H means ∂H/H. The label count is conserved and no external source is included. Each divergence equation has units m⁻⁴. The force equation has units m⁻¹. The model fixes the flat geometry and omits gravitational response. Work on an interior patch or with periodic spatial perturbations. No incoming perturbation from a boundary is included.

## F03 · The reference stream

Take φ=At, ρ=ρ₀, n=u=(1,0,0,0), A>0 in m⁻¹, ρ₀>0 in m⁻³. Both currents are constant and the acceleration vanishes. Introduce a formal small dimensionless parameter ε and put

    φ=A(t+εψ),   ρ=ρ₀(1+εr),   u=(1,εv)+O(ε²),
    p=ψ_t,       q=∇ψ,          α=fρ₀/(4CA³).

The perturbation ψ has length units, hence p, q, v, r and α are dimensionless. The spatial velocity v multiplies c in laboratory speed units. The first variation of u⁰ vanishes by normalization. Since X/A²=(1+εp)²−ε²|q|², H/A=1+εp+O(ε²). Similarly n=(1,−εq)+O(ε²). The time derivative of the zeroth field-current component to first order, in units of ε4CA³, is 3p_t−αr_t. The spatial divergence is −(1−α)div q.

## F04 · Closed linear equations

Keeping first-order terms gives

    3p_t − αr_t − (1−α)div q = 0,     r_t + div v = 0,
    v_t = −∇p,     q_t = ∇p,             curl q = 0.

The time component of the force equation vanishes at this order. A gradient initial q remains a gradient because q_t=∇p. On a periodic box the zero circulation condition for a periodic scalar is required as well. Choose initial q=∇ψ₀ and reconstruct ψ=ψ₀+∫p dt.

Put w=v+q, the first-order matter velocity relative to the field. Adding the two velocity equations gives w_t=0. Substituting r_t=div q−div w into the scalar equation yields

    3p_t=div(q−αw),     q_t=∇p,      w_t=0,
    (r−3p)_t=(α−1)div w.

Writing Q=q−αw gives 3p_t=div Q and Q_t=∇p. The identity curl Q=−α curl w must be retained for general perturbations. The combination Q is not necessarily a gradient. Thus 3p_tt=Δp, and the positive auxiliary energy obeys

    ∂ₜ(3p²+|Q|²)=2 div(pQ).

This norm controls the wave variables on a periodic domain. It omits density and does not establish positivity of a full microscopic Hamiltonian. For scalar phase counts of a material particle the first-order H ds per dt is A(1+εp), since dt/ds has no linear correction about rest. Recovering a density from this clock reading would require another observable.

## F05 · Explicit modes and failure of a wave-only reading

1. **Acoustic.** Let ψ=L cos(kx−ωt) with L in metres, k≠0 in m⁻¹, ω²=k²/3. Take w=0, v=−q and r=3p. The current source perturbation r_t−div q vanishes. All equations hold for every α including α=1. The ordinary speed is c/√3. A static spatial offset of r is also allowed.
2. **Relative flow.** Choose w=∇χ with χ=L sin(kx), q=αw, p=0, v=(1−α)w, r=(α−1)t Δχ. These data satisfy curl q=0 and the equations exactly. No acoustic rate perturbation is seen, yet the density varies unless α=1. Freezing the density would discard this solution. The large-wave-number issue has its own norm analysis in [R407](../R407/PLAN.md).
3. **Exceptional density.** For α=1 the background scalar current vanishes. Its perturbation still imposes (3p−r)_t=0. Together with continuity it gives the same wave equation. Setting the scalar equation to zero at all orders just because the background current is zero would drop a constraint. For div w=0 the same stationary density contrast occurs at every α.
4. **Vacuum.** If the stream is removed, ρ₀=0 makes the fractional density variable undefined. Return to F01 and get 3p_t=div q and q_t=∇p, consistent with the scalar part as α tends to zero at fixed perturbations. At A=0 the expansion of H is singular. At zero spatial frequency the displayed linear derivatives give constant p,v,q,r and periodic ψ rules out a nonzero constant q. No sound speed can be inferred from that mode.

**Outgoing test.** Ask which observables control div w without assuming a common velocity. A second species may introduce another relative mode. Pressure, collisions and finite-size response require a different action.

**Conclusion.** The coupled scalar rate perturbation propagates at c/√3 on this aligned homogeneous background. A zero-speed relative velocity survives. The independent density equation is required even with a real acoustic speed. This conclusion gives no nonlinear existence theorem or empirical clock dynamics.
