# R70/T01 and T05 · Pressure data, lapse and inverse mass

## Provenance and source review

R70 plan frozen at `30f7b79`; pinned inputs are STO `27f8d868ed16cc121bd908dd641cb5859611d6a4` (`proofs/correspondence.py`, E9) and SIRA `c3aba9c3d5674c2bb3574b4199a6ba1ce8501b3f` (`README.md` §profile; `models.py`; `research/notes/N32-regime.md`, N32). STO E9 states, for static isotropic matter, `d ln N = -dP/(ε+P)`. SIRA's Newtonian pressure inversion is `m_N(R)^2=(8π/G_N)∫_0^R r^4(-dP)` under the Newtonian spherical hydrostatic relation. Its code widens the lower pressure-route mass endpoint by `1/(1+2.6 w_max)` (where `w_max=max P_hi/(rho_lo c²)`). Crucially the code comment says 2.6 is fitted and “an empirical guard, not a bound”; N32 reports tests on polytropes, not a proof. The result below gives a separate exact TOV identity and says when a rigorous enclosure can be made. It does not retroactively certify SIRA's empirical factor.

A target-specific literature screen was run 2026-12-21 with queries “TOV equation pressure mass integral relativistic correction Newtonian pressure mass formula” and “Tolman Oppenheimer Volkoff equation dP/dr energy density pressure enclosed mass standard”. The [Max Planck lecture notes](https://www.mpe.mpg.de/~ste/lecture/notes-2024-12-09.pdf#page=116) display the TOV pressure equation as Newtonian hydrostatic balance times three correction factors; the [O2scl TOV documentation](https://awsteiner.org/code/o2scl-dev/html/tov_solve.html) gives the enthalpy differential `dh=dP/(P+ε)`. These support standard equation context, not novelty. Literature priority and empirical applicability remain unresolved.

## T01 · Exact lapse interval from pressure and layer-wise energy bounds

Take two radii a<b inside one static perfect-fluid matter region, with exact pressures `P_a>=P_b>=0`. Let `ε(P)` be positive and measurable. E9 gives

`ell := ln[N(b)/N(a)] = integral_(P_b)^(P_a) dP/(ε(P)+P)`.

The sign is positive: pressure falls outwards, so `N` increases outwards. If on each pressure layer `[P_{j,lo},P_{j,hi}]` the only density information is `0<ε_{j,-}<=ε(P)<=ε_{j,+}`, with ordered nonoverlapping layer endpoints covering `[P_b,P_a]`, then monotonicity of the integrand in ε gives the sharp enclosure

`sum_j ln[(ε_{j,+}+P_{j,hi})/(ε_{j,+}+P_{j,lo})] <= ell <= sum_j ln[(ε_{j,-}+P_{j,hi})/(ε_{j,-}+P_{j,lo})]`.

The upper/lower assignment is deliberate: larger ε slows the lapse change. The bounds are sharp in the plan's record class because choosing ε(P)=ε_{j,+} or ε_{j,-} throughout each layer attains the corresponding endpoint. Intermediate values are also attained by continuously interpolating ε between these endpoint profiles; the integral is continuous and monotone in that interpolation. This is a pressure-data result only. It does not assert global compatibility of arbitrary ε(P) with TOV, a regular centre, or an equation of state.

If only a normalized pressure shape is known but the pressure scale relative to the supplied energy-density scale is not, the lapse is undetermined. A common rescaling of both P and ε, including both pressure endpoints, leaves the lapse integral unchanged; rescaling P alone while holding ε fixed changes it. If only a local ratio `w(P)=P/ε(P)` is known, then `d ln N = -dP/[P(1+1/w)]` where P>0. Bounds on w(P) can be inserted monotonically; a constant w gives `ell=ln(P_a/P_b)/(1+1/w)`. At P=0 use the original ε+P form and require integrability. One pressure endpoint P=0 is allowed if ε has a positive finite lower bound on that terminal layer.

Units: P and ε are Pa, their sum is Pa, and ell is dimensionless. Invalid inputs include reversed pressure endpoints, nonpositive energy lower bounds, layer gaps/overlaps, or intervals that fail to cover the pressure range. Across vacuum E9 does not apply; a separate metric/geometry input is needed.

## T05 · Relativistic correction to the pressure-based mass inversion

For static spherical isotropic matter use areal radius r, gravitational mass `m(r)` (kg), energy density ε (J/m³), pressure P (Pa), and no horizon. The TOV and mass equations are

`m'=4πr² ε/c²`,

`P'=-(G_N/c²)(ε+P)(m+4πr³P/c²)/[r²(1-2G_Nm/(rc²))]`.

Eliminating dr gives the exact identity

`m(R)²=(8π/G_N) integral_0^R r⁴(-dP) Q(r)`,

`Q(r)=[ε/(ε+P)] [m/(m+4πr³P/c²)] [1-2G_Nm/(rc²)]`.

For P>=0, m>=0 and no horizon, `0<=Q<=1`, so the Newtonian pressure inversion overestimates (or in the zero-pressure/weak-field limit approaches) the exact relativistic mass: `m(R)<=m_N(R)`. This is the direction of the correction. Dimensions: `r⁴ dP/G_N` is kg²; Q is dimensionless.

For a rigorous lower bound, assume supplied bounds `χ(r)=2G_Nm/(rc²)<=χ_*<1`, `w(r)=P/ε<=w_*`, and `η(r)=4πr³P/(m c²)<=η_*` for r>0 in the integrated matter region. Then

`Q(r)>=q_*=(1-χ_*)/[(1+w_*)(1+η_*)]`,

so `sqrt(q_*) m_N <= m <= m_N`. If in addition ε(r) is nonincreasing outward, `m(r)>=4πr³ ε(r)/(3c²)` and `η<=3w`; therefore one may take `η_*=3w_*`, giving `m >= m_N sqrt[(1-χ_*)/((1+w_*)(1+3w_*))]`. This lower end is conditional on the independent compactness and pressure-ratio caps; exact sharpness for a globally self-consistent TOV star is not claimed. A pointwise constant Q=q_* profile would saturate the integral inequality, but need not solve TOV.

Comparison with the SIRA widening: if χ is ignored, the monotone-density conditional factor is `1/sqrt[(1+w)(1+3w)]`. The SIRA multiplier `1/(1+2.6w)` is no larger than it for all w>=0, since `(1+2.6w)^2-(1+w)(1+3w)=1.2w+3.76w²>=0`. Thus SIRA's multiplier is conservative relative to this particular pressure-ratio factor alone. But the exact GR factor also contains `sqrt(1-χ_*)`; SIRA's 2.6 multiplier has no compactness term. This comparison alone cannot establish a GR enclosure. For small w and χ, `sqrt(q_*)≈1-χ_*/2-2w_*`. R72 separately tests the empirical guard.

**R202/F01 amendment.** The original note at c6efa58 incorrectly ruled out a positive universal multiplier without an independent compactness cap and overlooked a bound on η without monotone density. The [integrated proof](../R202/F01.md) uses outward pressure decrease and a uniform cap W on P/ε to obtain η ≤ 3W and m ≥ m_N/√(1+16W+3W²) in the same regular no-horizon TOV domain. It also restores the minus sign in the T01 change to w above. The original pointwise estimate remains valid with its supplied caps.

Degenerate limits: P=0 gives Q=1-χ; the Newtonian equality additionally needs χ→0. In the formal Newtonian limit `w,η,χ→0`, Q→1. At a regular centre m~r³, ratios are interpreted by their finite limiting values. If ε vanishes where P>0, w is invalid and the stated ratio-bound form cannot be used; the exact Q identity still applies where ε+P>0.

## Verification

Run `.venv/bin/python experiments/R70/matter_check.py`. Exact SymPy controls verify layer integral/log signs, TOV elimination, dimensionless factor decomposition, bias direction, and the all-w inequality comparing the SIRA-style factor with the conditional pressure-only factor. Numeric examples check the layer endpoint envelope and compactness-corrected bound. These checks cover algebra and declared premises, not stellar model truth, SIRA's empirical fit, or global equation-of-state consistency.
