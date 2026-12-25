# R391 · Choosing free probes for a local conformal test

[Plan](PLAN.md) · [Controls](check.py) · [Journal](../ORR/JOURNAL.md) · E-346. [R383](../R383/NOTES.md), [R385](../R385/NOTES.md) and [FR17](../../reconstruction/FR17.md) are parent constraints. Base cfd3ac4, EUREKA cdbc600, STO 27f8d868ed16cc121bd908dd641cb5859611d6a4 and time-matters 4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1. This is a conditional inverse problem in Lorentzian geometry. A prescribed free-fall law is a substantial premise.

**Result.** In a given conformal class, two independent common free directions at one event force the local derivative of the relative scale to vanish there. Exact coverage on a dense subset of a connected region selects one constant. Parallel free lines leave a time-dependent ambiguity. A single twisting geodesic family can also force constancy through differential consistency. The pointwise inverse has a sharp loss as the two probe velocities coalesce.

## F01 · What a detector can compare

Work on a connected open four-dimensional patch with a fixed event correspondence, signature −+++ and coordinates x⁰=ct,xⁱ in metres. Consider smooth candidate Lorentz metrics g and ĝ. Ideal tagged signals reveal the complete null cone at each sampled event. Launch massive test markers on marked worldlines with negligible backreaction. The measured inputs are their paths as unparametrized curves with their local tangent directions and second derivatives modulo tangential terms. An isolated velocity record cannot establish a second derivative. Sampling via neighboring marks presumes a chart and repeatability. Common free motion means each recorded timelike curve is a Levi-Civita geodesic for both candidates, allowing separate affine parameters. Forces, material sensitivities, torsion, multiple propagation cones and unknown path identifications lie outside this comparison until F05. No gravitational field equation or measured standard of proper seconds is used.

To see the conformal restriction, in a g-orthonormal basis substitute (1,±d) with |d|=1 into ĝ. Subtract the null equations. This gives ĝ₀ᵢdᵢ=0 for every direction, hence all mixed components vanish. Their sum gives dᵀĝ_space d=−ĝ₀₀. Testing each axis fixes all three diagonal entries. Testing the normalized sum of each pair of axes kills each off-diagonal term. The signature fixes −ĝ₀₀>0. Thus

    ĝ=Ω²g,    Ω>0,     ℓ=ln Ω,     w=grad_g ℓ.

Both metric representatives here use common units, Ω is dimensionless, w has components in m⁻¹ in a unit frame. On an open region of complete cones Ω is smooth from the ratio in any local timelike direction. A handful of sampled rays alone does not imply the complete-cone premise. From [R385 F01](../R385/NOTES.md), or substituting ∂ₐĝ_bc=Ω²(∂ₐg_bc+2g_bc∂ₐℓ) in the Christoffel formula,

    ∇̂_X Y−∇_X Y = X(ℓ)Y+Y(ℓ)X−g(X,Y)w.

For a null tangent K the difference at (K,K) is tangent to K. Reparametrization absorbs it. All unparametrized null geodesics therefore stay available for an arbitrary positive smooth Ω. Their affine rates are extra data. A change of chart carries the curves and both candidate metrics together. Changing the probe's physical acceleration changes the data.

## F02 · One congruence and an integrability exception

Let l=cτ be proper length under g, U=dx/dl with g(U,U)=−1, and P_U Z=Z+g(U,Z)U. This projector kills the tangent and keeps its spacelike rest space. In ĝ the normalized tangent is Û=Ω⁻¹U because dl̂=Ω dl. Apply the connection change and the product rule to obtain

    â = ∇̂_Û Û = Ω⁻² [∇_U U + 2U(ℓ)U + w − U(ℓ)U]
      = Ω⁻² [a + P_U w].

Both accelerations use inverse metres in their local unit frames. Multiply by c² for ordinary proper-acceleration units. For a common free curve this reduces to P_U w=0. One tangent erases the three spatial components in its rest frame. The component along U remains open pointwise. Reversing travel along the same unoriented timelike line gives the same projector. A null track cannot be divided by its own proper length.

