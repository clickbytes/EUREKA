# R530 · Curvature controls slope mismatch through kernel distance

E-487 execution of the frozen plan at `8819035`. Inputs R518–R519, R523, R525–R527 at `0489dc0`, and their upstream pins as named in the plan. This is a conditional analytical result. No observations, regression weights, or numerical searches were added.

## Definitions and dimensions

Let `Y(t)` be a dimensionless log reading at proper time `t`, with instantaneous rate `r(t)=dY/dt` in time⁻¹. A normalized nonnegative slope kernel `K(t)` has units time⁻¹, `∫K dt=1`, and reports `S_K=∫K(t)r(t)dt`, also in time⁻¹. Assume a global Lipschitz bound

`|r(t)-r(s)| ≤ Λ |t-s|`

on the full common interval under comparison; equivalently, if `r` is differentiable, `|Y''|≤Λ` almost everywhere. `Λ` has units time⁻². Mere differentiability of `Y` supplies no finite mismatch bound.

## AB1 · Kernel induced by a positively weighted discrete line fit

For distinct dates `t_0<…<t_{n-1}` and strictly positive weights `p_j`, fit `Y_j` by `a+S t_j` in weighted least squares. Define `p_Σ=Σp_j`, `t̄=Σp_jt_j/p_Σ`, and `D=Σp_j(t_j-t̄)²>0`. The slope is

`S=Σ c_jY_j`, with `c_j=p_j(t_j-t̄)/D`, `Σc_j=0`, and `Σc_jt_j=1`.

Writing each `Y_j=Y(t_0)+∫_{t_0}^{t_j}r(s)ds` gives the exact rate kernel

`K(s)=Σ_{j:t_j≥s}c_j`, for `t_m<s<t_{m+1}`.

On that interval this equals `Σ_{j≤m}p_j(t̄-t_j)/D`, which is positive: the prefix mean is strictly below the full weighted mean because all dates after `t_m` have positive weight. Its integral is `Σc_jt_j=1`. Equivalently the fit is a positive weighted average of adjacent secants, with interval weight `Δt_m K_m`. Thus arbitrary positive discrete weights induce a nonnegative normalized step kernel. If some weights vanish, first remove zero-weight dates; at least two distinct positive-weight dates are required for `D>0`.

## AB2 · Exact worst-case mismatch under a rate-curvature bound

For two normalized nonnegative kernels `K_1,K_2` on a common bounded interval `[a,b]`, set `F(t)=∫_a^t(K_1-K_2)(s)ds`. Since `F(a)=F(b)=0`, integration by parts gives

`∫(K_1-K_2)r dt = -∫ F(t)r'(t)dt`.

Consequently the exact supremum over all `Λ`-Lipschitz rates is

`sup |S_1-S_2| = Λ ∫_a^b |F(t)|dt`.

The upper bound follows directly. It is attained in the Lipschitz class by choosing `r'(t)=-Λ sign(F(t))` (with arbitrary values where `F=0`); integration gives a valid Lipschitz rate. The distance `W_1(K_1dt,K_2dt)=∫|F|dt` has units time. If `Λ=0`, the rate is constant and every normalized kernel agrees exactly. If `K_1=K_2` almost everywhere, the mismatch is zero for every rate, regardless of curvature.

## AB3 · Same-interval and translated kernels

On `[0,T]`, the endpoint secant kernel is `K_sec=1/T`. Continuous uniform least-squares regression with intercept has

`K_OLS(t)=6t(T-t)/T³`.

Both integrate to one. Their CDF difference changes sign at `T/2`; direct integration gives `W_1=T/16`. Hence the sharp curvature-only mismatch is `ΛT/16`, not zero. A rate with slope `r'=-Λ sign(F_sec-F_OLS)` attains this bound. This differs from R523's `3/2` factor, which bounds an OLS slope directly from uniform source and kinetic budgets; it is not the secant-to-OLS mismatch constant.

If the same normalized kernel is translated by `δ`, then `W_1=|δ|`: translating provides a coupling of that cost, and the difference of means gives the matching lower bound. Thus `|S_1-S_2|≤Λ|δ|`, attained by the linear rate `r(t)=r_0+Λt` with the appropriate sign. Signs of the rate and curvature do not alter the absolute bound; reversing the order of the two slopes reverses their signed mismatch.

## AB4 · What support alone does and does not provide

If the kernels are only known to be supported in finite intervals `I_1,I_2`, and one common curvature bound holds on their full convex hull, then

`W_1 ≤ D_sup = sup{|t-s|: t∈I_1, s∈I_2}`,

so `|S_1-S_2|≤ΛD_sup`. This support-only constant is sharp as a supremum when kernels may concentrate near the farthest endpoints. It can be much looser than the known-kernel `W_1` value.

There is no finite support-only conclusion if the intervals have unbounded or unknown separation, if their kernels are not normalized, or if no finite curvature bound holds over the full hull. In particular, a bound on curvature separately inside two disjoint windows does not control their rate offset: rates can be constant but different on each window and transition between them with arbitrarily large curvature in the unboundedly unconstrained gap. Cross-window timing therefore needs a global regularity premise.

## AB5 · R518 windows, with an explicit estimator limitation

Let `αdot(t)=d ln(α)/dt` be `Λ_α`-Lipschitz, with `Λ_α` in yr⁻². In the R518 constant-response model `L=A αdot-Kr`, if `r` is held constant (or set to zero to isolate the alpha contribution), replacing the Cs-window mean alpha rate by an optical-window mean produces

`|r_bias| ≤ |A| Λ_α W_1/|K|`.

The coefficient `A` is left symbolic, `K` must be nonzero, and the result is in yr⁻¹. It is a mismatch bound, not a measured correction.

For the **illustrative endpoint secants only**, the R518 intervals in MJD are Cs `[55479,58830]`, optical `[57527,59081]`, and extended optical `[57527,59900]`. The two uniform interval distributions are first-order ordered on each pair, so their exact `W_1` equals the midpoint separation: `2299/2` days = `2299/1461` yr (about `3.14716` yr), and `1559` days = `6236/1461` yr (about `4.26831` yr). Thus the corresponding symbolic bias ceilings are `3.14716 |A|Λ_α/|K|` yr⁻¹ and `4.26831 |A|Λ_α/|K|` yr⁻¹ when `Λ_α` is supplied in yr⁻².

If only support is known and the actual regression weights are unknown, the conservative distances are the farthest endpoint separations: `3602/365.25` yr (about `9.862` yr) and `4421/365.25` yr (about `12.103` yr). R518 explicitly labels its endpoints as illustrative rather than the papers' actual estimators; actual regression kernels and their weight conventions are not supplied here. Therefore neither the uniform-secant constants nor support bounds identify a correction to the published slopes. Any scale-rate inference additionally assumes the same `A`, `K`, sign convention, and field response across the windows; nonconstant `r` introduces its own kernel mismatch.

## Scope

All statements are deterministic consequences of normalized kernels and a stated rate regularity bound. R518 supplies the relevant date windows and warns that actual regression weights are needed; it does not supply `Λ_α` or those kernels. No experimental alpha curvature, clock correction, or physical drift is inferred.
