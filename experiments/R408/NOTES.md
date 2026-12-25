# R408 · Which variables converge when the stream is diluted?

[Plan](PLAN.md) · [Exact controls](check.py) · [Journal](../ORR/JOURNAL.md) · E-363. Read [R405](../R405/NOTES.md), [R406](../R406/NOTES.md) and [R407](../R407/NOTES.md). Base c01397e. Source pins EUREKA cdbc600, STO 27f8d868ed16cc121bd908dd641cb5859611d6a4 and time-matters 4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1. The dilute comparison is a family of exactly linearized equations with common smooth initial data at each comparison. The nonlinear solution estimate is a separate open problem.

**Result.** For the field rate, field gradient and stream velocity, dilution gives a uniform O(α) error in a fixed Sobolev norm when relative velocity is bounded in that norm. The density contrast with a passive tracer includes αt div w. A bound on the same norm of w alone cannot control it. An absolute density check needs the density prefactor as well. Co-motion and zero Fourier mode eliminate the source.

## F01 · Specify vacuum and what is held fixed

Use flat signature −+++, x⁰=t in metres, i.e. c times radar seconds. Use a periodic box of side 2πL in metres with L>0. All space integrals below use its normalized measure. A smooth scalar φ=A(t+εψ), A>0 m⁻¹, and pressureless rest density ρ=ρ₀(1+εr), ρ₀>0 m⁻³, vary around a common stationary state. Here ε is a formal linearization parameter, t belongs to [0,T] with fixed 0<T<∞ metres, and C,f>0 are the dimensionless constants of [R405](../R405/NOTES.md). Set

    p=ψ_t,    q=∇ψ,    u=(1,εv)+O(ε²),
    w=v+q,    α=fρ₀/(4CA³).

The velocities in laboratory m/s have spatial perturbation εcv. Variables p,q,v,r,w,α are dimensionless and ψ has units of metres. Supply q initially as a gradient of a periodic potential with zero spatial mean for q. No circulation is added later. Repeated ideal preparations compare the perturbation at the same chart events with the same initial p,q,v,r,ψ. The first-order rate response for the test phase f√X ds of R406 is an independently imported model. Inferring a universal time from the chart label would change this test.

Check the source sign independently. With H=√X=A(1+εp)+O(ε²) and n=(1,−εq)+O(ε²), the scalar current of R405 has negative field part −4C H³ n and positive material part fρ n. At first order its divergence divided by 4CA³ε is

    −3p_t + div q + α(r_t−div q)=0.

Particle continuity gives r_t=−div v. The log mass gradient in the test trajectory equation gives v_t=−∇p, and q_t=∇p directly. Therefore

    3p_t=div(q−αw),    q_t=∇p,    w_t=0,
    r_t=div(q−w),     (r−3p)_t=(α−1)div w.

A positive density variation itself does not enter the force at first order in this class. The scalar source is r_t−div q=−div w. Replacing the conserved particle current ρu by the scalar-coupling current ρn would erase this difference.

For the comparison take α→0 via ρ₀→0⁺ at fixed A,C,f and matched dimensionless data. The vacuum **field** obeys 3p⁰_t=div q⁰, q⁰_t=∇p⁰. To compare v and r as well, introduce a formal passive family of probes with the same acceleration and continuity but no scalar source. Give it the same initial v,r. Then w⁰=w and (r⁰−3p⁰)_t=−div w. A truly empty vacuum has no normalized matter contrast r. The passive extension is a convention for comparison. Setting f=0 directly would invalidate a positive-mass instrument constructed from fH. Sending A to zero would instead spoil the timelike normalization.

## F02 · A conserved norm that keeps the forcing

Let δp=p−p⁰ and δq=q−q⁰. Subtract the systems while keeping w fixed. Put Z=δq−αw, with Z(0)=−αw and δp(0)=0. The differences obey

    3δp_t=div Z,       Z_t=∇δp,
    ∂ₜ[3δp²+|Z|²]=2 div(δp Z).

