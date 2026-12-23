# R182 · Independent hand checks · 2026-12-23

[Plan](PLAN.md) 0a46c89. The surface integrals below use outward ν, B = dν, H = tr B/2. Write A for area and V for volume. The sign and wall law are those of [R181](../R181/review.md).

## F01–F02 · Two surface integrals

For Y = r−sν, tangential projection of the directional derivative gives ∇_v Y = v−sBv. Thus div_S Y = 2−2sH. The closed-surface integral vanishes, and ambient divergence of r is three. Consequently

    ∫sH dA = A,       ∫s dA = 3V.

In surface coordinates, Bᵢⱼ = −ν·∂ᵢ∂ⱼr is symmetric. At any point choose geodesic normal coordinates. The second derivatives of r there are normal, so differentiating Bᵢⱼ kills the term involving ∂ₖν and leaves −ν·∂ₖ∂ᵢ∂ⱼr. Mixed derivatives commute, giving ∇ₖBᵢⱼ = ∇ᵢBₖⱼ. Contraction yields div_S B = ∇_S tr B. Hence C = (tr B)Id−B is divergence-free. In principal directions its entries are the reversed principal curvatures, so div_S(CY) = tr C−s tr(CB) = 2H−2sK. Closure gives ∫sK dA = ∫H dA. Both sides have units of length. These identities require no sign assumption on s.

## F03 · Saturation and defect

The affine dilation test gives ∫tr N dA = 3pV. Equality E_wall = 3pV/2 forces each continuous nonnegative η−nᵢ to vanish. Testing tangential displacements against N = η Id gives ∇_S η = 0. Testing normal displacements φν gives 2Hη = p. For p > 0, η > 0 and H = h = A/(3V) by F01, with η = 3pV/(2A).

For any constant h₀ the two surface identities imply

    J = ∫s(H²−K) dA = ∫(H−h₀)(sH−1) dA.

Here H²−K = (κ₁−κ₂)²/4 and J has units of length. With s > 0 take h₀ midway between the extreme H values and δ = osc H. Then 0 ≤ J ≤ (δ/2)∫|sH−1| dA. If H ≥ 0 this gives J ≤ δA. Without that sign, use h = A/(3V), the s-weighted mean, and |H| ≤ h+δ to obtain J ≤ δ(A+3Vδ/2). Division by min s gives an unweighted bound only with control of that minimum. No step bounds δ by the wall excess.

## F04 · Rigidity and scope

For constant H, J = 0 forces B = h Id everywhere since s is positive. Then d(r−ν/h) = 0. Connectedness fixes a center O, not necessarily the origin. The image is open in the sphere by its full tangent rank and closed by compactness, hence is the entire sphere of radius R = 1/h. Here s = R+O·ν so |O| < R. The tension is pR/2, and E_rad = 4πpR³, E_wall = 2πpR³ and E_total = 6πpR³. The converse needs the actual saturating energy density. A round shape alone permits larger η.

At p = 0 saturation gives N = 0 and η = 0, allowing a nonspherical strictly star-shaped ellipsoid. Even for a purely geometric constant-H hypothesis, H = 0 is impossible on a closed surface by F01. If s changes sign the nonnegative-integral proof fails, which is not a counterexample to rigidity. Without connectedness the argument is componentwise. Disjoint separated balls can saturate with separate interior origins, but cannot share the stipulated positive-support origin. Nested outward spheres do not bound a single filled shell with the required outward orientations. An open patch retains conormal terms. A circular cylinder of radius R with η = pR has local 2Hη = p and s = R about its axis, yet needs rim traction. It is not a closed isolated competitor.

## F05 · Cap, shoulders and scales

Use the [R181 cap](../R181/review.md), writing ρ for cylindrical radius and W for the hoop curvature to avoid confusing it with H. Set t = ρ/(εR), W = (1+χ(t))/R and q = ρW, with χ smooth nonincreasing from 1 to 0 and flat near both ends. For 0 < ε < 1/4, q ≤ 2ε. Join the graph z′ = −q/√(1−q²) to the round north cap at ρ = εR. It has z ≥ R√(1−ε²) and ν = q e_ρ + √(1−q²)e_z. Thus

    s = ρq + z√(1−q²) ≥ R√[(1−ε²)(1−4ε²)] > 0.

The remaining sphere has s = R. The graph stays above the equator and each northern ray crosses the decreasing cap at most once. The pole and join are smooth since the inner patch is spherical and the outer collar unchanged.

The meridional curvature is q′ = (1+χ+tχ′)/R, hence H = (1+χ+tχ′/2)/R. The pole gives 2/R, the unmodified region 1/R. On the shoulder the derivative term cannot be dropped. Indeed (t²χ)′ is negative somewhere as t²χ returns to zero, so H dips below 1/R. Neither positivity of both principal curvatures nor convexity follows from star-shapedness. The tensions n_s = p/(2W) and n_θ = η = n_s(1−ρW′/W) satisfy n_s′+(n_s−n_θ)/ρ = 0 and q′n_s + Wn_θ = p even there. The cap area and energy excess are exactly

    A_cap = 2π ε²R² ∫₀¹ t/√(1−q²) dt,
    D = (πp ε²R³/2) ∫₀¹ (−t²χ′)/[(1+χ)²√(1−q²)] dt.

In these integrals q = εt(1+χ). The area lies between πε²R² and πε²R²/√(1−4ε²). The positive integral for D stays bounded above and away from zero for a fixed nontrivial cutoff. The height departure from the original sphere is at most 2ε²R/√(1−4ε²) by the slope bound, so the volume change is O(ε⁴R³). Dilation by λ = (V_round/V_cap-modified)^(1/3) restores volume. At fixed p multiply tensions and η by λ, sending D to λ³D and curvatures to 1/λ times their values. As λ tends to one, D tends to zero and osc H stays at least 1/(λR). The curvature defect J is O(ε²R) because the curvature gap tχ′/R is confined to the shoulder. This family disproves uniform curvature control even while its position and normal approach those of a sphere. It does not settle other notions of shape stability.
