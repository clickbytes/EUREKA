# R390 · Which time variable limits a drifting instrument?

[Plan](PLAN.md) · [Exact controls](check.py) · [Journal](../ORR/JOURNAL.md) · E-345 · conditional E1. Pinned dependencies in the plan. [Point protocol](../R377/NOTES.md) · [finite gates](../R382/NOTES.md) · [clock calibration](../R368/NOTES.md).

2026-12-25 UTC, 02:49. Initially tried applying the published radar curvature limit directly to the moving instrument's gain. A pullback test shows where this fails. Track both the independent internal clock and the special case where its own readout drives the drift.

## F01 · Specify the two seconds

Use [R377](../R377/NOTES.md) immediate echoes and a stable reference in symmetric radar coordinates. Let t be radar seconds, b(t) the dimensionless signed chart speed, |b|<1. Gate velocities are constant within each gate and may vary smoothly in gaps. Let h be the unwrapped test instrument reading in its nominal seconds. Introduce a strictly increasing internal age σ(t), in independently specified instrument seconds, and a dimensionless intrinsic log gain G(σ). The stipulated readout is

    r(t)=dh/dt=K(t) exp[G(σ(t))],    K=√(1−b²) exp[F(b)]>0.

Here F is the proposed residual speed response. The square root is the chosen divisor of the records. It does not supply a law for σ. The independent internal age could come from a separate calibrated counter. A different case is σ=h, treated explicitly below. Neither case warrants reading σ as proper time without a clock hypothesis.

At a point the paired echo contrast is z=ln[r/√(1−b²)]=F(b)+g(t), g=G∘σ. For twice continuously differentiable G,σ set q=dσ/dt>0. Direct differentiation gives

    g′=G_σ q,     g″=G_σσ q²+G_σ q′.

The second derivative includes a rate term even if G_σσ=0. All bounds below apply over the whole measured span including transitions. A point bound at the three coasting events does not constrain the interpolation error across the gaps.

## F02 · Does a bound on the internal rate suffice?

If |G_σ|≤S and q≤Q, the mean value theorem gives |g(t₂)−g(t₁)|≤SQ|t₂−t₁|. For spacings L=t₀−t₋>0 and R=t₊−t₀>0 retain w₋=R/(L+R), w₊=L/(L+R). With outer speeds equal, Δ=F(b₀)−F(b₋), and Z=z₀−w₋z₋−w₊z₊,

    |Z−Δ|≤SQ(w₋L+w₊R)=2SQLR/(L+R).

This control needs only a rate bound. It scales linearly for equal small gaps. If |q′| is unknown, the sharper quadratic bound need not hold. For example σ(t)=t+δ sin(ωt)/ω with 0<δ<1, ω>0 in inverse seconds, has 1−δ≤q≤1+δ and |q′| can reach δω. A common origin may be added to σ. Take G(σ)=Sσ. Then the intrinsic curvature is zero and |g″| can be arbitrarily large with q in a fixed positive interval.

Conversely |G_σσ|≤M alone controls no nonzero affine slope. Choose t∈[−T,T] with T>0, σ=t+t²/(4T) plus an arbitrary constant. Here q ranges from 1/2 to 3/2 and q′=1/(2T). The affine intrinsic gain G=K₁σ gives a symmetric midpoint residual −K₁T/4 at −T,0,T for arbitrary K₁ in inverse seconds. Even if the age map is known exactly this radar-weighted contrast rejects zero intrinsic curvature as a sufficient condition for cancellation.

If σ values are independently read at all three events, another estimator is possible. Replace L,R by L_σ=σ₀−σ₋, R_σ=σ₊−σ₀ and use these in the weights on the **same three z values**. Then the intrinsic curvature bound gives |Z_σ−Δ|≤M L_σ R_σ/2 directly by interpolation in σ. When G is affine this weighted point estimator cancels every slope. Only the time of interpolation changes. The derivative defining z remains per radar second. An affine relabelling of σ cancels from the weights. This estimator assumes σ gaps known independently or read from the instrument as described in F05.

## F03 · Time units and the rate convention

Use t and h in the same nominal time unit when taking the dimensionless log. With σ measured in s_B and t in s_A, S has units 1/s_B, M in 1/s_B², q in s_B/s_A and q′ in s_B/s_A². The product G_σ q′ has units 1/s_A² like G_σσ q². For σ̃=λσ+σ_c with λ>0, write G̃(σ̃)=G((σ̃−σ_c)/λ). Its first and second derivatives acquire factors 1/λ and 1/λ² while q and q′ acquire λ. Both terms in g″ are unchanged. If also t̃=μt, positive μ, the two terms in radar curvature divide by μ², canceled by the increase in LR. A nonaffine relabelling requires transport of the full derivative prior, including the additional slope term. Keeping its numerical curvature bound fixed under such a change describes a different instrument model.

A convention matters here. G was taken to multiply the predicted **rate per radar second** via exp G, as in R377. If a separate calibration defines dh/dσ=exp G(σ), the chain rule gives dh/dt=q exp G(σ). Relative to K the effective log drift is then G(σ)+ln(q/K) after using common nominal units. Its second derivative includes (ln(q/K))″. Even perfect control of G says nothing about that extra term unless q/K is known. A physical postulate dσ/dt=√(1−b²) would prejudge the kinematics if it were the same clock law being tested. If warranted independently for a different standard it gives q′=−b b′/√(1−b²), a separate requirement about the trajectory through the gaps.

## F04 · Pull a verified stability budget into the observed gates

