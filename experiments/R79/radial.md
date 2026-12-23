# R79 · Historical RAR inverse and spherical effective source (T01–T02)

Frozen plan `experiments/R79/PLAN.md` at `e32a7d6499b28218ed8f5ed10ab6aeb675ea7dca`; execution checkout matches. Pinned mass-confusion source `81f9c6d0a154d31adfbe349c9c9fe3fd56e9613f`, C-0004/C-0005 and `analysis/scales.py`. Only `experiments/R79/radial.md` and `radial_check.py` changed; no commits.

## T01 · Exact inverse, elasticity and asymptotic limits

Use the historical fitted relation as given, with positive accelerations in SI:
`y=g_obs=g_bar/[1−exp(−sqrt(g_bar/g†))]`, where `g†>0`.
Let `u=sqrt(g_bar/g†)>0`. Then
`y/g†=F(u)=u²/(1−e^(−u))`.
The derivative is
`F'(u)=u e^u[2(e^u−1)−u]/(e^u−1)²`.
For `u>0`, `e^u−1>u`, so `2(e^u−1)−u>u>0`; therefore `F` is strictly increasing. Its endpoint limits are `F(0+)=0` and `F(∞)=∞`. Every `y>0` has exactly one positive inverse `u`, and hence the exact inverse is obtained by solving the monotone scalar equation and setting `g_bar=g†u²`. At `y=0`, define the continuous inverse `g_bar=0`; negative `y` is outside the positive-acceleration model. The monotone equation suffices for inversion. [R206/F02](../R206/F02.md) withdraws the unsupported assertion at f852b4d that no elementary expression exists.

The baryonic share is `g_bar/g_obs=1−e^(−u)` and the excess/dark share is `e^(−u)`. Equality occurs exactly at `u=ln2`, giving `g_bar=(ln2)²g†` and `g_obs=2g_bar`.

The logarithmic elasticity (slope in log-log coordinates) is
`η=d ln g_obs/d ln g_bar=1−u/[2(e^u−1)]`.
Since `u/(e^u−1)` strictly decreases from 1 to 0, `η` strictly increases from `1/2` to 1. The inverse log elasticity is `d ln g_bar/d ln g_obs=1/η`, ranging from 2 down to 1. Thus the inverse becomes relatively more sensitive as one moves toward low acceleration, though it remains one-to-one.

Small acceleration (`u≪1`):
`g_obs=√(g†g_bar)+(1/2)g_bar+g_bar^(3/2)/(12√g†)+O(g_bar²/g†)`.
Large acceleration (`u≫1`):
`g_obs=g_bar[1+e^(−u)+O(e^(−2u))]`, approaching the baryonic Newtonian value from above. These are limits of the fitted formula, not new fits. C-0004 calls the equal-share crossing a computed reformulation; it contains no information beyond the assumed one-parameter formula. C-0005 is marked **reported** and **known**: it records the 2016 reported sample (2693 points in 153 galaxies), `g†=1.20±0.02` random and `±0.24` systematic, in units `10⁻¹⁰ m/s²`, and about 0.11 dex scatter. This turn does not re-fit the sample or promote the fitted relation into a universal law.

## T02 · Equivalent spherical Newtonian source on a finite radial interval

Outside a finite baryonic point mass `M_b`, let `g_bar=GM_b/r²` and define
`r†=sqrt(GM_b/g†)`, `u=r†/r`.
If the given radial acceleration is interpreted *as if* it came from a spherical Newtonian enclosed mass, then

`M_eff(r)=r²g_obs/G=M_b/[1−e^(−r†/r)]`,
`M_excess(r)=M_eff−M_b=M_b/[e^(r†/r)−1]`.

Differentiation gives the equivalent effective density
`ρ_eff(r)=(1/(4πr²))dM_eff/dr`
`=M_b u e^(−u)/[4πr³(1−e^(−u))²] > 0`.
Its units are kg/m³; `M_eff` is kg. At small `r/r†` (large `u`), `M_eff→M_b` and the excess density is exponentially suppressed. At large `r/r†` (small `u`),
`M_eff≈M_b r/r†+M_b/2+…`,
`ρ_eff≈M_b/(4πr†r²)`.
Consequently `v_c²=r g_obs=GM_eff/r→GM_b/r†=sqrt(GM_bg†)` and `v_c→(GM_bg†)^(1/4)`. The extrapolated effective mass grows without bound, so this is not a finite total-mass halo if extended to infinity.

Interpret this only over a declared finite radial interval `r∈[r_min,r_max]`, with `r_min` outside baryonic support. The point-mass field is a spherical idealization; an observed disk need not have this density. The effective source is a Newtonian re-expression of the acceleration curve, not evidence that a dark-matter material density has been detected. Any weak-field use also requires the metric potential and finite domain to remain in its stated regime.

## Source review and literature screen

The pinned C-0004 is a **computed** claim, tagged **reformulation** and not compared; it uses the fitted formula and records the algebraic equal-share point. C-0005 is an **observation / reported** claim, tagged **known**, relying on source S-0001. The source record says its historical reading found the formula, sample, quoted parameter uncertainties and scatter in the original 2016 paper; the candidate explanations remain open. No later galaxy data or alternative interpretation is used here.

Screened 2026-12-21 for the 2016 radial acceleration fit. The original paper is indexed as [McGaugh, Lelli & Schombert, *Radial Acceleration Relation in Rotationally Supported Galaxies*](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.117.201101); a subsequent paper prints the same interpolating formula explicitly ([Lelli et al., *One Law to Rule Them All*](https://iopscience.iop.org/article/10.3847/1538-4357/836/2/152)). These support historical provenance only. R79's calculations are exact consequences of that formula and a spherical Newtonian interpretation, not an observational update.

## Independent controls and run record

`radial_check.py` uses mpmath 1.3.0 at 50 decimal digits. It checks inverse recovery, positive inverse domain, monotonic-elasticity endpoints, small/large asymptotic ratios, the equal-share crossing, positivity of effective density, and `dM_eff/dr=4πr²ρ_eff` at three radii. The SI example uses `M_b=10¹¹M☉`, `G=6.67430×10⁻¹¹ SI`, and `g†=1.20×10⁻¹⁰ m/s²`.

Command: `.venv/bin/python experiments/R79/radial_check.py`

```text
PASS monotone inverse, elasticity, limits and equal-share crossing
PASS spherical effective mass, density and far-field speed
equal-share gbar,gobs = 5.7654361670184171e-11 1.15308723340368342e-10
elasticity limits = 0.500000249999958333 1.0
low/high asymptotic ratios = 1.00000050000008333 1.0
SI M,rM,r=100rM,Meff,rho,v = 1.989e+41 3.32605656146e+20 3.32605656146e+22 1.99896157497e+43 4.30162362711e-26 200281.239102
asymptotic speed = 199781.577573
```

The far-field test at `100r†` differs from the asymptotic speed by about 0.25%, consistent with a finite but small `u=.01`. The exact mass-density derivative residuals are below `1e−35` relative. An initial derivative check asked for `1e−40` and encountered mpmath differentiation roundoff around `1e−38`; tolerance was relaxed to `1e−35`, still far tighter than the frozen `1e−8`. No source formula or fit was modified.

Coordinator review restored the positive factor e^u in the displayed derivative. The monotonicity and elasticity conclusions are unchanged.
