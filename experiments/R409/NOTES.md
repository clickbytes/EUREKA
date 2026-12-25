# R409 · A second conserved stream leaves a second stationary velocity

[Plan](PLAN.md) · [Exact controls](check.py) · [Journal](../ORR/JOURNAL.md) · E-364 · conditional E1. Pinned dependencies in the plan. [Matter source](../R405/NOTES.md) · [single-stream coefficients](../R406/NOTES.md) · [bare field metric](../R401/NOTES.md). Use two populations coupled to **the same** trial field, unlike [R404](../R404/NOTES.md) with two independently variable scalars.

2026-12-25 UTC, 03:00. Initial suggestion: tune the weighted total density to cancel the previously identified stationary mode. Tested the relative flow at fixed weighted mean before treating the two species as one effective stream. The protocol anticipates derivative loss. This is a declared control.

## F01 · Two independent conservation laws

Use a flat patch with signature −+++, x⁰=t in metres, t=c times laboratory seconds, and a dimensionless φ with X=−g⁻¹(dφ,dφ)>0. Set H=√X in m⁻¹, n=−grad_g φ/H future unit timelike, and a positive dimensionless bulk coefficient C. In the trial action of [R405](../R405/NOTES.md) each element of species i=1,2 contributes −fᵢ∫H ds in units of ℏ, with ds=√(−g(dx,dx)) in metres. Take unequal or equal constant positive dimensionless fᵢ. Use two smooth pressureless populations with no number exchange, mean future velocities uᵢ²=−1 and positive rest number densities ρᵢ in m⁻³. Each species is monokinetic separately before any crossing within that species. Overlap between distinguishable species is allowed. No applied drives, gravity, pressure, dissipation, position-dependent couplings or other fields enter this comparison.

From fixed-path scalar variation and separate trajectory and number laws,

    div_g[(4C H³−f₁ρ₁−f₂ρ₂)n]=0,
    div_g(ρᵢ uᵢ)=0,       ∇_{uᵢ}uᵢ=−(g⁻¹+uᵢ⊗uᵢ)d ln H.

Here d ln H means dH/H. The first equation follows by multiplying the [R405 F02](../R405/NOTES.md) field residual by −1 using grad_g φ=−Hn. The two line populations contribute with the same sign. The divergence terms have units m⁻⁴ and acceleration has units m⁻¹. A conserved total number alone could hide conversion and would not give the second independent equation. Number tags are fixed through transport. A relabelling of both species along with their fᵢ and counters preserves the joint law. Launching the two species at different velocities changes the state.

Perturb around φ=A t with A>0 in m⁻¹, ρᵢ=ρᵢ₀>0 constant and both streams at rest. This solves every equation for every such density. Work on an interior patch or periodic spatial domain for coefficient controls. Write

    φ=A(t+εψ),       ρᵢ=ρᵢ₀(1+εrᵢ),      uᵢ=(1,εvᵢ)+O(ε²),
    p=ψ_t,     q=∇ψ,     wᵢ=vᵢ+q.

Here ε is dimensionless, ψ in metres and the other perturbations dimensionless. The velocities εvᵢ have physical speed units after multiplication by c. Work with the derivative at ε=0, for smooth perturbations on compact time intervals, and impose curl q=0. On a periodic domain use a single-valued periodic ψ and impose zero spatial mean for q. A spatially homogeneous p need not vanish. At fixed finite frequency and time the tangent data may be scaled small enough to preserve positive densities, timelike velocity and X>0. This does not turn a linear solution into an exact nonlinear history.

## F02 · Pull both currents into the common field equation

To first order H=A(1+εp), ∂⁰φ=−A(1+εp), ∂ⁱφ=εA qⁱ, n=(1,−εq). The time components of uᵢ have zero first variation from normalization. Thus

    rᵢ,t=−div vᵢ=div(q−wᵢ),       vᵢ,t=−∇p,
    q_t=∇p,                         wᵢ,t=0.

