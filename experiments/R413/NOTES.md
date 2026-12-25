# R413 · A conserved quadratic energy for the trial pressure law

[Plan](PLAN.md) · [Controls](check.py) · [Journal](../ORR/JOURNAL.md) · E-368. Base 27c32c6, protocol 11fe308. Parents [R405](../R405/NOTES.md), [R406](../R406/NOTES.md), [R407](../R407/NOTES.md), [R410](../R410/NOTES.md). See the concurrent variation in [R411](../R411/NOTES.md) and [projected stress](../R412/NOTES.md). EUREKA cdbc600, STO 27f8d868ed16cc121bd908dd641cb5859611d6a4 and time-matters 4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1. The energy candidate and two speeds were development proposals. This is a linear control for one trial action with pressure.

**Answer.** For the quadratic energy derived in F01 the exact coercivity requirements are G>0, D>0 and b>0 at the chosen state, given h>0. Requiring all characteristics within the imported signal cone then adds b≤2K/(2K+h). A finite signal speed by itself fails to certify this energy. The limit of vanishing pressure loses density control, except that a different norm works at the exceptional dust point.

## F01 · Keep the density variation and the cross term

Use four dimensions, signature −+++, a flat chart with t equal to c times laboratory seconds, all coordinates in metres. Work on a periodic box of side 2πL with L>0 m, or a smooth domain with zero quadratic flux as specified below. In the action divided by ℏ let the integrand in m⁻⁴ be

    ℒ=H⁴[C−F(z)],    H=√(−g⁻¹(dφ,dφ))>0,    z=ρ/H³>0.

Here φ is dimensionless, ρ the proper density of a conserved isentropic flow in m⁻³, C>0 and F twice continuously differentiable with F′>0 near the chosen state. No entrainment term or pressure force from a separate law is added. Linearize at φ=At, ρ=ρ₀, field and flow at rest, A>0 m⁻¹. Use dimensionless coefficients at z=ρ₀/A³:

    h=zF′>0,     K=C−F+h,    G=4K−h,
    b=zF″/F′,   D=G−zG′=4K−3hb,    μ=1−3b.

Here μ is a dimensionless shorthand local to this note. [R411](../R411/NOTES.md) uses chemical potential H F′ with a different unit. Direct differentiation gives zK′=hb, zG′=h(3b−1) and D=G+hμ. In φ=A(t+εψ) write p=ψ_t, q=∇ψ. The spatial velocity is εcv in SI. Let r be the first fractional rest density change. Only ψ has units of metres among ψ,p,q,v,r. Number conservation enforces r_t=−div v. The log of chemical potential varies by p+b(r−3p)=μp+br. Thus v_t=−μ∇p−b∇r. Also q_t=∇p. On the torus q must have zero periods, for example q(0)=∇ψ₀ with ψ₀ periodic. The time equation preserves this input.

**First route, directly from the current.** The field current has time variation 3Gp+zG′(r−3p) and spatial variation −Gq in units of A³. Its divergence is zero. Using r_t=−div v gives the undivided system

    3D p_t=G div q−hμ div v,
    q_t=∇p,     v_t=−μ∇p−b∇r,     r_t=−div v.

Multiply these rows respectively by p,Gq,hv,hbr. Add them before dividing by any coefficient. The q and p derivatives give G div(pq). The two mixed p,v terms yield −hμ div(pv), and the pressure terms give −hb div(rv). Define

    𝓔 = (3D p²+G|q|²+h|v|²+hb r²)/2,
    𝓙 = −G p q + h(μp+br)v,         ∂ₜ𝓔 + div 𝓙=0.

The integrated quadratic is constant for periodic data, sufficiently fast decay over the whole space or zero normal total flux on a fixed wall. On a wall v·ν=q·ν=0 suffices. For a finite detector with net flux one must add the surface integral to the balance. The displayed 𝓔 and 𝓙 are dimensionless. Multiplying 𝓔 by ℏc A⁴ gives the energy density of the quadratic perturbation problem in J/m³. Multiplying 𝓙 by ℏc²A⁴ gives its flux in W/m². The perturbation expansion supplies a further ε² for its physical amplitude.

**Second route, audit against the action.** For fixed total number on the periodic domain write the coordinate particle density ρu⁰=ρ₀(1+εr+ε²r₂) to the required order. The spatial mean of r₂ vanishes for this family. Then

    H/A = 1+εp−ε²|q|²/2 + o(ε²),
    ρ/ρ₀ = 1+εr+ε²(r₂−|v|²/2) + o(ε²).

