# R66/T04 · Minimum proper time under a proper-acceleration cap

**Status:** DERIVED, conditional on the frozen one-dimensional model. This file is independent work; no shared manuscript or registry was changed.

## Statement and notation

Let `a=alpha_max>0`, `T>0`, `0<=w<=C` (allow `C=∞`), and let `w:[0,T]->[0,C]` be absolutely continuous, `w(0)=w(T)=0`, `|w'|<=a` a.e. Define

`v(w)=w/sqrt(1+w^2/c^2)`, `h(w)=1/sqrt(1+w^2/c^2)`, `g=1-h`.

The prescribed forward displacement is `D=integral v(w(t))dt`; proper time is `tau=T-integral g(w(t))dt`. Thus minimizing tau is maximizing the clock deficit J. Units: w and a are m/s and m/s², v is m/s, D is m, h,g dimensionless, tau seconds.

## Occupation bound and sharp optimizer

Let `W=max w`. The occupation measure is `mu(E)=measure{t:w(t) in E}`. For any continuous nonnegative test function `phi` supported in `(0,W)`, take an absolutely continuous primitive `Phi'=phi`. The chain rule and `|w'|<=a` give `integral phi(w(t))dt >= (1/a) integral |d Phi(w(t))|`. A path from 0 to W and back to 0 has total variation of `Phi(w)` at least `2 integral_0^W phi(y)dy`. Thus `integral phi dmu >= (2/a)integral phi dy`; by the characterization of measure domination, `mu >= (2/a)dy` on `(0,W)`. This also handles nonmonotone profiles and extra crossings. Consequently define

`A(W)=(2/a) integral_0^W v(y)dy`, `B(W)=(2/a) integral_0^W g(y)dy`.

Then `D>=A(W)`, `T>=2W/a`, and after removing this compulsory ramp occupation the residual mass is `R=T-2W/a` and residual displacement `d=D-A(W)`.

As a function of `v`, `g=1-sqrt(1-v²/c²)` is convex on `[0,v(W)]`, with `g(0)=0`. Its graph lies below the endpoint chord: `g(y)<=r(W)v(y)` where `r(W)=g(W)/v(W)` (take `r(0)=0` by limit). Thus

`J <= B(W)+r(W)[D-A(W)] =: Q(W)`.

Equality is attainable: use the maximum-slope ramp `0->W`, a plateau at W of duration `d/v(W)`, a maximum-slope ramp `W->0`, and rest at zero for the remaining time. It is feasible exactly when

`W<=C`, `2W/a<=T`, `A(W)<=D<=A(W)+(T-2W/a)v(W)`.

This is the promised single clipped pulse with optional initial/final zero-speed dwell. Any placement of the zero dwell is equivalent. The lower bound `A(W)` is strictly increasing, so feasible W values have an upper endpoint `W_*`; equivalently choose the largest W satisfying the displayed inequalities. This set is nonempty iff the original trip is feasible; the full envelope `min(at,a(T-t),C)` establishes feasibility exactly for `D<=Dmax=integral_0^T v(min(at,a(T-t),C))dt` (and `D>=0`). For D=0 take w=0.

For `D>A(W)`, differentiation gives `Q'(W)=[D-A(W)]r'(W)>=0`; the terms `B'` and `-rA'` cancel. Here `r'(W)>0`, since `g/v=(1-h)/v = v/[c²(1+h)]` increases strictly with v, and v increases with W. If `D=A(W)` the derivative is zero. Therefore a global maximum is attained at the largest feasible W, and the construction above gives the minimum proper time, not merely an infimum:

`tau_min = T - B(W_*) - [g(W_*)/v(W_*)][D-A(W_*)]`.

At W*=0 or D=0 interpret by continuity; D=0 gives tau=T. If C=∞ all formulas remain finite for finite W. A finite C must be strictly subluminal in the source speed variable (equivalently any finite w cap maps to v<c).

This proves split pulses cannot improve the objective: every admissible profile with peak W has J<=Q(W)<=Q(W_*), while the one-pulse profile attains Q(W_*). Extra ramps in split pulses only add compulsory positive occupation and cannot evade the chord bound.

For completeness, all proper-time values between the maximum and minimum are attainable at fixed feasible D. Let `w_max(t)=min(at,a(T-t),W)` be the clipped maximum-proper-time profile from T03, with its threshold W chosen for D. Let `w_min` be the minimum-time profile above. For `0<=lambda<=1`, `z_lambda=(1-lambda)w_min+lambda w_max` respects endpoints, cap and Lipschitz bound. Since v is increasing and concave on nonnegative w, its displacement is at least the same convex mixture of endpoint displacements, hence at least D. Multiplying `z_lambda` by a scalar `s in [0,1]` continuously reduces displacement from that value to zero; choose s to restore D. The resulting profile continuously connects the extrema (at lambda=0, s=1); proper time varies continuously. This interval statement assumes D>0; D=0 has only rest.

## Independent control

The check script uses normalized c=a=1 and T=2 for the clipped-pulse and split-pulse comparisons. It checks the velocity identity, formula for r, and monotonicity of r. It checks the optimizer's displacement/time and evaluates a split pulse with two triangular lobes against the bound. At D=2A(.2), the split pulse has tau=1.9947604414 while the one-pulse optimizer has tau=1.99261187586. The 50-digit quadrature residual tolerance is 1e-8 normalized (identity residual checks are tighter). This is a finite control, while the occupation/chord argument supplies the global proof.

## Failed route retained

A first thought was to invoke convexity of `g` directly in w. That is not valid globally: `g''(w)` changes sign. The proof instead uses convexity as a function of v, whose second derivative is `1/[c²(1-v²/c²)^(3/2)]>0`, plus the monotone ratio `g/v`. No result is based on numerical sampling.

## Provenance and limits

Uses the frozen R66/PLAN.md assumptions and P017@1/F04–F05 as prior context; those are not treated as proof of this acceleration-constrained extremum. No external sources were consulted in this branch. This does not cover reversals, transverse motion, non-flat spacetime, acceleration bounds other than proper acceleration, or an endpoint speed different from zero.

Coordinator correction: the initial interval proof referred to the full reachable envelope at the maximum end. That envelope generally has distance Dmax rather than D. The fixed-distance clipped profile from T03 is the correct endpoint of the interpolation. Also P=min(C,aT/2,A^-1(D)) is feasible: when P=A^-1(D) its ramp distance equals D; when P=K the residual capacity follows from D<=Dmax.
