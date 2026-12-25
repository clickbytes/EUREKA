# R411 · What changes when a clock stream has pressure?

E-366 · Conditional analytical control · [plan](PLAN.md) · [checks](check.py) · [journal](../ORR/JOURNAL.md). EUREKA 27c32c6, protocol 11fe308. Inherited pins in the plan. Earlier development anticipated two wave sectors. [Nicolis, especially section III](https://arxiv.org/pdf/1108.2513#page=4) provides related two-component action context, including longitudinal mixing and a stationary transverse sector. Its general superfluid effective theory has additional invariants and different notation. The restricted Lagrangian, conserved number identification and detector interpretation here are trial choices. No STO postulate specifies F.

**Progress, 2026-12-25 UTC.** 03:01:21 read the plan and parent equations. Checked the literature context before varying the action. The tempting replacement of the dust force alone by a pressure gradient fails because the field current also changes. Another invalid route would freely vary the density at fixed velocity, losing conserved labels. 03:02:27 completed undivided equations. 03:02:46 `.venv/bin/python -B experiments/R411/check.py` passed. Elapsed 85 seconds. The variation with the stream labels and the boundary conditions require hand review.

## F01 · Domain, current and units

In four dimensions with signature (−+++), coordinates in metres and t=c times lab seconds, use smooth dimensionless φ, H=√(−g⁻¹(dφ,dφ))>0 in m⁻¹ and future unit n=−grad φ/H. A smooth isentropic stream has Jᵃ=ρuᵃ, ρ=√(−J·J)>0 in m⁻³, u future unit, ∇ₐJᵃ=0. Use the same stream label measure across variations. Write

    z=ρ/H³,      I=S/ℏ=∫L dV_g,      L=H⁴[C−F(z)],      C>0.

Here F is twice continuously differentiable in a neighborhood of the positive reference z, with F′>0 there. Direct dependence on u·n, entropy production, spin, additional forces and self-gravity are excluded. Variation takes place in an interior patch before stream crossings with compactly supported tests or periodic spatial boundaries and fixed initial and final variations. Detector or injection fluxes through the boundary require additional data.

The number crossing a surface fixes the weight of the densitized current √|g|Jᵃ. Keeping this invariant under g→Ω²g gives J→Ω⁻⁴J, ρ→Ω⁻³ρ and u→Ω⁻¹u. The divergence equation is invariant in densitized form. Also H→Ω⁻¹H. Hence z and the action integrand L dV_g are invariant. The local matter energy density at fixed H is ℏc H⁴F, and the matter pressure is ℏc H⁴(zF′−F) by differentiating the total matter energy with respect to volume at fixed particle number and H. Both are in J/m³. The derivative of the pressure with respect to the matter energy density at fixed H is b=zF″/F′. It need not equal a squared propagation speed of the coupled theory.

## F02 · Preserve labels in the variation

At fixed background g and φ displace the stream by an arbitrary infinitesimal vector ξ of compact support. Pushing forward its flux density gives

    δJᵃ=∇ᵦ(Jᵇξᵃ−Jᵃξᵇ).

This follows by expanding the displacement, its Jacobian and the change of argument. It preserves current divergence since the double divergence of an antisymmetric tensor vanishes, also seen by using commuting partials on the densitized expression. In particular no independent creation of matter is permitted. Differentiating the norm gives δρ=−uₐδJᵃ. With μ=H F′>0 in m⁻¹, the matter variation becomes

    δI = ∫μ uₐ δJᵃ dV_g
       = −∫ ξᵃ Jᵇ [∇ᵦ(μuₐ)−∇ₐ(μuᵦ)] dV_g.

The surface term vanishes by the specified support. Along u the bracket contracted twice is identically zero. The remaining equation is the projected force law below. Varying ρ freely while holding H fixed would require μ=0, contradicting the stipulated domain and missing the current constraint. This is a failure of that variation, not a physical inconsistency.

## F03 · Scalar current and acceleration

Set h=zF′, K=C−F+h, G=4K−h. Holding J fixed during a scalar variation δφ=ζ gives δH=nᵃ∂ₐζ and δz=−3z δH/H. Thus

    ∂L/∂H at fixed ρ = H³[4(C−F)+3zF′] = H³G.

Integrating by parts, and using uᵇ∇ₐuᵦ=0 in F02, gives the system

    ∇ₐ(H³G nᵃ)=0,       ∇ₐ(ρuᵃ)=0,
    uᵇ∇ᵦuᵃ=−(gᵃᵇ+uᵃuᵇ)∂ᵦ ln μ.

The scalar and number equations have dimension m⁻⁴. The force equation has dimension m⁻¹. A logarithmic derivative means ∂μ/μ. The relative contribution of the matter to ∂L/∂H is −4F+3h. It can vanish even when μ>0. None of these equations divides by G. The chemical energy per particle is ℏcμ. Treating it as a clock frequency via cμ/(2π) requires a material response premise.

## F04 · Linear equations without dividing by the principal coefficients

Work in the flat representative about φ=At, ρ=ρ₀, u=n=(1,0,0,0), A>0 and ρ₀>0 constant. This is an exact homogeneous solution for the stream and scalar. As in [R406](../R406/NOTES.md) put φ=A(t+εψ), u_space=εv, ρ=ρ₀(1+εr), p=ψ_t, q=∇ψ. Set w=v+q and R=r−3p. In the rest of the calculation z=ρ₀/A³ when used in coefficients. All perturbation variables except ψ (metres) are dimensionless first variations. From the definitions

    δH/A=p,    δn_space=−q,    δn⁰=δu⁰=0,
    δz/z=R,    δμ/μ=p+bR,     zG′=h(3b−1).

Indeed K′=zF″, h′=F′+zF″. Write D=G−zG′=4K−3bh. The field, continuity, acceleration and gradient equations become

    3G p_t + zG′ R_t = G div q,
    r_t = div(q−w),    v_t = −∇(p+bR),    q_t = ∇p.

Adding the last two gives w_t=−b∇R. Substituting 3p_t=div q−div w−R_t in the first equation gives

    D R_t = −G div w,     w_t=−b∇R.

This elimination uses no division. Together with 3p_t=div q−div w−R_t and q_t=∇p it recovers the original system. Merely keeping the first scalar equation and the last pair can lose continuity at G=0. Initial q must be the gradient of the initial ψ, including zero periods on a periodic box. Reconstruct ψ by integrating p. Transverse w remains stationary. For D≠0 the longitudinal contrast obeys D R_tt=bG ΔR, with speed squared in units of c² equal to bG/D if positive. This alone gives no stability estimate for all variables.

## F05 · Distinguishing controls

**Dust.** F=fz, f>0 gives h=fz, K=C, b=0, G=4C−fz, D=4C. Thus R_t=(α−1)div w and w_t=0 with α=fρ₀/(4CA³). The identity 3p_t=div(q−αw) follows from continuity. This includes α=1. The source and its sign match [R405](../R405/NOTES.md). Dropping the scalar matter contribution while keeping the force would incorrectly replace α by zero.

**Decoupled pressure.** F=λz^(4/3), λ>0 gives H⁴F=λρ^(4/3), μ=(4λ/3)ρ^(1/3). This stream is independent of φ. One obtains G=D=4C, zG′=0 and b=1/3. The independent pairs (p,q) and (r,v) both propagate longitudinally at c/√3 since 3p_t=div q, v_t=−∇r/3 and r_t=−div v. The equal speeds here are compatible with two independent wave systems. The case F=F₀+λz^(4/3) shifts C to C−F₀. If F₀=C the entire scalar drops out and no wave equation for it follows.

**A genuinely coupled control.** C=1, F=z² at z=1 gives K=2, h=2, b=1, G=6, D=2. The relative squared speed is 3. Positive matter compressibility alone does not ensure the metric speed bound. C=1, F=2z² at z=1 gives G=8, D=0. The condition div w=0 then follows in place of a solved density derivative. With these coefficients and smooth solutions its time derivative also demands ΔR=0. A formula dividing by D would miss this restriction. For G=0 but D≠0 one has R_t=0 and w_t=−b∇R, while continuity still determines p_t. If G=D=0 the scalar row vanishes at linear order. No equation for p_t remains independent of the undetermined R_t. At F′=0, vanishing density or H=0 the present normalization fails and the action must be reconsidered.

**Open branch.** Which positive-energy matter law bounds bG/D by one across an interval of densities and keeps both acoustic blocks observable? Energy and stress questions are separately posed in [R412](../R412/PLAN.md) and [R413](../R413/PLAN.md).

**Conclusion.** The constrained variation supplies both the pressure force and a modified scalar current. A nonzero pressure can remove the static dust defect under further coefficient inequalities. The action alone neither imposes those inequalities nor selects a physical universal clock.