The variation of 4C H³−Σ fᵢρᵢ divided by 4CA³ is 3p−Σαᵢ rᵢ, where αᵢ=fᵢρᵢ₀/(4CA³)>0 and α=α₁+α₂. The spatial current also varies through n. Hence

    ∂ₜ(3p−Σαᵢrᵢ)−(1−α)div q=0,
    3p_t=div(q−α₁w₁−α₂w₂).

To audit the sign directly, a perturbation with p=q=0 and only v₁ nonzero has ρ₁,t=−ερ₁₀ div v₁ at first order. Its nonzero density term by itself would violate the scalar equation unless α₁ div v₁ vanishes or the other stream compensates. Replacing the sum of currents by their absolute values would discard the cancellation in F04.

For time-independent wᵢ take another time derivative, giving 3p_tt=Δp. The characteristic speed of the wave branch is c/√3 in SI. This does not control both species densities. For a common co-moving preparation w₁=w₂=0, q=−v₁=−v₂ and each rᵢ−3p is time independent by the same equations. This is a restricted set of initial data.

## F03 · Resolve the stationary relative mode

For α>0 define weights λᵢ=αᵢ/α, λ₁+λ₂=1 and set

    W=λ₁w₁+λ₂w₂,    D=w₁−w₂,      Q=q−αW,
    R=λ₁r₁+λ₂r₂,     S=r₁−r₂.

The inverse is w₁=W+λ₂D, w₂=W−λ₁D and r₁=R+λ₂S, r₂=R−λ₁S. The transformation is nonsingular for positive total weight. With constant weights, F02 becomes

    3p_t=div Q,        Q_t=∇p,        W_t=D_t=0,
    ∂ₜ(R−3p)=(α−1)div W,              S_t=−div D.

The curl constraint moves to curl Q=−α curl W. Q is a shifted auxiliary field and may have a transverse component. It would be an error to impose curl Q=0 for arbitrary preparations. For periodic data the first two equations conserve the nonnegative integral of 3p²+|Q|² by direct integration of 2 div(pQ). This control leaves S entirely unmeasured.

At fixed spatial position the relative velocity is D=v₁−v₂ because q cancels. Its stationarity follows directly from identical accelerations. A constant D or divergence-free D makes S stationary. Longitudinal relative motion creates a linearly changing species contrast. A single combined-stream ansatz would set D=0 before testing it.

## F04 · Test the tuned and generic branches

**Weighted branch.** Set D=0, W=∇χ with χ in metres a smooth periodic scalar, q=αW, ψ=αχ, p=0, R(0)=S(0)=0. This satisfies the gradient constraint, all particles have vᵢ=(1−α)W, and both density perturbations equal (α−1)t Δχ. At α=1 this **particular** secular term disappears. At α≠1 a nonzero Δχ gives growth. Mean density is conserved since each Laplacian integrates to zero on the torus. At α=1 the background scalar current vanishes while the linear equation still forces ∂ₜ(3p−R)=0. Dividing by 1−α would drop this equation at the very tuning under test.

**Counterflow branch.** For any α₁,α₂>0, including α=1, set W=q=p=0 and D=∇χ. Choose ψ constant and

    v₁=λ₂ D,      v₂=−λ₁ D,
    r₁=−λ₂ t Δχ,    r₂=λ₁ t Δχ.

Then λ₁v₁+λ₂v₂=0 and R=0 pointwise. Both first variations of the combined scalar source cancel: n is constant, and f₁ρ₁₀r₁+f₂ρ₂₀r₂=0. Each continuity equation is nevertheless active. The relative density S=−t Δχ changes. For f₁=f₂ and equal reference populations the perturbations have opposite equal amplitudes. Unequal sensitivities require the displayed weighted fractions. When f₁≠f₂, the unweighted total number perturbation is (−ρ₁₀λ₂+ρ₂₀λ₁)t Δχ, which need not vanish locally even though the **weighted** source does.

