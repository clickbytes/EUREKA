# R72 · T01/T03 exact singular constant-w control

**Status:** exact TOV solution on `r>0`, used only as a singular-center development control. It is not a regular star and does not meet the R72 regular-center assumptions.

## T01 · Self-similar TOV profile

In G=c=1 units take `eps=A/r²`, `P=w eps`, with A,w>0. The mass equation gives `m(r)=4πAr`; hence compactness is constant, `u=2m/r=8πA`. Substitution in the isotropic TOV equation

`P'=-(eps+P)(m+4πr³P)/(r(r-2m))`

reduces to `2w(1-u)=u(1+w)²/2`, so

`u=4w/(1+6w+w²)`, `A=w/[2π(1+6w+w²)]`.

The profile has `P,eps→∞` at r→0. For every w>0 it has `0<u<8/9`; if the dominant energy condition is also imposed, `w<=1`. The algebra solves TOV pointwise on every annulus `r>0`, but its centre has divergent density and no regular mass expansion `m=O(r³)`. It cannot be passed off as a regular stellar model.

The Newtonian pressure-route estimator is `m_P²=(8π/G) integral_0^R r^4(-dP/dr)dr`. Here `P=wA/r²`, so `m_P²=8π w A R²` in G=c=1 units. The true relativistic mass is `m²=(4π A R)²`. Therefore

`m_P²/m² = 4w/u = 1+6w+w²`,
`m_P/m = sqrt(1+6w+w²)`.

Restoring SI leaves the dimensionless ratio unchanged, with `u=8πGA/c⁴` and `m=4π A R/c²`. Equivalently, the exact TOV pressure correction factor is

`Q=(1+P/eps)(1+4πr³P/(mc²))/(1-u)=(1+w)²/(1-u)`;

for this solution `Q=1+6w+w²`, and `m²=(8π/G) integral r⁴(-P')/Q dr`.

SIRA documents the empirical lower-end guard `1/(1+2.6 w_max)` (and explicitly calls 2.6 fitted, not a bound). In this constant-w case it would assert `m/m_P >= 1/(1+2.6w)`. The true ratio is `1/sqrt(1+6w+w²)`. Comparing positive denominators,

`sqrt(1+6w+w²) > 1+2.6w` iff `0<w<5/36`.

Thus throughout `0<w<5/36`, including the DEC-compatible interval, the true ratio is **smaller** than the guard factor: the singular profile exceeds the proposed correction. At w=5/36 the factors agree; for w>5/36 the true ratio is larger. Example w=0.1 gives true ratio `1/sqrt(1.61)=0.788110...`, guard `1/1.26=0.793651...`. This is a mathematical discrepancy in a singular profile only. It does not by itself refute or validate the guard on regular stars; R72/T02 tests those separately.

## T03 · E9 lapse and boundary data

E9 states `d ln N = -dP/(eps+P)`. Since `P=wA/r²`,

`d ln N = [2w/(1+w)] d ln r`,
`N(r)=N(r_b)(r/r_b)^(2w/(1+w))`.

Only ratios on the matter annulus are fixed. As r→0, N→0 for every w>0, consistent with the singular centre and incompatible with a regular central lapse. At any finite cutoff `r_b`, E9 supplies no absolute N(r_b); it must be normalized by a specified exterior geometry and matching. Truncating this profile at r_b leaves `P(r_b)>0`, so direct matching to vacuum without a surface layer is not justified. Extending it indefinitely never reaches a zero-pressure surface and is not asymptotically flat. The pressure-derived lapse ratio cannot be continued through vacuum: there E9's matter integral ends, and the exterior lapse follows geometry/light/orbit information.

For an annulus `r1<r2`, `N(r2)/N(r1)=(r2/r1)^(2w/(1+w))`, equivalently `(P(r1)/P(r2))^(w/(1+w))`. This is independent of the unknown normalization. It is not the reading of an individual clock without the GR correspondence/equivalence-principle interpretation assumed by E9.

## Source comparison and scope

STO correspondence proof E9 uses the TOV identity to establish the ordered matter relation `d ln N=-dP/(eps+P)`; this calculation applies it exactly on r>0. SIRA `models.py` labels 2.6 empirical and `README.md` says only the upper end of the Newtonian pressure route is rigorous generally; its documented guard is not a theorem. The singular solution is therefore a stress test of extrapolating that fit, not a regular physical counterexample. No observation or stellar fit is claimed.

## Controls

`analytic_check.py` verifies the TOV substitution, compactness, true/pressure mass ratio, exact guard threshold, numerical example, E9 lapse ratio and central/boundary limits. It checks normalized identities at 50 digits and tolerance 1e-8.