Integration on the torus eliminates the divergence. Spatial derivatives commute with the equations, so the same identity holds for any Fourier weight (1+L²|k|²)ˢ with k=j/L in m⁻¹, j an integer triple. Define the Hˢ norm by the square root of the corresponding sum of squared Fourier coefficients, normalized by spatial volume. It is dimensionless for dimensionless fields. Take s≥0. Then

    3‖δp(t)‖_s²+‖δq(t)−αw‖_s²=α²‖w‖_s².

If w has curl, Z can have curl. The conservation proof never divides by |k| nor assumes Z is a gradient. It conserves a wave norm independently of the density component. It does not assert positivity of the coupled nonlinear action's Hamiltonian.

## F03 · Exact mode formula and upper estimates

For k≠0 put K=|k|, e=k/K, W=e·ŵ(k), θ=Kt/√3. Hats indicate coefficients of exp(i k·x). The transverse part of Z is static. Solving the two longitudinal equations gives

    δp̂=−iα W sin θ/√3,
    δq̂=α e W(1−cos θ),     δv̂=−δq̂,
    δr̂=3δp̂+α t iK W=iα W(Kt−√3 sin θ).

At t=0 all differences vanish. In particular 3δp̂_t(0)=−iαK W, which checks the sign of the physical source. The density derivative is zero initially because the velocities match. Differentiating the last line yields iαKW(1−cos θ)=i k·δq̂ in agreement with number conservation. A divergence-free w has W=0 for all nonzero modes. At small Kt the density discrepancy begins with iαW(Kt)³/18 by cancellation of the linear terms. This suppression does not extend to short wavelengths at the same elapsed time.

Denote by w_L the mean-free longitudinal projection, keeping coefficients eW for k≠0. The uniform bounds over 0≤t≤T are

    ‖δp‖_s ≤ α‖w_L‖_s/√3,
    ‖δq‖_s=‖δv‖_s ≤ 2α‖w_L‖_s,
    ‖δr‖_s ≤ α [√3‖w_L‖_s + T‖div w‖_s].

Thus field rate, first gradient and velocity converge at fixed Hˢ velocity budget. For density, one additional longitudinal derivative suffices. At equal regularity an alternative is the weaker norm H^(s−1): since K/(1+L²K²)^(1/2)≤1/L, the right side is at most α(√3+T/L)‖w_L‖_s in that norm. The reference wavelength L enters the dimensionless Sobolev weight. These are deterministic operator bounds under a fixed representative, with no simulation.

For a common phase readout with constant f, the first-order phase rate per radar metre on a nearly stationary track is fA p. The first-order path correction to sampling the unperturbed spatial gradient vanishes for φ=At. Subtracting rates gives fA δp in radians per metre, multiplying by ε and by c/(2π) for the corresponding first-order shift in cycles/s. The accumulated perturbation in the phase parameter obeys ‖δψ(t)‖_s≤t α‖w_L‖_s/√3 for matched phase origins. This follows by integration. A point detector would need an appropriate embedding or spatial response premise as in [R410](../R410/NOTES.md).

## F04 · A gradient and density obstruction on a fixed interval

A failed estimate would differentiate the field bound while keeping only the same Hˢ velocity budget. Another would read δr≈3δp from the wave solution and drop the stationary mode. Challenge both with one family. Choose a fixed target time T>0, L=T/(π√3) and odd integers j≥1. Put κ=j/L and choose

    p(0)=r(0)=0,    q(0)=0,    v(0)=w=j⁻ˢ sin(κx) e₁.

The input Hˢ norms of w lie between 1/√2 and 2^(s/2)/√2. The potential is initially zero. The vacuum field stays at p⁰=q⁰=0. The passive comparison tracer develops r⁰=−t div w while v⁰=w. The full exact linear response is

    δp=−α j⁻ˢ cos(κx) sin(κt/√3)/√3,
    δq=α j⁻ˢ sin(κx) [1−cos(κt/√3)] e₁,
    δr=α j⁻ˢ cos(κx) [κt−√3 sin(κt/√3)].

The potential δψ=−α j⁻ˢ cos(κx)[1−cos(κt/√3)]/κ recovers both derivatives, with no curl. At T the sine is zero and the bracket 1−cos equals two. Consequently

    ‖δq(T)‖_s = 2α‖w‖_s,    δp(T)=0,
    ‖div δq(T)‖_s = 2α(j/L) ‖w‖_s,
    ‖δr(T)‖_s = απ√3 j ‖w‖_s.

