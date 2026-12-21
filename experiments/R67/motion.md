# R67 motion branch · T01–T02

**Frozen plan:** `experiments/R67/PLAN.md`, frozen at `7c6c09aefa3c835ba597cefeda4ade623bf6b026`. Execution checkout: same commit. Scope is T01 and T02 only. Environment: `.venv/bin/python` 3.12.16; mpmath 1.3.0 at 50 decimal digits. No commits or shared artifacts changed.

## Definitions and source review

Forward rectilinear motion in flat spacetime, lab interval `[0,T]`, `T>0`. `w=γv=c sinh η` is the proper velocity, with `v(w)=w/sqrt(1+(w/c)^2)`; proper-time rate is `φ(v)=sqrt(1-(v/c)^2)=1/sqrt(1+(w/c)^2)`. The admissible proper-velocity histories are absolutely continuous, `0≤w≤C`, `|w'|≤a` almost everywhere, and fixed `w(0)=w0`, `w(T)=w1`, where `a>0`, `C>0` or `C=∞`. `w,v,c,C` have units m/s, `a` m/s², `T` seconds, `D=∫v dt` metres, and `τ=∫φ(v)dt` seconds. No force or external work model is implied.

Internal inputs: R66/T01 established `dw/dt=α` under one-dimensional signed proper acceleration, and R66/T02 established the rest-endpoint envelope (both in `experiments/R66/motion.md`, prepared from the R66 baseline `d168db3536f5036f6099a50ca787bf683bbb1257`). P017@1/F01 supplies the proper-time clock integral; P017@1/F05 is explicitly a coordinate-acceleration ramp and is not used as a proper-acceleration proof. P001@2/F02 supplies the standard relativistic dispersion context but is unnecessary to these two targets. Frozen plan's baseline is the local provenance for these inputs.

