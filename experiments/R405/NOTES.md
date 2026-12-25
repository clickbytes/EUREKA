# R405 · A clock built from the gradient also sources the field

E-360 · Conditional mathematical control. [Plan](PLAN.md) · [check](check.py) · [journal](../ORR/JOURNAL.md). EUREKA 42e4c2d, development cdbc600, STO 27f8d868ed16cc121bd908dd641cb5859611d6a4, time-matters 4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1. The proposed coupling is an added trial hypothesis. No microscopic clock, universal matter coupling or new measurement is inferred.

**Progress, 2026-12-25 UTC.** 02:55:02 read the frozen protocol. 02:55:06 checked the parallel [R401](../R401/PLAN.md) and [R404](../R404/PLAN.md) plans. 02:55:17 rejected the simple claim that every nonzero clock coupling changes every background. A co-moving trajectory converts the first variation into endpoint data. A moving density profile tests the obstruction without multiplying singular fields. 02:56:14 completed the distribution and ensemble argument. 02:56:29 `.venv/bin/python -B experiments/R405/check.py` passed. The weak formulation, endpoint and smoothness restrictions are by hand.

## F01 · Test functional and domain

Use [R373](../R373/NOTES.md) in four spacetime dimensions, signature (−+++), coordinates in metres with t=c times laboratory seconds, dimensionless smooth φ, X=−g⁻¹(dφ,dφ)>0 and H=√X in m⁻¹. Assume nᵃ=−∂ᵃφ/H is future directed, so n·n=−1 and nᵃ∂ₐφ=H. For future timelike curves let ds=√(−g_ab dxᵃdxᵇ) and u=dx/ds. Fix g in the variations. In a bounded patch consider the dimensionless functional

    I = S/ℏ = C ∫ X² dV_g − Σᵢ ∫_{γᵢ} fᵢ(φ) H ds,

with C>0 and smooth positive dimensionless fᵢ. Constant fᵢ are the first control. Use compactly supported scalar variations, fixed particle endpoints and no collisions or self-gravity. Timelike gradients bounded away from zero on each compact variation support allow sufficiently small variations of either sign. Under g→Ω²g with all scalar fields unchanged, H→H/Ω and ds→Ω ds. Each term is invariant. The proposed magnitude of the phase in cycles is ∫fᵢ H ds/(2π). Detecting it as a stable periodic reading requires another input.

The corresponding [R392](../R392/NOTES.md) mass is mᵢ=ℏ fᵢ H/c in kg. Holding φ fixed during trajectory variation gives aᵃ=−(gᵃᵇ+uᵃuᵇ)∂ᵦln(fᵢH), with aᵃ=uᵇ∇ᵦuᵃ in m⁻¹. For constant fᵢ these are geodesics of Xg up to parametrization. The question is whether varying φ at fixed paths preserves the unsourced scalar equation too.

## F02 · Field variation, including the endpoints

Take δφ=ψ and write f′ for differentiation in its dimensionless argument. Direct differentiation gives δH=−∂ᵃφ ∂ₐψ/H=nᵃ∂ₐψ. The field term varies by −4C∫X∂ᵃφ∂ₐψ dV_g. The particle term varies by

    δIᵢ = −∫_{γᵢ} [fᵢ nᵃ∂ₐψ + fᵢ′ H ψ] ds
         = −∫_{γᵢ} nᵃ∂ₐ(fᵢψ) ds.

Define the scalar line distribution ρᵢ by ∫ρᵢ F dV_g=∫_{γᵢ}F ds for smooth compact tests F. It has units m⁻³. In weak form the full equation is

    4C ∇ₐ(X∂ᵃφ) + Σᵢ [∇ₐ(ρᵢfᵢ nᵃ)−ρᵢfᵢ′ H]
      = 4C ∇ₐ(X∂ᵃφ) + Σᵢ fᵢ ∇ₐ(ρᵢ nᵃ) = 0.

Each term has units m⁻⁴. The cancellation uses nᵃ∂ₐφ=H and retains the derivative of the density. A scalar variation reaching the patch boundary would also give the oriented surface term −4C∫ X∂ᵃφ ψ dΣₐ from the bulk action. At fixed particle endpoints ψ need not vanish unless imposed separately.

For u=n on a segment, δIᵢ=−[fᵢψ]_start^end. Thus an isolated segment beginning or ending within the patch can supply endpoint sources. For a worldline crossing the variation domain from boundary to boundary there is no contribution on that branch. More generally n=γu+w with γ=−u·n and w·u=0. Integration by parts along the path gives

    δIᵢ = −[γ fᵢ ψ]_start^end + ∫γ′ fᵢ ψ ds − ∫wᵃ∂ₐ(fᵢ ψ) ds,