An exact witness takes g flat, parallel worldlines of fixed x,y,z and Ω=exp(x⁰/L) on a bounded patch for an arbitrary L>0 in metres. Here w=−∂₀/L in components along the time axis and P_U w=0 at every point for U=(1,0,0,0). The proper lengths differ, while free paths and light incidence agree. Even one common normalization at x⁰=0 leaves the rest of that reading unfixed.

One congruence supplies extra information when neighboring paths are compared. Write U♭=g(U,·). The local constraint means dℓ=λ U♭. Exterior differentiation gives 0=dλ∧U♭+λdU♭. Wedging with U♭ forces λ U♭∧dU♭=0. Thus nonzero twist forces λ=0 wherever that three-form is nonzero. For example in a flat patch take

    U=(cosh(ky),sinh(ky),0,0),    k≠0 in m⁻¹.

Along each line y is constant and U has constant components, so a=0. The one-form is −cosh(ky)dx⁰+sinh(ky)dx. Its wedge with its derivative is k dx⁰∧dx∧dy, nonzero throughout. This pointwise family of different directions at different events suffices because the gradient being inferred must be exact. It supplies no second independent ray at a single point. A zero-twist free unit congruence has dU♭=0 locally since its purely spatial antisymmetric derivative is zero and contraction with U is the acceleration. On a small contractible neighborhood take U♭=dT. Then ℓ=f(T) passes for arbitrary smooth f. Global circulation and boundary conditions can restrict that construction.

## F03 · Two distinct timelike directions

At the same event suppose U and V are future unit vectors with U≠V. The kernels of P_U and P_V are the distinct timelike lines through U and V. Their intersection is zero. Therefore common free paths with these tangents force w=0 at that event. A constructive derivation is useful when the equations are approximate.

Form the bisector T and relative spatial axis N from the sum and difference, writing −g(U,V)=cosh(2χ)>1 with χ>0. Define C=cosh χ, S=sinh χ. Then

    T=(U+V)/(2C),     N=(U−V)/(2S),
    g(T,T)=−1,       g(N,N)=1,      g(T,N)=0,
    U=CT+SN,         V=CT−SN.

Here χ is half their relative rapidity, so the signed speeds in these axes are ±c tanh χ. Decompose w=pT+qN+z, z orthogonal to T and N. Use unit spatial axes E_U=ST+CN and E_V=−ST+CN, respectively orthogonal to the two observers. The measured model residuals, expressed in g units, are

    P_U w = r_U E_U + z,     r_U=−S p+C q,
    P_V w = r_V E_V + z,     r_V= S p+C q.

Therefore p=(r_V−r_U)/(2S), q=(r_V+r_U)/(2C), and z is the common transverse vector. With exact data a disagreement in the two transverse readings rejects the single-gradient account. None of these calculations involves an assumed proper-time equality between the two candidate metrics. Computing curvature relative to g already requires a specified smooth metric representative and a local track calibration.

If w=0 on a dense subset it vanishes throughout the patch by continuity. Integrate dℓ=0 along piecewise smooth connecting curves. A connected open manifold is path connected, so Ω is a single positive constant on that region. A constant factor preserves every Levi-Civita connection and all unparametrized paths. Independent calibration of one proper interval or a physical density law as in R383 can choose the constant. Disconnected components have separate freedoms.

## F04 · Exact conditioning and holes in coverage

**Measurement norm.** Bound each model's orthogonal path mismatch as a vector norm in the probe rest frame of the chosen representative. In detail the geometric difference is Ω²â−a=P_U w. If a probe is known g-free, |P_U w|_g=Ω|â|_ĝ. Converting a stated bound in the other representative therefore needs a known local Ω allowance. Alternatively supply an error budget directly on P_U w computed using the same baseline proper length for the two connections and projecting out the tangential difference. A clock-law-independent common acceleration error in m/s² does not follow from null incidence.

Stack the two three-component residuals with their ordinary spatial Euclidean norms. Use the positive coordinate norm ‖w‖_T²=p²+q²+‖z‖², equivalent to g(w,w)+2g(w,T)² in the bisector frame. Lorentzian g(w,w) alone can vanish for a nonzero vector, so it cannot quantify stability. The exact sum is

    ‖P_U w‖² + ‖P_V w‖² = 2 S²p² + 2 C²q² + 2‖z‖².