For fixed α>0 the density difference is unbounded on this family. Let α_j=1/j. The gradient δq itself converges to zero in Hˢ while its spatial derivative and the fractional density error stay bounded away from zero. Thus interpreting “gradient” as the first spatial derivative of ψ gives a bounded comparison. A derivative **of** that gradient has a different budget. At θ=π/2 for the same initial sinusoid, the bound for the rate in F03 is attained. When increasing j the exact oscillatory times at which it is attained need not be the same observation time.

Now convert to an absolute density. The difference of the two **matched tracer** perturbations in particles per m³, after multiplying the dimensionless coefficients by ερ₀, is ερ₀ δr. Since ρ₀=4CA³α/f, its Hˢ norm at T in this family is ε(4CA³/f)π√3 α² j ‖w‖_s at linear order. Taking α_j=1/j still sends this weighted difference to zero. Taking α_j=1/√j instead leaves it finite in that norm. Comparing the physical stream against literal vacuum would retain ρ₀ and its full perturbation ρ₀εr rather than this matched-tracer difference. In particular r(T)=(α−1)T div w for this witness. The sign of accumulated density contrast switches at α=1. These controls describe the **linearized** propagator. Fractional concentrations of arbitrarily large magnitude can leave the perturbative domain for a fixed physical amplitude. No finite-amplitude convergence failure follows without a justified common validity interval.

## F05 · Static modes and the limits that matter

For k=0, p,q,v,r have no time derivatives. The periodic scalar removes mean q. A homogeneous p shifts ψ linearly and this common rate shift cancels between matched histories. Mean v is an unobserved constant flow in the rate comparison. The mean number perturbation is conserved. Even a nonzero divergence-free transverse w leaves δp=δq=δr=0 for matched data. These include co-motion w=0. A sparse zero observed rate contrast need not identify any one of these preparations, since the oscillatory witness returns to zero at a later mark.

At α=1 the density of the **coupled** solution has r−3p constant. The passive comparison still has −div w in its corresponding derivative. A convergence estimate from vacuum to low positive α makes no claim that α=1 represents vacuum. For α→0 with fixed smooth w and fixed T all terms in F03 vanish. At fixed spatial cutoff K≤K_max the density error is bounded by α(√3+T K_max)‖w_L‖_s. The same estimate can fail to shrink over times of order 1/α or when the admitted wave number grows comparably. For example fix j=1, take α=1/N and observe at NT with the same L as in F04. The product α κ NT=π√3 remains finite and the sine vanishes for integer N. On the other hand the first-gradient and rate errors satisfy F03 uniformly in time in the mathematical linear system.

The zero-frequency mode refers to a stationary relative velocity w. It need not have zero **spatial** wave number. Its divergence drives the secular density residual. A limit discarding ρn from the scalar current before comparing the two conserved currents would lose precisely that contribution. In the absence of a common initial preparation, rescaling w by 1/α can also erase the small coefficient in the forcing. Fixing f while reducing number density avoids changing the nominal clock law itself. At zero density a normalized fractional contrast requires the passive convention in F01.

**Next branch.** With a finite detector aperture and known initial relative current, identify which integrated density contrasts are uniformly O(α) in the aperture scale. Then compare a pressured stream under the same phase law. Both extensions need explicit detector or stress inputs.

## UTC log

- 2026-12-25 03:00:15 · Rechecked the variation sign and conventions in [R405](../R405/NOTES.md), [R406](../R406/NOTES.md) and [R407](../R407/NOTES.md). Retained the failed density estimate omitting α t div w. Chose matched *initial fields and velocities* in both histories, since holding q=αw only in the loaded preparation would confound the source with a changed initial field.
- 2026-12-25 03:02:23 · Replayed `.venv/bin/python -B experiments/R408/check.py` from root. PASS R408 F01-F05: forcing sign, shifted energy, modal bounds, density witness, dilute controls. R406 and R407 use the same minus sign in the scalar current. The uniform and nonuniform-limit arguments are additional proofs. Elapsed recording interval 128 seconds.
