# R181 · Independent hand checks · 2026-12-23

[Plan](PLAN.md) 49c6de6. [R180/F05](../R180/review.md) supplies the spherical sign check. The local energy inequality is an added condition. All variations here are comparisons of static assignments with no material evolution law.

## F01–F02 · Sign, scale and saturation

Extend the tangential N by zero on the outward normal ν. The static momentum flux is p Id inside and −N on the sheet. Test its distributional divergence against A r with a cutoff equal to one near the body. For every matrix A,

    0 = p V tr A − (∫_S N dA):A.

Thus ∫_S N dA = p V Id and ∫_S(n₁+n₂) dA = 3pV = E_rad. Tensions in N/m are energies per area, so E_wall ≥ E_rad/2 and E_total ≥ 3E_rad/2. For a sphere of radius R, N = σ(Id−ν⊗ν), σ = pR/2. Averaging ν⊗ν gives Id/3. Hence the full tensor test passes, and η = σ attains both bounds. Without the added inequality one could formally assign η = 0 to this same stressed sheet. At p = 0, equality forces η = n₁ = n₂ = 0. No positive lower bound on wall energy follows in that branch.

## F03 · Signed controls

Write B = max(|n₁|,|n₂|), s = n₁+n₂, and δ = η−s/2. Since 2B = |s|+|n₁−n₂|,

    δ = (η−B) + |n₁−n₂|/2 + max(−s,0).

All terms are nonnegative. At η = B, the pairs (3,−1), (1,−3), (−2,−2) give δ = 2, 4, 4 respectively in matching units. The last case has zero anisotropy. A single compressive component does not imply a negative sum. If both tensions are nonnegative the last term vanishes. These are pointwise checks, not separately proposed closed equilibria.

## F04 · Local balance

Integration by parts on the closed surface gives div_S N = −pν. Smoothness and ∫δ = 0 force N = η(Id−ν⊗ν) everywhere with η ≥ 0. Taking the divergence gives ∇_S η − η(div_S ν)ν = −pν. Connectedness fixes η to a constant and η div_S ν = p. For p > 0 the constant is positive and the outward curvature sum is positive, equal to 2/R for the round witness. This step does not classify the shape. Radiation contributes zero negative trace, the sheet contributes E_wall + E_rad, and the complete static negative trace equals E_total. Separate lower bounds on two preparations cannot be subtracted as a lower bound on the change. Their excesses may differ arbitrarily.

## F05 · Area versus pointwise control

Let D = ∫δ dA. For λ > 0 the areas of {δ ≥ λ} and {|n₁−n₂| ≥ λ} are at most D/λ and 2D/λ respectively. The former bound also applies to η−B and max(−s,0). On the fixed sphere use η = σ + H[(1+cos θ)/2]ⁿ for integer n ≥ 1 and H > 0. Direct integration gives D = 4πR²H/(n+1), but max(η−σ) = H. The assignment preserves force balance. It leaves the tension gap identically zero, so it cannot disprove a pointwise tension claim.

### Separate equilibrium challenge when the shape may vary

Fix p,R > 0. Keep the sphere except for its northern cap at cylindrical radius r ≤ εR, 0 < ε < 1/4. Choose a smooth nonincreasing χ on [0,∞) equal to 1 near 0 and 0 near and above 1. Put t = r/(εR) and H(r) = (1+χ(t))/R. Prescribe the graph z(r) by

    −z′/√(1+z′²) = rH(r)

with height matched at r = εR. Since rH ≤ 2ε, integration is regular. Constant H near the pole gives a smooth spherical patch, and H = 1/R near the join recovers the original graph. The outward normal has radial component rH. The meridional and hoop curvatures are (rH)′ and H respectively, with outward sphere curvatures positive. On the cap set

    n_s = p/(2H),    n_θ = n_s(1−rH′/H),    η = n_θ.

They match the sphere smoothly and n_θ ≥ n_s > 0. The tangential divergence along the meridian is (dr/dℓ)[n_s′+(n_s−n_θ)/r] with ℓ arclength, and the bracket vanishes by substitution. The normal balance is (H+rH′)n_s + H n_θ = p. Thus the modified sheet still satisfies the same local equilibrium and energy inequality.

At any fixed t where χ′(t) < 0 the gap equals −pR tχ′(t)/(2(1+χ(t))²), positive independently of ε. It is uniformly bounded and supported on a cap of area at most πε²R²/√(1−4ε²), by integrating the graph area element. Consequently D = ∫|n_s−n_θ|/2 tends to zero without uniform isotropy. Volume tends to the sphere volume. If fixed volume is required, dilate each modified body by the cube root of the target-to-current volume ratio and multiply both tensions and η by that same factor. Curvatures scale inversely and pressure stays fixed. The factor tends to one, preserving the counterexample. No constitutive or stability claim is needed.