The singular values of this four-to-six map are √2 times S,C,1,1. Thus the Euclidean condition number is C/min(S,1) for χ>0 and the smallest singular value is √2 min(S,1). At S=0 one component is unresolved, while the other three remain visible with singular value √2. In 1+1 dimensions the two transverse columns are absent and the smallest singular value is √2 S. If the measured transverse residuals differ, equal-weight least squares uses their mean. The exact dual-error inverse for independent per-probe balls of radius ε in m⁻¹ gives

    ‖w_est−w_true‖_T ≤ ε/min(S,1)      in 3+1.

Indeed the stacked noise norm is at most √2 ε. For S≤1 take opposite longitudinal errors, each of magnitude ε, so only p changes. For S≥1 take identical transverse errors of magnitude ε. Both attain the bound. Two indistinguishable admissible gradients can differ by twice the radius. In particular with a claimed zero residual at each probe this is the sharp maximum norm of a hidden gradient. The result is local and assumes exact velocities and known axes. A common rotation of the lab descriptions transports the frame T and the error criterion together. A physical restriction to a particular laboratory calibration would use its own norm.

**Dimensioned control.** Take χ=ln 2, yielding C=5/4, S=3/4. The signed bisector speeds are ±3c/5 and the invariant relative speed is 15c/17. The condition number is 5/3. With each rest-space error at most 3×10⁻²⁰ m⁻¹, the sharp uncertainty of the gradient in this norm is 4×10⁻²⁰ m⁻¹. That is a constructed tolerance. It would require an acceleration budget of about 2.70×10⁻³ m/s² in the specified matched representative. As χ shrinks the amplification behaves as 1/χ. When S≥1 the absolute inverse norm for the stated separate errors reaches its transverse floor, although the ratio of largest to smallest singular value grows with C. Nearly lightlike coordinate speeds in a laboratory can still have small relative rapidity. A null detector has no unit timelike rest frame.

**Coverage test.** On a bounded flat box in coordinates (x⁰,x¹,x²,x³) with each coordinate in (−2L,2L), let all measured probe segments lie in x²=0, including many distinct velocities in the plane. Put ℓ=λ(x²/L)², where x² inside the parentheses denotes the **second spatial coordinate**, L>0 m, λ≠0 dimensionless. Its complete gradient vanishes on the measured plane, so every marked free segment there remains free after rescaling. At x²=L the scale ratio is exp λ. More generally, an unobserved open ball supports a smooth bump in ℓ with zero value and zero derivative on every sampled trajectory outside it. This establishes that finitely many isolated crossings generally leave gradients elsewhere undetermined for arbitrary smooth metrics.

For a conditional extension equip the region with the positive metric h_T=g+2T♭⊗T♭ from a chosen smooth unit timelike field T. Suppose the h_T covariant derivative of w has operator norm ≤K m⁻², there is a measured two-direction site within h_T path distance d metres of every point along a comparison path, and the site's bisector equals the assigned T there. If all sites have S≥S_min>0 and individual residual bounds ε, parallel transport with the h_T metric and integration give

    ‖w‖_T ≤ ε/min(S_min,1) + Kd,
    |ln[Ω(final)/Ω(initial)]| ≤ D[ε/min(S_min,1)+Kd]

on a comparison path of h_T length D metres. In the last step g pairs as a norm-one bilinear form in an h_T-orthonormal bisector frame. Transport uses the positive metric connection. Boundary access or a geodesic segment between samples must keep the integration path inside the stated domain. The bound assumes a supplied regularity estimate throughout, not a differentiation of noisy isolated marks.

## F05 · How a material law can mimic a geometric scale

Drop the free-fall premise. In a flat chart choose Ω=exp(x¹/L) on a bounded domain. A stationary g-free track has U=∂₀ and w=∂₁/L. Its ĝ acceleration is Ω⁻²∂₁/L, with ĝ-norm 1/(ΩL) in inverse metres. Applying a matching external transverse force per inertial mass c²/(ΩL) allows the same marked track. A single prescribed support tuned to one speed would not generally reproduce the entire velocity family.

