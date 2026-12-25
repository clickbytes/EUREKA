# R379 · Can a distant change of data reach a local detector?

E-334 · Conditional. [Plan](PLAN.md) · [check](check.py) · [field and detector](../R373/NOTES.md) · [journal](../ORR/JOURNAL.md). Base 01bd56b. Inherited source pins EUREKA cdbc600, STO 27f8d868ed16cc121bd908dd641cb5859611d6a4, time-matters 4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1. This is a local mathematical example within the R373 trial dynamics. Its field has no established coupling to physical STO matter.

**Progress, 2026-12-25 UTC.** 02:42:22 read the five targets. 02:43:38 chose a plane simple wave with two opposite gradient pulses. A single positive pulse would leave a change of scalar offset at infinity. The second pulse cancels that offset initially. Primary precedents for the characteristic method and the limitation from crossings are [Babichev, especially §§2–3](https://arxiv.org/pdf/1602.00735) and [Mukohyama, Namba and Watanabe, §II](https://arxiv.org/pdf/1605.06418). The normalization of X below follows R373. All propagation and existence claims used here are derived for this case. 02:44:40 completed the local construction. 02:44:56 `.venv/bin/python -B experiments/R379/check.py` passed. The domain restriction, smoothness and physical interpretation require hand review.

## F01 · Principal part

Take a flat representative g with signature (−+++), coordinates (t,x,y,z) in metres and t equal to c times physical time. The dimensionless scalar φ has X=−∂ᵃφ ∂ₐφ in m⁻². On X>0 set nᵃ=−∂ᵃφ/√X. Expand ∂ₐ(X∂ᵃφ)=0 to get

    Pᵃᵇ ∂ₐ∂ᵦφ = 0,     Pᵃᵇ = X gᵃᵇ − 2∂ᵃφ ∂ᵇφ = X(gᵃᵇ − 2nᵃnᵇ).

This equation has units m⁻⁴. In the rest frame of n the principal matrix divided by X is diag(−3,1,1,1). A covector (−ω,k) characteristic for this matrix has 3ω²=|k|². The signal speed in that frame is c/√3. The quadratic energy of the linearized equation at φ=At, A>0 constant in m⁻¹, is proportional to 3ψ_t²+|∇ψ|² for perturbation ψ. Multiplication by 2ψ_t gives its time derivative as div(2ψ_t∇ψ), a positive energy estimate for compact perturbations. At X=0 the division fails. No crossing of that boundary is needed.

## F02 · Exact reduction on one family of characteristics

For plane data write φ_t=H cosh r, φ_x=−H sinh r, H=√X>0, with dimensionless rapidity r. Put h=ln(H/A), D=cosh r ∂ₜ+sinh r ∂ₓ, E=sinh r ∂ₜ+cosh r ∂ₓ. Equality of mixed derivatives and current conservation, respectively, give

    D r + E h = 0,      3D h + E r = 0.

The combinations r±√3 h obey (D±aE)(r±√3 h)=0 with a=1/√3. Both slopes in the chosen coordinates are λ±=(tanh r±a)/(1±a tanh r), so 1−λ±²=(1−a²)(1−tanh²r)/(1±a tanh r)²>0. This agrees with F01 in the rest frame and preserves the metric causal cone as an upper speed bound.

Set r−√3 h=0 identically. Then H=A exp(ar), and r_t+λ(r)r_x=0 with λ=λ₊=tanh(r+artanh a). For initial profile r₀(ξ), define

    x = ξ + t λ(r₀(ξ)),       r(t,x)=r₀(ξ),
    J = ∂x/∂ξ = 1+t(1−λ²)r₀′(ξ).

For J>0 and bounded speed the map is an increasing bijection of the line. Implicit differentiation gives r_x=r₀′/J and r_t=−λr_x. The two first-order equations hold exactly. Their first equation makes the proposed derivatives a closed one-form, yielding a single-valued φ on the strip by integration, unique up to one additive constant.

## F03 · Smooth remote data and a finite time window

Fix L>0 metres, δ=1/100. Define b(s)=exp[−s²/(1−s²)] for |s|<1 and zero elsewhere. Every derivative tends to zero at the edges because an exponential beats each inverse power. For w=1/(1−s²)≥1 we have |b′|≤2w²exp(1−w)≤8/e<3, by maximizing at w=2. Put

    q(ξ) = δ[b((ξ+3L)/L) − b((ξ+6L)/L)],
    Q(r) = exp(ar) sinh r,     Q(r₀(ξ))=q(ξ).

The lobes are disjoint. Since Q′=exp(ar)(cosh r+a sinh r)>0 and Q tends to ±∞ at the respective ends, this determines smooth r₀ uniquely. On |r|≤1/10 both cosh r+a sinh r and exp(ar) are at least exp(−1/10). Thus Q′≥exp(−1/5)>4/5. Integrating out to ±1/10 proves |q|≤δ forces |r₀|<1/10, and then |r₀|≤5δ/4=1/80. Moreover |r₀′|≤15δ/(4L)=3/(80L).

Choose initial data

    φ(0,x)=−A ∫_{−∞}^x q(ξ) dξ,      φ_t(0,x)=A exp(ar₀(x)) cosh r₀(x).

Relative to φ=At both data differ only in −7L≤x≤−2L. The two equal integrals cancel. This is compact support along x. The uncut plane solution has infinite transverse extent. The detector at rest at x=y=z=0 initially has an unchanged open neighborhood. For 0≤t≤6L we have J≥1−18/80=31/40 and X=A²exp(2ar) stays strictly positive. This proves existence for the required strip without a general PDE existence assumption.

A finite laboratory version restricts the solution to the shrinking region 0≤t≤6L, |(x,y,z)|<8L−t. The data on its initial ball have bounded support relative to the background and the boundary moves inward at c, faster than the characteristics. For an extension with compact initial disturbance in all three directions multiply both deviations from the background by a smooth transverse cutoff χ, equal to 1 through transverse radius 8L, zero beyond 10L and |∇χ|≤4/L. For example take a smooth nonnegative unit-integral density on that interval by normalizing b((radius−9L)/L), and integrate its tail. On |s|≤1/2, b(s)≥exp(−1/3)>1/2, so the derivative bound holds. Initially |φ|≤2ALδ and |φ_x|≤Aδ before cutoff. After cutoff the spatial gradient norm is at most 9Aδ, whereas φ_t≥A exp(−1/10). This preserves X>0 initially. The explicit local solution matches those data on the ball. We make no existence claim through 6L for the exterior cutoff region or for a globally continued three-dimensional solution.

## F04 · Arrival and detector reading

The central characteristic ξ=−3L carries r*=Q⁻¹(δ)>0. It reaches the origin at t*=3L/λ(r*)<3√3 L<6L and t*>3L. Before t=2L the detector cannot have received any contribution from the support because |λ|<1. At t* use the R373 equal-step derivative measurement with matched gains, same local inertial detector and negligible backreaction. The two records are

    s_background = 0,      s_pulse = |∇φ|²/φ_t² = tanh² r* > 0.

For an exact lower bound, Q′≤exp(1/5)<5/4 on this interval, so r*≥4δ/5. Thus tanh²(1/125)≤s_pulse≤tanh²(1/80). All readings are dimensionless and independent of A. The central encounter can be identified by the maximum positive signed ratio −φ_x/φ_t during the first lobe. At fixed x=0, ξ decreases as t increases since λ>0 and J>0. No previously unknown amplitude calibration or absolute time origin is needed to compare baseline with this maximum. For δ=0 the solution is uniform, and the detector remains at zero. Dropping the differential spatial channel loses this particular ratio.

## F05 · Scope and failure modes

For two initial simple-wave profiles with |r₀′|≤3/(80L), the maps ξ↦x differ by at most t times the uniform profile difference because λ′≤1. Their inverses differ by at most 40t/31 times that difference. Consequently the evolved rapidities differ by at most (40/31) times the initial supremum difference up to 6L. The derivative of tanh² is bounded in magnitude by 2, yielding a response bound 80/31 in the same norm. This is finite-window stability within the simple-wave class. If each measured ratio s has absolute error ε, disjoint reading intervals are guaranteed by 2ε<tanh²(1/125) for the stated exact preparations. Outside this class neither arbitrary transverse perturbations nor matter couplings have been controlled.

Where r₀′<0 the factor J would eventually vanish at a finite positive t for that characteristic if the simple-wave expression continued. The earliest such crossing ends this classical proof. A dispersive completion, shocks, energy cost of a physical source and gravitational backreaction remain unspecified. Changing initial data is an intervention in a mathematical model. There is no assumed actuator in STO that prepares this field. A prescribed textured background could match a single observation. Repeated changes correlated with independently controlled initial data at fixed apparatus would challenge a response depending solely on an unaltered prescribed ray.

**Outgoing question.** Can a compact source in a finite earlier interval generate these data with an independently measured energy budget and zero change in final source momentum? For a right-moving pulse, include source recoil in the conservation test.

**Disposition.** A strictly timelike gradient, local causal propagation and a change of measured rest direction coexist on the explicit domain. The structural restriction alone neither supplies this trial equation nor fixes a physical detector response.