where γ′=dγ/ds. On an isolated open subarc where w≠0, choose a test function vanishing on the curve with transverse differential along w and a nonnegative compact envelope. Such a function is obtained by multiplying a transverse linear coordinate in a local adapted chart by a bump and partitioning over a short arc. Then the final integral has a definite nonzero sign while the other terms vanish. This detects a derivative of a line distribution. Evaluating a smooth trial background against this distribution is legitimate. Substitution of an unknown singular self-field into H or n on the same curve is not justified by this calculation.

## F03 · Exact silent and nonsilent controls

**Co-moving branch.** Symmetry of the Hessian of φ and ∂ₐφ=−Hnₐ imply nᵇ∇ᵦnₐ=−(δₐᵇ+nₐnᵇ)∂ᵦln H. The projected derivative of ln fᵢ(φ) vanishes along n. Thus the aligned paths solve the particle equations for any such fᵢ. Along them H ds=dφ. Their phase integral reduces to ∫fᵢ(φ)dφ. Its derivative at fixed path has the endpoint property above. This reduction holds on aligned paths and cannot replace the original functional before unrestricted variations.

**Smooth ensemble.** To avoid a point self-field, consider a stream of noninteracting worldlines with conserved number current ∇ₐ(ρuᵃ)=0. Here ρ is the smooth rest number density obtained by summing line measures with transported labels, with no crossings in the example. It is fixed when varying φ at fixed paths. For u=n the matter source vanishes identically in an interior region. Constant ρ and constant n can also give zero source with u≠n. Alignment is sufficient and is not necessary for a smooth ensemble.

Use flat g, φ=At, A>0 constant in m⁻¹, and f constant. The bare scalar equation holds and every straight timelike path solves the test-body equation. Choose u=Γ(1,β,0,0) with 0<β<1 and ρ=ρ₀[1+ε sin(k(x−βt))], ρ₀>0, 0<ε<1, k>0 in m⁻¹, on an interior patch. Then

    ∇ₐ(ρuᵃ)=0,       f ∇ₐ(ρnᵃ)=−f β k ρ₀ ε cos(k(x−βt)).

The second expression is nonzero at the origin. A uniform density or a co-moving stream removes it. No conservation defect or fixed preferred background was required. The value −fβkρ₀ε rules out keeping precisely this φ for the coupled example. It predicts no specific perturbed solution. Diluting the ensemble ρ→λρ makes the residual O(λ) on each fixed smooth test. That weak limit alone supplies no bound on a solution error, especially near X=0 or a caustic.

## F04 · Universal and differential readings

For constants f_A,f_B the same trajectory gives a constant rate ratio f_A/f_B. No comparison of these two frequencies can recover H alone in an unspecified representative. For an explicit alternative take f_A=1 and f_B=exp(αφ), α≠0 dimensionless. At φ=0 the rates coincide. At φ=ln 2/α their ratio B/A is two. On the aligned branch the projected differential acceleration vanishes despite the varying ratio. For a common tilted u,

    a_B−a_A = −α(g⁻¹+u⊗u)dφ,

which is nonzero on X>0 unless u is parallel to n. These functions are admissible trial scalar couplings under the conformal change. They generally change additional internal symmetries such as φ→φ+constant. Such a shift symmetry of the matter action would need to be imposed separately. Neither alternative is deduced from STO's [model-specific S2–S4 statements](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/docs/theory.md#what-is-proved-in-this-repository).

## F05 · What remains missing

The opening invariance criterion permits both trial phase laws. The structural restriction requires accounting for all fixed and dynamical structures. Here the local direction is attached to variable scalar data and the field equations have to be checked with matter included. The coupled model has no dynamical gravity specified. Its ideal prescribed phase does not demonstrate a bound clock, a stable spectrum, a production mechanism, an independent reference, or uniqueness of the scalar. It also provides no basis for treating every material clock as reading √X ds. The X=0 limit makes n undefined and removes the positive mass hypothesis, so that limit cannot establish a lasting universal time standard.

**Next branch.** For the smooth stream, linearize the scalar and conserved number-flow equations together about a homogeneous solution. Check whether the time evolution stays hyperbolic, its characteristic speeds and whether the dilute limit converges on finite intervals. Retain the scalar source in that calculation.

**Obstruction.** With nonzero coupling the bare scalar solution survives exactly when Σ fᵢ∇ₐ(ρᵢnᵃ)=0 as a distribution, subject to the stated interior and endpoint conditions and the particle equations. The conserved stream witness violates that condition. A conformally invariant test action alone cannot establish the dynamics of a fundamental clock.
