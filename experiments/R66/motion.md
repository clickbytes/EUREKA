# R66 motion branch · T01–T03

**Run scope:** frozen R66 plan, motion branch only. Baseline `6272712ba954c89f4e0382c1f8d0868c37df7fd3`; execution checkout HEAD `d168db3536f5036f6099a50ca787bf683bbb1257`. Python 3.12.16, SymPy 1.14.0, mpmath 1.3.0. This record supplies derivations, dimensionless controls and explicit scope. It does not change shared publication artifacts.

## Inputs and boundaries

Use the frozen flat-spacetime, forward rectilinear, ideal-clock system with lab time `t∈[0,T]`, proper time `τ`, endpoint speeds `v(0)=v(T)=0`, and signed proper acceleration `α=c dη/dτ`, where rapidity `η=atanh(v/c)`. The cap is `|α|≤α_max` almost everywhere. In the capped arm `0≤v≤V<c`; write `w=γv=c sinh η` and `w_cap=γ(V)V`. The quantities `w,v,c` are SI speeds (m/s), while signed proper acceleration α is in m/s², and displacement is path length `D=∫v dt` because motion is forward. The clock output is `τ=∫dt/γ=∫h(w/c)dt`, `h(x)=(1+x²)^(-1/2)`. No force model, non-inertial laboratory, reversal, or endpoint displacement constraint beyond the stated `D` is introduced.

Pinned context consulted: `P001@2/F02` (commit `6272712…`, relativistic positive-root dispersion), `P017@1/F01,F05` (same commit; clock integral and coordinate-acceleration ramp, whose acceleration premise differs), and the source-context passage `related/SPECIAL-THEORY-OF-OBJECTIVITY/proofs/duration.py` (example `v=tanh(wt)` in normalized units; source checkout recorded in HANDOFF as `27f8d868…`). P017 explicitly leaves fixed endpoint speeds and proper acceleration open (paper.tex near line 171); its coordinate-acceleration result is not imported as a proof here. These are mathematical inputs/context, not experimental evidence.

## T01 · Proper-acceleration transformation

In 1+1 Minkowski coordinates with metric `(-,+)`, parameterize four-velocity by rapidity: `U=(c cosh η,c sinh η)`. Differentiate with respect to proper time: `A=dU/dτ=(c sinhη,c coshη)dη/dτ`. Its norm is `A·A=c²(dη/dτ)²`, so signed proper acceleration is `α=c dη/dτ`; its magnitude is invariant. Since `w=γv=c sinhη`, the chain rule gives `dw/dt=c coshη·dη/dt=cγ(dη/dτ)(dτ/dt)=cγ(α/c)(1/γ)=α`. Independently, `v=c tanhη` gives `dv/dt=c sech²η·α/(cγ)=α/γ³`. Thus **`dw/dt=α`**. Units on both sides are m/s². At `v=0`, coordinate and proper acceleration agree; as `v→c`, `dv/dt→0` while `dw/dt` remains `α`. Signs are preserved. The [frozen plan](PLAN.md) requires absolute continuity of `w`. Integrating the almost-everywhere bound therefore makes it α_max-Lipschitz in lab time.

**Failed derivation retained:** an initial line dropped `dτ/dt=1/γ` and gave `dw/dt=γα`. That result is dimensionally possible but algebraically false; substituting the proper-time chain rule gives the cancellation above. It was corrected before the final derivation.

## T02 · Reachable distance

The endpoint conditions and the Lipschitz bound imply, for every `t`, `w(t)≤α_max t` and `w(t)≤α_max(T−t)`. The optional speed cap gives `w(t)≤w_cap`; hence `w(t)≤e(t)=min(α_max t, α_max(T−t),w_cap)`. Since `v(w)=w/√(1+w²/c²)` is increasing, `D≤D_max=∫₀ᵀv(e(t))dt`. This bound is attained by the triangular/trapezoidal profile `w=e`, whose slopes are `+α_max`, `0`, `−α_max`, whose endpoints vanish, and which obeys the cap. Thus it is sharp, including the zero-cap/zero-distance limit. Feasibility for specified forward distance is exactly `0≤D≤D_max`; the endpoint-speed and cap assumptions are essential.