Assume independently |G_σ|≤S, |G_σσ|≤M, 0<q≤Q and |q′|≤D on the closed interval covering every gate and the intervening gaps. The pullback gives

    |g′|≤V=SQ,    |g″|≤C=MQ²+SD.

These constants are in inverse radar seconds and inverse squared radar seconds. Both vanish from the curvature estimate if M=D=0. If only M=0 the term SD remains. A verified slope anchor |G_σ(σ_ref)|≤S₀ and age displacement ≤W seconds would give S≤S₀+MW by integration. A bound on curvature alone omits the affine mode.

At point readings |Z−Δ|≤C LR/2 follows by interpolating between endpoints as in R377. Add w₋ε₋+ε₀+w₊ε₊ for independent bounded log errors with exact time and velocity labels. One can also intersect the resulting interval with the rate envelope of F02. When S or Q is zero under the strictly positive rate model, Q=0 is inconsistent, while S=0 makes the intrinsic gain constant and cancels its drift exactly.

For equal coasting gates with half-width h_g>0 in radar seconds, set

    H(t)=ln[(1/(2h_g))∫_{−h_g}^{h_g} exp(g(t+w))dw].

The normalized weight inside the integral gives H″=⟨g″⟩+Var(g′). Across the window g′ lies in [−V,V] and has range at most 2C h_g. Bounding the squared distance to the middle of the smaller enclosing interval gives 0≤Var(g′)≤min(V²,C²h_g²). Thus for the finite-gate contrast Z_gate of R382,

    −[C+min(V²,C²h_g²)] LR/2 ≤ Z_gate−Δ ≤ C LR/2.

Here the gates are matched in **radar** seconds and the interpolation uses radar centers. As h_g→0 the variance allowance goes to zero. If q is constant through the entire experiment and G affine, H differs from g by a constant and equal widths cancel it. Choosing gates matched in σ while averaging the original radar-time counts would include the weight dt=dσ/q. The intrinsic point formula alone then gives no cancellation. These are conservative deterministic bounds, with no supplied empirical value for S,M,Q or D.

## F05 · When the clock under test labels its own drift

First distinguish a missing bound from missing knowledge of the actual age. Unknown arbitrary increasing σ and an affine gain G(σ)=σ/T give no finite point test in a strictly increasing witness. In seconds take t∈[0,2T], y=t/T and the observed function z(t)=2y. Let the track have speeds 0,b₁,0 at y=0,1,2 with b₁>0, for example b=b₁ sin²(πy/2) for the instantaneous protocol. The following two choices preserve every point observation, the trajectory and the integrated h increments:

    F₁(b)=0,              σ₁=T·2y,
    F₂(b)=d b/b₁,         σ₂=T[2y−d b(t)/b₁],     0<d<4/π.

The second rate is q₂=2−d(π/2)sin(πy)>0. Both age histories share the endpoint readings, both have zero intrinsic curvature and identical intrinsic slope 1/T, yet Δ is 0 or d. This ambiguity grows without bound if the baseline 2 is replaced by a sufficiently large number and endpoint calibration is left free. An even response variant uses F₂=d(b/b₁)² and d small enough for its age rate to stay positive. For finite coasting gates substitute a smooth speed profile with plateaus and bounded derivative, taking d times the maximal derivative of b/b₁ below the chosen reference slope. Pointwise equality of the rates then also preserves every finite gate. Reading σ independently at the middle would separate these alternatives. The arbitrary σ in this example is an unobserved independent age, distinct from h.

Now require σ to be the very unwrapped reading h. The missing-rate witness above no longer applies because the records now constrain σ. Instead the model obeys the feedback equation

    h′=K(t) exp[G(h)],    q=h′,    q′=q[(ln K)′+G_h q].

A pulse readout at the three events now supplies the age increments if the counter is unwrapped, and F02's intrinsic weights apply for point readings. The records alone do not ensure bounds on q and q′ *between* those events. For the control K=1 and G(h)=h/T with h(0)=0, differentiation of exp(−h/T) gives −1/T, so

    h(t)=−T ln(1−t/T),   q=1/(1−t/T),   g″=1/(T−t)²,     0≤t<T.

This has zero instrument-time curvature and unbounded radar curvature as t approaches T. It is an increasing ideal mathematical readout only on this open-ended interval. At radar times 0,T/4,T/2, z=0, ln(4/3), ln 2. Equal radar weights give ln(4/3)−ln 2/2 ≠0 since 16/9≠2. The h-based weights give zero exactly because z=h/T throughout. Thus using the wrong clock to state the curvature hypothesis can introduce an apparent signal even with stable material law. At t=T the function diverges. No continuation of the assumed gain model past this point is justified.

2026-12-25 UTC, 02:50. Corrected the initial inference that every unknown intrinsic-time model is unconstrained. When the measured counter is the age itself, its event readings supply extra information. Preserved the failed radar-weighted cancellation and the positive-rate obstruction with an unobserved auxiliary age.

**Next branch.** For σ=h and affine intrinsic log gain, integrate exp(−G(h)) dh=K(t)dt over each recorded gate and eliminate the gain slope from two outer windows expressed in actual h endpoints. Test if a third coasting interval recovers Δ without an external rate calibration. Then let the age counter wrap by one unknown integer cycle and revisit uniqueness.

2026-12-25 UTC, 02:50:53. The exact pullback, two age preparations, calibration units and self-driven singular readout passed. The finite-width bound uses the hand estimate of the normalized weighted variance.