There is an exact material ambiguity even for every timelike track arising from a point action. Start with S_body=−mc∫dl in g for a positive constant mass m. In ĝ assign m̂=m/Ω. Then

    −c∫m̂ dl̂ = −mc∫dl.

The integrands agree for every timelike trial path with fixed marked endpoints. Therefore stationary paths coincide. Varying a positive mass function in a general representative gives a=−P_U grad ln(m/m_ref). This follows by varying −mc√[−g(ẋ,ẋ)] with respect to the path. On a g-free curve, grad_ĝ ln(m̂/m_ref)=−Ω⁻²w and P_Û uses the same mixed projection. The resulting material acceleration is exactly the one required above for every incoming direction. In ĝ the same curves obey a scalar force law. Calling them metric free fall for that representative would insert an extra assumption. In common units an independently fixed mass and absence of such forces would exclude this compensation.

This matters for [FR17](../../reconstruction/FR17.md), which makes a shared metric conditional on the coupling class and excluded interactions. It also distinguishes a fully transported description under a common change of units from a comparison of different matter laws in one fixed unit system. Null and pulse data can preserve their readings under the inverse material rate change in R385. The point-particle example does not by itself supply a field equation for the material scale, a stress conservation law for a coupled field or a spectral response for any clock.

**Next branch.** Under known common free paths and one controlled independent material standard, which clock comparisons determine the residual constant? Remove the exact speed calibration and derive how perturbing both rapidities and axes changes the smallest singular value. A different branch could test an allowed class of composition-dependent scalar charges using FR17.

## Source and terminology checks

- [Ehlers, Pirani and Schild (1972), accessible republication in 2012](https://doi.org/10.1007/s10714-012-1353-4). The [republication front page](https://bpfoundations.org/plans/ehlers2012.pdf#page=1) confirms authors, title, pages and original attribution. This fixes the historical comparison between free-fall and light data. Only bibliographic scope is used here.
- [Matveev and Trautman, 2013](https://arxiv.org/abs/1302.2329), abstract and [published description](https://link.springer.com/article/10.1007/s00220-013-1850-7). A compatible conformal and full projective structure yield a metric up to constant scale in their problem. Our detector begins inside a smooth metric conformal class and compares selected timelike directions. It assumes Levi-Civita free fall in both candidates.
- [Matveev and Scholz, 2020 preprint](https://arxiv.org/abs/2001.01494), abstract. Light-cone compatibility with a projective class can give a Weyl structure. A general Weyl connection need not be the Levi-Civita connection of a conformal representative. The additional representative assumption in F01–F03 is therefore substantive.

This is a restricted derivation with explicit probe conditioning. The source check does not establish historical priority for any sample count or error bound.

## UTC log

- 2026-12-25 02:50:41 · Read the frozen question while closing R387. Retained the failed inference from unmoved null paths to fixed scale. Checked the EPS reprint front matter, Matveev–Trautman compatibility abstract and Matveev–Scholz distinction concerning Weyl structures. Compared with [R385](../R385/NOTES.md) and [FR17](../../reconstruction/FR17.md).
- 2026-12-25 02:52:00 · Derived the bisector projection via local equal-and-opposite rapidities. A preliminary estimate using the Lorentz square alone failed on a nonzero null gradient. Replaced it with a named positive norm. Separated pointwise rank from twisting-congruence integrability.
- 2026-12-25 02:54 UTC · First replay `.venv/bin/python -B experiments/R391/check.py` from repository root failed at line 34 comparing factored and expanded longitudinal projections by structural equality. Switched to reduced differences. Second run failed at line 37 on structural comparison of scaled projected vectors. Replaced that comparison with a simplified zero vector. Third run passed. PASS R391 F01-F05: null control, twisting congruence, bisector, sharp bounds, force compensation. The projection algebra and conditioning examples are checked exactly. The coverage and free-body assumptions require independent physical input.