Use one nonzero periodic longitudinal mode on a box of length 2πL with L>0 metres, χ=L sin(Nx/L)/N for a positive integer N. Then D=cos(Nx/L) a₁ and S=(Nt/L) sin(Nx/L). Velocity amplitude is one before multiplying by ε. The density amplitude acquires the factor Nt/L. The ratio of their equal-order spatial Sobolev norms has the same factor because the sine and cosine at this frequency have the same norm. A one-derivative higher bound on D instead controls S(t)−S(0) by t times the corresponding divergence bound. This is the exact loss of one spatial derivative for that channel at t>0, in the specified linear variables. For physical seconds t_lab replace t by c t_lab. For a fixed finite set of N one can keep the perturbations small on the stated span by choosing εN t/L sufficiently small. No N-independent nonlinear lifespan follows.

The longitudinal principal matrix in variables (p,Q_x,W_x,D_x,R−3p,S) defined by ∂ₜZ=M∂ₓZ on the nonconstant plane-wave sector is

    M = [[0,1/3,0,0,0,0],
         [1,0,0,0,0,0],
         [0,0,0,0,0,0],
         [0,0,0,0,0,0],
         [0,0,α−1,0,0,0],
         [0,0,0,−1,0,0]].

The characteristic polynomial is λ⁴(λ²−1/3). The kernel at λ=0 has dimension two for α≠1 and three for α=1. The zero root has algebraic multiplicity four. Thus the tuned total removes one length-two coupling and retains another. A free acoustic equation with two transported densities would miss this obstruction. The conclusion concerns the first-order equal-regularity variables declared above. [R407](../R407/PLAN.md) treats the one-species estimate.

## F05 · Which detector sees the discrepancy?

At common release the test rate H ds/dt is A(1+εp) to linear order in the background chart. Species-specific counts per t are fᵢ A(1+εp)/(2π) under the trial phase law. The speed contribution to ds/dt is quadratic at rest. In the counterflow preparation p=0 for the entire linear history. A co-sampled rate and the weighted scalar density fail to see the growing difference. A tagged number-density contrast on a common laboratory slice would see it, given independent density calibration and velocity preparation. At linear order uᵢ⁰=1+O(ε²), so rest and lab number densities agree to the retained order. A resolved current would detect the initial velocity difference before density growth. Tracking the same marked particle through an inhomogeneous perturbation changes the first-order phase only through p evaluated on its unperturbed track since the background H is constant.

Holding the couplings fixed means moving the two species with transported tags is a relabelling only if all their physical identities, records and data are carried together. Replacing a single dust description with two experimentally indistinguishable and untracked tags cannot force a new measured contrast. The detector must actually separate the species. The chosen law provides no mechanism for binding, creating or reading physical clocks.

**Limits and rejected inference.** At zero frequency the divergences vanish. Smooth divergence-free modes remain stationary. If D is independently constrained to zero, tuning α=1 removes the weighted secular term in this restricted class. Equal gains or equal positive densities do not imply this velocity constraint. At ρ₂₀→0 the fractional contrast r₂ loses its number-density meaning at the exact vacuum edge. Removing that constituent returns [R406](../R406/NOTES.md). A vanishing coupling f₂ would destroy the assumed positive mass of that species and would require another particle model. At α=0 with both streams absent the scalar has its vacuum equation and there is no weighted inverse. At A=0 the regular timelike expansion is unavailable. At shell crossing or large perturbation the smooth pressureless premises cease to justify this inverse.

2026-12-25 UTC, 03:01. The attempt to cure the linear degeneracy by adding two weighted densities failed. At tuned total, the weighted variable lost its secular term, while the independent composition variable retained it. Recorded both admissible disturbances and the degeneracies.

**Disposition.** The added matter populations share the acoustic phase branch. Two separately conserved species preserve a longitudinal relative-flow ambiguity at every positive total coupling in the stated class. This is a conditional mathematical obstruction to inferring stability of all material records from a phase count. There is no empirical prediction or full nonlinear evolution result.

**Next branch.** At a common velocity preparation with independent tags, test whether an independently justified restoring stress for relative compression removes the S coupling. Then perturb the background alignment and check whether the equal-rapidity principal structure persists under small but finite drift. Either change would require new dynamics beyond the frozen model.

2026-12-25 UTC, 03:01:38. Exact source-sign, similarity, eigenvalue and two branch controls passed. Shared [R406](../R406/NOTES.md) uses the same fixed-background convention. The relative velocity proof is unchanged by normalization of the scalar current by a nonzero constant.