The time component of the four-velocity is responsible for −|v|²/2 in the true rest density. Expanding at fixed H,ρ with independent partial derivatives gives ℒ_H=A³G, ℒ_ρ=−A F′ and

    ℒ_HH=3A²D,   ℒ_Hρ=−μ F′,   ℒ_ρρ=−F″/A².

The coefficient of ε² divided by A⁴ in the action density is therefore

    (3D p²−G|q|²+h|v|²−hb r²−2hμpr)/2 − h r₂.

The final term integrates to zero under the fixed charge condition. Represent a first-order displacement by ξ with v=ξ_t, r=−div ξ, for mean-zero number variations prepared by label displacement. The scalar canonical momentum in these normalized units is 3Dp−hμr, that of ξ is hv. Multiplying them by p,v respectively and subtracting the quadratic Lagrangian cancels the mixed term, giving the same 𝓔. This is the canonical quadratic energy about a selected background. It need not equal a separate observer's full second variation of the total measured stress without fixing the second-order history, charge sector and reference subtraction. The first-route identity applies also to nonzero mean r.

## F02 · Positive energy and what it controls

At this state the diagonal energy is strictly positive on all nonzero instantaneous (p,q,v,r) precisely if

    D>0,    G>0,    b>0,    h>0.

Sufficiency follows by taking the smallest of 3D,G,h,hb as a lower weight. To test necessity take one field at a time, using a mean-free sine r, a periodic gradient q, a smooth sinusoidal v or a p perturbation with the other variables zero. These are admissible free initial data when D≠0. At degenerate D use F04 before assuming independence of the data. A zero coefficient loses a direction in this quadratic form. A negative one reverses its contribution.

Write U=(p,q,v,r). On the positive branch and closed boundaries this gives

    ‖U(t)‖₂² ≤ [max{3D,G,h,hb}/min{3D,G,h,hb}] ‖U(0)‖₂².

For periodic data the same constant works with any common Sobolev weight because the equations have constant coefficients. This controls density without charging a derivative to the input. A homogeneous origin of ψ is separate from perturbations of its derivatives. Estimates on ψ itself also need its assigned initial value and an interval bound. The conserved norm is mathematical input to stability of the **linear** solution. A nonlinear well-posedness interval, a microscopic thermodynamic entropy and a measured material clock do not follow from it.

The condition differs from ordinary positive background energy. At rest [R412](../R412/NOTES.md) gives total energy density 3Kℏc A⁴. Coercivity implies 4K=G+h>0, while positive K alone leaves the sign of G or D undetermined. A static stress value can be positive while its perturbation coefficients fail. Conversely mathematical boundedness of the propagator at some indefinite coefficients need not imply positivity of this particular physical energy.

## F03 · Causal speed is a second test

When D≠0 set R=r−3p, w=v+q. Adding and subtracting the undivided equations gives

    D R_t=−G div w,      w_t=−b∇R,
    3p_t=div q−div w−R_t,       q_t=∇p.

Consequently D R_tt=bG ΔR. The contrast propagates with squared speed bG/D in c² units if positive. Independently w=R=0 gives 3p_t=div q and q_t=∇p, supplying the other speed squared 1/3. The four-dimensional longitudinal characteristic factor, using zeta for dimensionless directional speed, is

    (3 zeta²−1)(D zeta²−bG).

For D≠0, K≠0 use [R412 F03](../R412/NOTES.md) to recover two independent wave systems. In particular P=p+hbR/(4K), J=−q+h w/(4K) obey 3P_t+div J=0, J_t=−∇P. The transformation is invertible when K≠0 and respects the curl-free q condition for actual solutions. At nonzero spatial k only the longitudinal q participates. Transverse v is static. A positive energy gives a real symmetric principal matrix after multiplying by the positive square roots of its weights. Restricting to the curl-compatible data preserves this estimate.

On the positive branch with G>0 one has 4K>h. Then

    bG≤D  ⇔  b(4K−h)≤4K−3bh
           ⇔  b≤2K/(2K+h).

The constant on the right is positive and less than one. Equivalently, given h>0, the combined test requires 4K>h and 0<b≤2K/(2K+h). Strict positivity of D is automatic here since D≥bG>0. Equality in the speed bound is permitted by the stated metric cone test. At b=1/3 and G≠0, D=G and the speeds coincide. The equations become independent metric-slice acoustic pairs 3p_t=div q, q_t=∇p and r_t=−div v, v_t=−∇r/3. Coincident speeds then present no shear defect. This cone is an independent background premise. It is not inferred solely from coordinate changes or the free propagator.