For `w_cap=∞`, let `q=α_max T/(2c)`. Direct integration yields `D_max=(2c²/α_max)(√(1+q²)−1)`. With finite cap, define `t_c=w_cap/α_max`; when `t_c<T/2`, `D_max=2/α_max ∫₀^{w_cap}v(w)dw +(T−2t_c)v(w_cap) = (2c²/α_max)(√(1+(w_cap/c)²)−1)+(T−2t_c)v(w_cap)`. If `t_c≥T/2`, use the uncapped formula. These have dimensions of length. `α_max=0` gives `D_max=0` separately. A proposed `V≥c` is invalid: no finite `w_cap` is defined by the stated formula.

## T03 · Maximum proper time at fixed distance

Let `v_*(t)=min(s,v(e(t)))`, where `s∈[0,v(e(T/2))]` (or the cap value, whichever is smaller). The map `s↦D(s)=∫₀ᵀmin(s,v(e(t)))dt` is continuous, with `D(0)=0` and `D(s_max)=D_max`. It is strictly increasing below saturation: for `s_1<s_2≤s_max`, the speed ceiling strictly exceeds `s_1` on a positive-measure neighborhood of `T/2` even when it reaches `s_2` only at the peak, so the integrals strictly differ. Thus the intermediate value theorem supplies a threshold for every `D∈[0,D_max]`; at `D_max` the ceiling itself is the only profile up to null sets. Call the corresponding speed `v_*` and rapidity variable `w_*`.

Proof by a pointwise Lagrange inequality in ordinary speed. Put `φ(v)=√(1−v²/c²)`, strictly concave on `[0,c)`. For any chosen `v_*<c`, set `λ=φ'(v_*)=−v_*/(c²φ(v_*))`. Concavity gives `φ(v)−λv≤φ(v_*)−λv_*` for all `v∈[0,c)`. At a time where the reachability ceiling is `r(t)=v(e(t))`, the feasible interval is `[0,r(t)]`; maximizing the strictly concave function `φ(v)−λv` over that interval gives `min(v_*,r(t))`. Integrate this inequality over time. Every admissible competitor has the same `∫v dt=D`; the linear terms cancel, leaving `τ≤∫φ(min(v_*,r(t)))dt`. Equality requires the clipped profile almost everywhere except degenerate saturated intervals. For D=0 the rest profile uniquely maximizes (indeed fixes) `v=0`; for D=D_max the envelope is forced. This is a global proof, not sampling. Note the cap can flatten `r(t)` and does not invalidate the pointwise argument. SI form uses `φ(v)=sqrt(1−(v/c)²)`.

## Controls and execution

Normalized control uses `c=T=α_max=1`, 50 decimal digits. The script integrates the triangular envelope and cap-flattened envelope, tests rest and low-speed expansion, and checks a clipped-profile example at `w_*=0.3`. Its numbers are reproducibility controls, not evidence for the global proof.

Command: `.venv/bin/python experiments/R66/motion_check.py`

Result: **PASS**; `Dmax_uncapped=0.2360679774997896964091736687312762354406`, `Dmax_cap_0.2=0.1572774865200243511657871230481000725077`; at `w*=0.3`, `(D,τ)=(0.2030006854279684554903760600694813272318, 0.9744765403686406620711200299986805156184)`. Threshold profile satisfies `D<Dmax`, `0<τ<T`. The script uses mpmath quadrature at 50 dps; tolerance is 1e-8 as frozen, with stronger internal assertions for these normalized controls. The low-speed check numerically verifies the limiting coefficient `3/8` of the `x⁴` remainder in `1/sqrt(1+x²)=1−x²/2+3x⁴/8+O(x⁶)`.

Failed route preserved: the initial T01 four-acceleration algebra momentarily yielded `dw/dt=γα` by omitting `dτ/dt` in the chain rule. Independent rapidity derivation exposed this; corrected identity is `dw/dt=α`. No other failed numerical control. One-dimensional signed acceleration is assumed; in higher dimensions the longitudinal component controls `dw/dt` and transverse acceleration requires a separate treatment.

Open scope: no empirical comparison or prior-art priority review was performed. T04/T05 were not in this delegated branch. No shared paper, atlas, findings, handoff, plan, or commit was changed.

## R203/F05 clarification

The [audit](../R203/F05.md) restores the absolute-continuity premise on the P019 equation sheet, corrects the acceleration unit and the isolated triangular-peak argument above. In the pinned STO example, if the argument of tanh is proportional to lab time, rapidity is linear in lab time, so proper acceleration varies. The trace identity checked there does not require uniform proper acceleration.
