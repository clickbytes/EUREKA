# R74 · T03/T04 pressure-derived compactness and layerwise enclosure

**Status:** conditional GR/TOV inequalities. Units below are G=c=1; restore factors in the definitions. No empirical status is claimed for any correction factor.

## Exact pressure identity and T03 self-bound compactness

For a static isotropic perfect fluid, `m'=4πr² eps` and

`-P'=(eps+P)(m+4πr³P)/[r(r-2m)]`.

Where `eps>0`, define `w=P/eps`, `eta=4πr³P/m`, `chi=2m/r`, and `C_TOV=(1+w)(1+eta)/(1-chi)`. This is the reciprocal of R70/T05’s pressure-integrand factor `Q_R70=(1-chi)/[(1+w)(1+eta)]`. Algebra gives

`m m' = 4πr⁴(-P')/C_TOV`,
`m²(r)=8π integral_0^r s⁴(-P'(s))/C_TOV(s) ds`.

The Newtonian pressure accumulator `m_N²(r)=8π integral_0^r s⁴(-P')ds` is an upper bound because `C_TOV>=1` for P>=0 and 0<=chi<1. Hence `chi(r)<=chi_N(r):=2m_N(r)/r` for r>0. This chi_N is pressure-computable; if `chi_N<1`, it gives the explicit denominator bound `1/(1-chi)<=1/(1-chi_N)`.

If density is nonincreasing outward, `m(r)=4π integral_0^r s² eps(s)ds >=(4π/3)r³ eps(r)`, so `eta<=3P/eps=3w`. Given an independently justified local cap `w<=wbar(r)`,

`C_TOV(r)<=cbar(r):=(1+wbar(r))(1+3wbar(r))/(1-chi_N(r))`,

provided `chi_N(r)<1`. Therefore a self-contained improved lower mass bound is

`m²(r)>=8π integral_0^r s⁴(-P')/cbar(s) ds`,

alongside `m²(r)<=m_N²(r)`. If the pressure-only test gives chi_N>=1, this argument supplies no finite qbar and makes no lower-bound improvement. It does not assert a trapped surface; it marks failure of this certificate.

At the regular centre, `m=O(r³)`, so chi→0. Directly from monotone P, `m_N²(r)<=8π P(0)r⁴`, hence `chi_N(r)<=2 sqrt(8πP(0)) r ->0`. This is a finite computable center bound using an upper interval for P(0), not division by r=0. The value chi_N(0) is defined by the limit 0.

## T04 · Finite monotone sensor layers

Let `0=r0<...<rN` and closed pressure intervals `[L_i,U_i]`. A monotone nonnegative profile is compatible only if each `L_i<=U_i`, `L_i>=0`, and `U_i>=max_{j>=i} L_j` for every i; adjacent checks alone are insufficient. Propagate feasible node bounds `ell_i=max_{j>=i}L_j` and `u_i=min_{j<=i}U_j`, and reject if any `ell_i>u_i`. Then every compatible edge drop is enclosed by

`d_i^- = max(0,ell_i-u_{i+1})`, `d_i^+=u_i-ell_{i+1}`.

If energy-density intervals `[e_i^-,e_i^+]` are supplied and density is nonincreasing, require `0<e_i^-<=e_i^+`; apply the same propagated interval-feasibility test (`e_i^+ >= max_{j>=i} e_j^-`). For point-sampled nonincreasing density, density throughout `[r_i,r_{i+1}]` is at least the outer-node lower bound `e_{i+1}^-`; set `wbar_i=u_i/e_{i+1}^-`. Preserve the distinction between point-sampled and whole-cell density lower bounds. If `e_i^-` is instead explicitly a whole-cell lower bound, it may replace `e_{i+1}^-`. For each annulus define a conservative pressure-only compactness cap from cumulative upper drops

`M_{N,i+1}²=8π sum_{j<=i} r_{j+1}^4 d_j^+`,
`chiBar_i=2 M_{N,i+1}/r_i` for i>=1.

For the center cell use `chiBar_0=2 sqrt(8π u_0) r_1`, from the center estimate above. These caps dominate chi_N throughout each cell; if any `chiBar_i>=1`, the layerwise lower correction is unavailable and the output must say so. Otherwise

`cbar_i=(1+wbar_i)(1+3wbar_i)/(1-chiBar_i)`, an upper bound on `C_TOV=1/Q_R70`.

A certified squared-mass enclosure at a sampled radius r_k is

`Mlo²(r_k)=8π sum_{i<k} r_i^4 d_i^- / cbar_i`,
`Mhi²(r_k)=8π sum_{i<k} r_{i+1}^4 d_i^+`.

Then `sqrt(Mlo²)<=m(r_k)<=sqrt(Mhi²)`. The lower bound uses the smallest radius weight and smallest allowed pressure drop, and the largest admissible reciprocal correction `C_TOV`; the upper bound uses the largest radius weight, largest drop, and C_TOV>=1. These interval-data endpoints need not be jointly attainable because neighboring sensor intervals share endpoint variables; they remain rigorous enclosures. Exact samples are the special case `L_i=U_i=P_i`, making drops exact. A zero lower drop simply contributes zero. If pressure intervals are inconsistent with outward monotonicity, reject rather than repair them.

If w caps or density lower bounds are missing, use only `m<=m_N`; the stated corrected lower mass cannot be certified. If nonincreasing density fails, replace `eta<=3w` with an independently proved eta cap; otherwise no qbar is available. If eps can vanish where P/eps is used, reject that layer or supply a separate limit argument. SI pressure has units Pa and eps J/m³ (same dimensions); `w,eta,chi,C_TOV,Q_R70` are dimensionless. Restore `m_N²=(8π/G) integral r⁴(-dP)` and compactness `2Gm/(rc²)`, with the TOV Q written using `P/eps`, `4πr³P/(mc²)`, and `2Gm/(rc²)`.

## Independent example

The check uses the exact regular constant-density Schwarzschild interior with compactness u=0.2 and R=1, plus exact and widened pressure samples. It independently evaluates the pressure accumulator and confirms the true enclosed mass lies inside the layerwise interval. The test is a conditional synthetic TOV profile, not observational evidence. Commands and numerical results are printed by the check.