**Exact coefficient controls.** All rows below have z=1, C=1, F′(1)=1 and hence h=1. For a chosen K and b realize the local input by F(z)=2−K+(z−1)+b(z−1)²/2, in a sufficiently small neighborhood keeping F′>0. The numerical 4K values are dimensionless.

| 4K | b | G | D | bG/D | Test |
|---:|---:|---:|---:|---:|---|
| 4 | 1/2 | 3 | 5/2 | 3/5 | coupled positive and subluminal |
| 4 | 2/3 | 3 | 2 | 1 | boundary of the cone |
| 4 | 1 | 3 | 1 | 3 | positive energy, superluminal |
| 4 | −1 | 3 | 7 | −3/7 | imaginary speed |
| −4 | 1/2 | −5 | −11/2 | 5/11 | real speeds, negative p and q weights |
| 1/2 | −1 | −1/2 | 7/2 | 1/7 | real speeds with negative b and G |
| 0 | 1/3 | −1 | −1 | 1/3 | regular but indefinite decoupled equations |
| 0 | 1/2 | −1 | −3/2 | 1/3 | repeated-speed resonance below |

For bG/D<0 a sinusoidal mode has a real exponential branch exp(|k|√(−bG/D)t), violating a fixed-time bound uniformly in spatial frequency. When K≠0, D≠0, bG/D>0, a conserved **auxiliary** norm can still be constructed from 3P²+|J|²+R²+G|w|²/(bD). The ratio multiplying |w|² is positive precisely in this branch. For example its relative derivative is −2(G/D) div(Rw), which integrates to zero. This confirms finite-speed mathematical propagation even for some coefficients failing the diagonal energy sign. A negative energy weight remains a physical concern about that trial action.

## F04 · Test the singular entries before solving for rates

**D=0, G≠0.** The undivided contrast equation is G div w=0. Density continuity remains. If b≠0, differentiating div w=0 gives ΔR=0. On a periodic connected cell only the spatially constant R survives. Thus for every nonzero spatial k the longitudinal w and R vanish and 3p_t=div q, q_t=∇p. The transverse w stays stationary. For k=0, mean r is conserved but mean p is arbitrary. Indeed q=v=r=0 and any spatially homogeneous p(t) with p(0)=0 gives a linear solution starting at zero. This prevents a unique unconstrained evolution. At b=0 one has K=0, G=−h. The restriction div w=0 survives but w_t=0 no longer constrains R. Arbitrary smooth p(t,x) is possible. Take w=0, let q_t=∇p from an initial periodic gradient, v=−q and r_t=div q. The scalar row then holds automatically. A formal infinite speed obtained by division by D has no justification.

**G=0, D≠0.** One has 4K=h and b≠1/3. Then R_t=0, while w_t=−b∇R. For b≠0 choose p=q=0, r=R=cos(kx), v=−bt∇R. This apparently simple candidate fails r_t=−div v when ΔR≠0. A compatible realization chooses q=−bt∇R, v=0, p=−b(R−R̄), r=R+3p for a stationary R, where R̄ is its mean. Then q_t=∇p, w=q and v_t=−∇(p+bR)=0. The lost gradient estimate is real. For b=0 as well, both w and R are constant and 3p_t=div q is an independent acoustic equation. The [R407](../R407/NOTES.md) exceptional dust norm applies since α=1.

**D=G=0.** Since h>0, this requires b=1/3 and 4K=h. The scalar row vanishes identically to first order. Pressure supports the matter subsystem r_t=−div v, v_t=−∇r/3. Any smooth scalar p may be prescribed, with q_t=∇p. Cancelling factors in bG/D would falsely add a scalar field equation.

**K=0 with D≠0.** Here G=−h and D=−3hb. Thus b≠0 and bG/D=1/3. This repeated root can be defective. In fact div w=−3b R_t, so

    R_tt=ΔR/3,      3p_t=div q+(3b−1)R_t,
    p_tt−Δp/3=(3b−1)ΔR/9.

When b≠1/3 choose R=cos(kx) cos(kt/√3) on the periodic cell. Take w=√3 b sin(kx)sin(kt/√3)e₁, R_t=−div w/(3b). A resonant solution satisfying zero initial p and q is

    p = −(3b−1)kt sin(kt/√3) cos(kx)/(6√3),
    q = (3b−1)[sin(kt/√3)−(kt/√3)cos(kt/√3)]sin(kx)e₁/(2√3).

