# R183 · Independent hand checks · 2026-12-23

[Plan](PLAN.md) b64a9d2. The [R181](../R181/review.md) inequality is a separate premise. Write q = b/a > 0, u = cos θ for colatitude θ, W² = q² + (1−q²)u² and W > 0. Use p > 0 and U = 3pV.

## F01 · Geometry and averaging

The meridian is (ρ,z) = (a sin θ,b cos θ). Thus dℓ = aW dθ and the outward normal in the radial and axial basis is (q sin θ,u)/W. The hoop curvature is the radial normal component divided by ρ. Differentiating the normal along the meridian gives

    κ_φ = q/(aW),   κ_s = q/(aW³),   dA = a²W sin θ dθ dφ.

Both curvatures tend to q/a at each pole and reduce to 1/a on the sphere. The disk integral π∫ρ² dz gives V = 4πa³q/3. The area is 4πa²∫₀¹ W du. In units 2πa² it equals 1 + q² asinh(√(1−q²)/q)/√(1−q²) below q = 1, and 1 + q² asin(√(q²−1)/q)/√(q²−1) above it. Both limits are 2.

Push N forward by each axial rotation and meridional reflection, and transform η by the same surface map. Weak force balance is linear and unchanged by these isometries. Averaging over the group preserves integrated energy and smoothness. The operator norm of the average cannot exceed the average of the norms, so the bound survives. Positive semidefiniteness survives as well. A meridional reflection fixing the point reverses the hoop direction and removes shear. This proves reduction for the infimum without asserting every equilibrium is symmetric.

## F02 · Tension and compression

With primes denoting meridional arclength derivatives, the equilibrium equations are

    n_s′ + (ρ′/ρ)(n_s−n_φ) = 0,    κ_s n_s + κ_φ n_φ = p.

Since (ρκ_φ)′ = ρ′κ_s, differentiation yields (ρ²κ_φ n_s)′ = pρρ′. Hence ρ²κ_φ n_s = pρ²/2 + C. Bounded tension at a pole forces C = 0. This derivation does not divide by ρ′ at the equator. The unique averaged solution is

    n_s = paW/(2q),    n_φ = n_s(2−1/W²).

The gap is proportional to sin² θ times a smooth factor, removing the apparent pole singularity of the principal directions. Compression occurs precisely where W² < 1/2. For q < 1/√2 the equatorial hoop average is negative, so no asymmetric tension-only solution exists. At equality the equator has zero hoop tension and is admitted by nonnegative tension.

## F03 · Energy integral

The three candidate magnitudes after multiplying by W and removing pa/(2q) are W², 2W²−1 and 1−2W². Their maximum is the second for W² ≥ 1, the first on [1/3,1], and the third for W² ≤ 1/3. The first occurrence of compression therefore does not switch the largest magnitude. The infimum ratio J = E_wall/U is the integral of this maximum over 0 ≤ u ≤ 1 divided by 2q². Using ∫₀¹ W² du = (1+2q²)/3 gives

    q ≥ 1               J = 2/3 − 1/(6q²)
    1/√3 ≤ q ≤ 1        J = 1/3 + 1/(6q²)
    0 < q < 1/√3        J = 1/3 + 1/(6q²) + (1−3q²)u₀/(3q²),
                         u₀ = √[(1−3q²)/(3(1−q²))].

The correction comes from integrating 1−3W² over [0,u₀], giving 2(1−3q²)u₀/3 before normalization. As a sign check, integrating the two tensions together uses 3W²−1 instead of the maximum and gives exactly U, as required by the affine dilation test.

## F04 · Attainment

The continuous maximum always gives an admissible η in the relaxed energy class. For q ≥ 1/√3 one smooth formula suffices on the entire surface, including the tangency at q = 1/√3. For smaller q, n_s+n_φ = pa(3W²−1)/(2qW) has nonzero derivative at each switching latitude u = ±u₀. Thus max(n_s,−n_φ) has a corner. Any smooth minimizer, even asymmetric, would average to a smooth η at the same energy lying everywhere above this maximum. By continuity its nonnegative excess would vanish identically, impossible at the corner. With ε > 0 in J/m² use

    η_ε = (n_s−n_φ + √[(n_s+n_φ)² + ε²])/2.

This exceeds the required maximum by at most ε/2, so the energy excess is at most ε Area/2. The smooth infimum is sharp. Where compression is forbidden and q < 1/√2 there is no admissible stress to approximate.

## F05 · Exact controls and limits

| q | J | check |
|---|---|---|
| 2 | 5/8 | equatorial hoop dominates |
| 1 | 1/2 | equal tensions |
| 1/√2 | 2/3 | first zero hoop tension |
| 1/√3 | 5/6 | equatorial magnitudes tie |
| 1/2 | 10/9 | u₀ = 1/3, correction 1/9, smooth infimum only |

As q tends to infinity J tends to 2/3 from below. As q tends to zero q²J tends to 1/6 + 1/(3√3). Total energy in units U is 1+J at the infimum. Near q = 1 the one-sided slopes are −1/3 and +1/3, giving a cusp. Globally J−1/2 ≥ |1−q⁻²|/6. Thus actual E_wall/U ≤ 1/2 + δ with 0 ≤ δ < 1/6 forces

    (1+6δ)^(−1/2) ≤ q ≤ (1−6δ)^(−1/2).

Both ends are attained for this δ in the smooth tension-only class. At δ = 1/6 there is no finite upper bound. This controls aspect ratio near the universal minimum, not size or proximity to an arbitrary shape-specific infimum.
