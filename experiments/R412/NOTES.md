# R412 · A wave invisible in the linear total stress

E-367 · Conditional · [plan](PLAN.md) · [check](check.py) · [journal](../ORR/JOURNAL.md). Coordinator, 2026-12-25 UTC, 03:01. Parent [R411](../R411/NOTES.md). Development included the expected cancellation. The first proposed identification of every stress-silent perturbation as a propagating wave fails in the zero-speed cases below.

## F01 · Stress from a constrained metric variation

Keep the particle-number three-form fixed in varying the inverse metric. Its dual vector density is fixed. With u the g-unit matter velocity and n=−grad φ/H, differentiation of ρ²=−g(J,J), J=ρu, gives δρ=ρ(g_ab+u_a u_b)δg^ab/2. Indeed the vector J acquires the variation of the inverse volume factor, while δg_ab=−g_ai g_bj δg^ij. Also δH=−H n_a n_b δg^ab/2. For L=H⁴(C−F(z)), z=ρ/H³,

    L_H at fixed ρ = H³G,     L_ρ at fixed H = −H F′,
    h=zF′,   K=C−F+h,   G=4K−h.

Here h is dimensionless enthalpy in units H⁴, unrelated to the metric in R401. Use T_ab=−2 δ(√|g|L)/(√|g| δg^ab) in action units. This gives

    T_ab=H⁴[G n_a n_b + h u_a u_b + K g_ab].

Multiply by ℏc for J/m³. The trace vanishes by −G−h+4K=0 even with relative motion. No independent equation of state for an isolated material instrument follows from this total stress. A test with F=fz recovers K=C and G=4C−fz, including a negative correction to the field coefficient when matter is added. Adding a bare particle stress alone would miss this correction.

## F02 · The common variables

Use the co-moving homogeneous state of R411 with H=A in m⁻¹, both unit velocities at rest. In its flat chart write first-order relative H perturbation p=ψ_t, gradient q=∇ψ, matter velocity v, fractional number perturbation r, R=r−3p and w=v+q. Thus δz=zR and zK′=hb, b=zF″/F′. Assume K≠0 and let λ=h/(4K). The full first variation in contravariant components is

    δT⁰⁰=12KA⁴ P,    δT⁰ⁱ=4KA⁴ Jᵢ,   δTⁱʲ=4KA⁴ P δⁱʲ,
    P=p+λ b R,       J=−q+λ w.

J here denotes dimensionless total energy flux normalized by the background enthalpy, distinct from the number current of F01. A first-order change of relative velocity has no spatial quadratic stress. The trace condition alone would not have guaranteed isotropy in an arbitrary preparation.

## F03 · Conservation and the faster or slower sector

The field equations with no external force imply total conservation. Check directly using D=G−zG′=4K−3hb and the *undivided* linear equations

    3p_t=div q−div w−R_t,   q_t=∇p,   D R_t=−G div w,   w_t=−b∇R.

Then 3P_t+div J=(−1+λ)div w+(−1+3λb)R_t=0 and J_t+∇P=0. The coefficient identity is D=4K(1−3λb). The common wave speed is c/√3. For D≠0 one also has

    R_tt=(bG/D) ΔR.

Both sectors are first-order decoupled. Reconstruct p=P−λbR, q=λw−J, v=w−q, r=R+3p and require curl q=0 plus the period constraints for a potential. In particular J and w cannot have arbitrary unrelated transverse components. Divergence-free static perturbations require a separate interpretation. For positive bG/D, equality of wave speeds requires 3bG=D, or (3b−1)4K=0. At b=1/3 and K≠0, D=G, the nondegenerate equal-speed sectors remain distinct in their projections.

## F04 · An exact first-order blind channel

Take bG/D=s²>0 and ξ=k(x−st), k>0. Set R=cos ξ, w=(b/s)R e₁, P=J=0. Then R_t=−(G/D)div w and w_t=−b∇R. The periodic potential ψ=λ b sin ξ/(sk) gives q=λw and p=−λbR. Thus there is a nonzero phase-rate perturbation for λb≠0 and a nonzero density perturbation in field units R, with **every** component of δT zero. This vanishing persists in any jointly transformed frame. The underlying background and higher orders need not be stress free. For comparison choose R=w=0 and ψ=sin[k(x−t/√3)]/k. Then P=p and J=−q carry a visible stress wave.

## F05 · Boundaries of the inference

When K=0 the projected variables divide by zero. The unnormalized stress and equations in F01–03 must be used. At D=0 a divergence constraint replaces the evolution for R. If b=0 or G=0 with D≠0 the relative system is stationary or secular. Negative bG/D gives an imaginary frequency for real nonzero k. None is covered by the travelling-wave control. At k=0 the periodic primitive used in F04 fails. All claims concern an interior smooth state, fixed flat geometry, isentropic flow without an extra relative-velocity interaction, and no experimental detector law.

**Context.** Nicolis, [Low-energy effective field theory for finite-temperature relativistic superfluids](https://arxiv.org/abs/1108.2513), treats a broader two-component setting. The conserved density, fields and microscopic interpretation here are trial inputs. No priority claim or measured second sound is implied.

**Obstruction.** For K D≠0, bG/D>0, the map to δT has a propagating longitudinal kernel. Changing the calorimeter velocity cannot recover this mode from δT alone.