Here q_t=∇p. To check the first-order constraint, differentiate p and substitute div q at the same t. Both initial conditions agree, and the differentiated equation preserves that first-order relation. At times t with kt/√3 an odd multiple of π/2 the rate amplitude grows as |3b−1|kt/(6√3). To see failure at one fixed t>0 take the period 2πL with t=π√3L/2 and wave number j/L for odd j. Scale all amplitudes by j⁻ˢ to bound the initial Hˢ norm. The output grows linearly in j. At b=1/3 this forcing cancels and the separate equal-speed systems of F03 remain bounded. Equal characteristic speeds alone were a failed stability test.

## F05 · How the dust defect reappears

Let b→0⁺ with h→h₀>0, K→K₀ and G→G₀>0. Then D→4K₀>0 and bG/D→0. At any fixed nonzero wave number k set σ=√(bG/D)>0. For initial R=0 and w=e₁ sin(kx) of unit amplitude choose

    R=−(G/D) sin(σkt) cos(kx)/σ,
    w=e₁ cos(σkt) sin(kx).

Indeed D R_t=−G div w and ∂ₜw=−b∇R. The limit R→−(G₀/(4K₀)) kt cos(kx) has the [R407](../R407/NOTES.md) dust coefficient α−1 with α=h₀/(4K₀). An attempt to transfer the limit uniformly over k fails. At the quarter-period gate t*=π/(2σk) the contrast amplitude |R|_max is √[G/(bD)], diverging as b^(-1/2). For any prescribed T>0, take an allowed wave number k_j=j/L and choose b_j continuously near zero so the quarter-period falls at T, for instance on the F03 branch 4K=4,h=1 using σ²=3b/(4−3b). Then b_j=4σ_j²/[3(1+σ_j²)], σ_j=πL/(2jT). This fixes the final time while b_j→0. Every j uses a separate trial F. The action law is not silently altered within a given experiment.

In the preceding witness a full compatible choice is P=J=0, q=h w/(4K), p=−hbR/(4K), r=R+3p and v=w−q. The curl constraint is automatic for this longitudinal mode. The fit does not assume independent choices of all components after projecting. At fixed j the small pressure mode tends to the stationary input driving a secular dust contrast. At h₀=4K₀ the limiting contrast coefficient instead vanishes. No generic uniform estimate follows there without controlling the ratio G/b. When K₀=0 with h₀>0, G₀ is necessarily negative, so this path lies outside the positive branch. At zero density h=0 the stream model's positive reference density premise fails. The relative response requires a separate passive-tracer limit as in [R408](../R408/NOTES.md).

**Next branch.** For a chosen interval of z and a specified matter law, can one keep the positive and causal inequalities uniformly away from the bounds? Compare a measured compressibility constraint against the coupled speed and the cancellation of [R412](../R412/NOTES.md).

## UTC record

- 2026-12-25 03:03:27 · Reviewed the frozen five targets and the parent current signs. The first proposed norm that treated compressibility as a speed bound failed for 4K=4,h=b=1. Kept the missed singular scalar branch and the unsuccessful G=0 velocity-only trial as obstructions. Added the repeated-root resonance control and isolated the separate regular b=1/3 case.
- 2026-12-25 03:05:51 · Initial root `.venv/bin/python -B experiments/R413/check.py` failed at line 22. In the Hessian test the derivative d²F(ρ/A³)/dρ² already carries A⁻⁶, so the correct multiplier for −F″/A² is −A⁴. The written partial derivative was correct. Second replay failed at line 32 on structural symmetry of factored versus expanded entries. Compared the simplified antisymmetric matrix with zero. An earlier hand derivative of q in the resonant witness missed a factor 1/√3. Corrected its primitive before replay and retained q_t−∇p in the exact tests.
- 2026-12-25 03:06 UTC · Same command passed. PASS R413 F01-F05: Hessian, flux, principal pencil, cone, singular cases, resonance, dust. Independent symbolic controls check action derivatives, matrix identities and explicit modes. The Fourier and boundary arguments remain hand proofs. Elapsed recording interval approximately 156 seconds.

- 2026-12-25 03:07 UTC · Clarified the quarter-period amplitude per independent review. The peak √[G/(bD)] applies to R. On P=J=0 the fractional proper density perturbation r has peak [D/(4K)]√[G/(bD)], with the prefactor tending to one on the indicated path.