Literature screen on 2026-12-21: queried “optimal control relativistic proper time acceleration bounded fixed endpoint velocities” and “Lipschitz functions prescribed endpoints pointwise envelopes integral range exact attainable distance.” A source on Lipschitz analysis states that pointwise infima and suprema of functions with a shared Lipschitz constant retain that constant ([Heinonen, *Lectures on Lipschitz Analysis*](https://www.math.uchicago.edu/~shmuel/QuantCourse%20/Metric%20Space/Heinonen%2C%20Lecs%20on%20Lip%20Analysis.pdf#page=3)); a proper-acceleration paper gives constant-acceleration relativistic trajectories ([Dobson, *Relativistic acceleration in noninertial frames of a line of objects*](https://eyefarer.net/physics/relativity/arrayacceleration/AJP_Dobson_April2024.PDF#page=2)). Neither search result establishes the exact fixed-endpoint integral range or this constrained clock maximizer. Novelty is unresolved; this is not a comprehensive review.

## T01 · Exact distance range with prescribed endpoint speeds

Define the endpoint lower and upper envelopes

`ℓ(t)=max(0, w0−at, w1−a(T−t))`,
`u(t)=min(C, w0+at, w1+a(T−t))`.

The necessary endpoint compatibility is `w0,w1∈[0,C]` and `|w1−w0|≤aT`. It is also sufficient: the cones from the endpoints intersect under this inequality, so `ℓ≤u`; each envelope is `a`-Lipschitz, lies in `[0,C]`, and takes the prescribed endpoint values. Any admissible `w` obeys `w(t)≥w0−at`, `w(t)≥w1−a(T−t)`, `w(t)≥0` and the three corresponding upper bounds, hence `ℓ≤w≤u`. Since `v(w)` is strictly increasing, every admissible distance obeys

`D_min=∫₀ᵀ v(ℓ(t))dt ≤ D ≤ D_max=∫₀ᵀ v(u(t))dt`.

Both extrema are attained by `ℓ` and `u`. Equality at the lower (upper) distance forces `w=ℓ` (`w=u`) almost everywhere, since the velocity map is strictly increasing; continuity then gives equality everywhere. All intermediate distances are attained: `w_θ=(1−θ)ℓ+θu`, `θ∈[0,1]`, preserves endpoint values, cap and Lipschitz bound, and `D(θ)=∫v(w_θ)dt` is continuous. Its endpoint values are exactly `D_min,D_max`, so the intermediate value theorem fills the entire interval (indeed it is strictly increasing unless `ℓ=u`). This proves exact feasibility, not just necessary bounds.

Endpoint compatibility cannot be dropped. For example, with `a=T=1`, `w0=.3`, `w1=.1`, and no finite cap, every feasible history starts at proper velocity .3; the rest-to-rest upper envelope instead starts at zero and is not a member of this problem's admissible class. If `|w1−w0|>aT`, no absolutely continuous history can connect the endpoints. `a=0` is a separate degenerate case: compatibility requires `w0=w1`, then the sole profile is constant and `D=T v(w0)`.

## T02 · Maximum proper time at fixed distance

Suppose the T01 compatibility condition holds and `D∈[D_min,D_max]`. For a scalar threshold `s∈[0,C]` (or any finite `s≥0` if `C=∞`), set

`w_s(t)=min(u(t), max(ℓ(t),s))`.

This profile is admissible: max/min preserve the common Lipschitz bound, and because `ℓ,u` are `a`-Lipschitz and ordered, clipping a constant between them remains `a`-Lipschitz; endpoint values are unchanged. `D(s)=∫v(w_s)dt` is continuous, nondecreasing, equals `D_min` at `s=0` and reaches `D_max` once `s` is at least `max_t u(t)` (finite because the endpoint cones are bounded on finite `[0,T]`). Thus every feasible D has a threshold. A plateau in `D(s)` only creates nonunique thresholds for the same saturated profile.

For `D_min<D<D_max`, choose a threshold with interior pointwise selection where possible and put `v_*=v(s)`, `v_ℓ=v(ℓ)`, `v_u=v(u)`. The clock integrand `φ(v)=sqrt(1−v²/c²)` is strictly concave for `0≤v<c`. Its tangent at `v_*` gives, for every `v∈[0,c)`,
`φ(v)−φ'(v_*)v ≤ φ(v_*)−φ'(v_*)v_*`.
At each `t`, maximizing `φ(v)−φ'(v_*)v` over the allowed interval `[v_ℓ(t),v_u(t)]` gives the clipped value `v(w_s(t))=clip(v_*,v_ℓ(t),v_u(t))`; this follows from strict concavity and the unconstrained stationary point `v_*`. Therefore for any admissible competitor `\tilde v`,
`φ(\tilde v(t))−λ\tilde v(t) ≤ φ(v(w_s(t)))−λv(w_s(t))`, `λ=φ'(v_*)`.
Integrate. Both profiles have the same `∫vdt=D`, so the linear terms cancel and `τ[\tilde v]≤τ[w_s]`. Strict concavity gives equality only where the profiles agree, except intervals on which the allowed interval itself pins a boundary value. At `D=D_min` or `D_max`, the T01 equality argument forces the corresponding envelope, so those boundary cases are also covered. This is a global optimality proof.

Equivalently, if the threshold is represented in proper velocity, the maximizing profile is `clip(s,ℓ(t),u(t))`. The formula works at `D_min` and `D_max` through clipping limits. In the nonrelativistic limit `v/c→0`, `φ(v)=1−v²/(2c²)+O(v⁴/c⁴)`, so at fixed D maximizing proper time tends to minimizing `∫v²dt` subject to the same acceleration and endpoint constraints; no finite-speed approximation was used in the proof.

## Numerical controls and run record

The independent check uses `c=T=a=1`, `w0=.3`, `w1=.1`, `C=∞`, mpmath 1.3.0, 50 dps. It integrates the two exact cone envelopes and bisects the clipping threshold for the midpoint distance. It checks endpoint sensitivity, rest-to-rest degeneracy, endpoint-incompatible data and an endpoint above the proposed finite cap. Numerical quadrature verifies controls only; the proofs above establish global claims.

Command: `.venv/bin/python experiments/R67/motion_check.py`

Complete output:

```text
PASS endpoint envelopes, range and threshold controls
PASS endpoint-omission, rest and invalid-input controls
Dmin = 0.04901821300314404499770189353076238652349
Dmax = 0.3922929101435965453818691577938284406939
Dtarget = 0.2206555615733702951897855256622954136087 threshold = 0.233101612073224755003338775833
Dcheck = 0.2206555615733702951897857548796247317789 tau = 0.9749518678806902773735287313456364750326
```

The threshold distance residual is `2.29e-25`, stronger than the frozen normalized absolute tolerance `1e-8`. Quadrature was split at all pairwise crossings of affine envelope and threshold candidates, avoiding integration across kinks. No failed computation was discarded: the first check version incorrectly assumed the nonzero-endpoint upper envelope must have smaller integral than the rest-to-rest envelope; that claim is false because the .3 initial endpoint can generate a larger interior profile. A second attempt at the output check demanded residual below `1e-40` after only 80 bisection steps; that assertion was tightened to `1e-20`, while remaining far below the frozen tolerance. No empirical evidence was used.
