# R168 · Arm 5: speed-label uncertainty in the paired contrast

## Correct normalization at an uncertain true setting

Use the R165 pair `p₀=4/5`, `q₀=12/13`, at `T=2R/c`, with each true magnitude fixed during its matched time window and known only to lie in `[p₀−δ,p₀+δ]` or `[q₀−δ,q₀+δ]`. Here `δ=1/1000`, so the intervals remain ordered. Normalize each observed scalar with its actual speed: `A=Y/r(β)`, `r=√(1−β²)`. The paired contrast is `C=A_e(q)−A_e(p)`.

R162 bounds the common-history split contrast at exact ordered speeds by

`|C_split| ≤ (q−p)(1+p/2) τ_w/T`,

where `τ_w=∫|X|w dV/c≤WR/c`. The coefficient increases with `q` and decreases with `p` on `0<p<q<1`, so uncertain settings give the valid worst-case bound

`|C_split| ≤ (q_max−p_min)(1+p_min/2) W/2 = 0.0875225769231 W`.

This uses one true, fixed setting per matched window. If the setting varies within a window, or paired signs do not use the same magnitude/history, the R162 projection does not directly apply.

For the compensated candidate `B=J`, the setting-dependent response is `A=M+J F(β)` with `F(β)=(1−β²/2)/√(1−β²)`. Since `F'(β)=β³/[2(1−β²)^(3/2)]>0`, its contrast over the same uncertainty intervals is bounded below by

`C_candidate ≥ J[F(q_min)−F(p_max)]` for `J>0`.

With `J=0.3 W` this is `0.105283819872 W`, larger than the split upper bound. Thus the intervals remain separated by more than `0.0177 W` before readout error. For bounded independent errors `ε` on each normalized row, the contrast error is at most `2ε`; a record on the exact candidate curve excludes the split if this gap exceeds `2ε`. Guaranteed disjoint noisy sets require the gap to exceed `4ε` using this conservative comparison. A common additive offset in correctly normalized `A` cancels.

## Normalizing raw data at the wrong speed

Suppose the raw scalar has already been formed at the true speed, `Y=E−cβp_parallel=r(β)A(β)`, but the analyst divides it by a nominal `r₀` instead. Then

`A_wrong−A = [r(β)/r₀−1] A`.

Under joint DEC with static total, `|A|≤(1+|β|/4)W`; therefore a two-row contrast has the additional radius

`W Σ_{i=p,q}(1+β_{i,max}/4) max_{β_i interval}|r(β_i)−r(β_{i,0})|/r(β_{i,0})`.

For these intervals it is `0.0103817273946 W` (rounded), smaller than the preceding separation but consuming most of its margin. A stationary control makes the artifact explicit: if `A=U=W/2` at both actual settings, the true contrast is zero, yet wrong nominal divisors at `p_true=p_max`, `q_true=q_min` produce `0.00422169074151 W`.

If the nominal speed is also used to form the raw numerator, then `Y_wrong=E−cβ₀p_parallel` has the extra term `c(β−β₀)p_parallel/r₀`. For a selected cap of a DEC split whose total lab-frame energy is `γW`, `|cp_parallel|≤γW`; a conservative additional two-row radius is

`W Σ_i δ γ(β_{i,max})/r(β_{i,0})`.

At these settings this adds approximately `0.00958658 W`. If the cap momentum has no independently justified bound, retain a measured `|cp_parallel|` bound instead. Raw energy channels do not inherit cancellation from a common additive offset after speed-dependent normalization.

Together the two conservative radii are about `0.0199683 W`, larger than the `0.0177612 W` candidate-to-split gap. Therefore the exact-speed rejection above is not certified if both nominal divisor and nominal velocity are used on raw channels under only these coarse bounds; one needs tighter momentum/speed calibration or a direct true-speed-normalized scalar.

## Exact controls and limits

Run `.venv/bin/python experiments/R168/speed.py`. It checks ordered interval endpoints, the exact split support coefficient, monotonicity of the candidate response, and the wrong-normalization stationary control. The decimal outputs are exact algebraic expressions evaluated for readability; no grid or fit is used. Speed uncertainty is treated as interval uncertainty, not as a stochastic distribution. These bounds do not include timing errors, relative channel gains, or a changing speed within a window.

## Joint correction · 7dc97dc

The separate bounds above discard the dependence of the numerator and denominator on one signed setting. Take β true and y nominal, with r and r₀ their inverse Lorentz factors. Use a single state and the actual momentum component of the selected cap. P097 gives the exact identity

    A_nom=(E′−y cp′)/r₀ = √(1+h²) A + h G,     h=(β−y)/(rr₀).

Indeed (1−βy)²−(rr₀)²=(β−y)² and 1−βy>0. The coefficient of A changes only quadratically. The error from tilted momentum remains linear. This formula applies to either sign, hence also before the paired averaging.

Dominance on a common spacelike cap gives |G|≤min(A,W−A)≤W/2 for the split. For the candidate set U=W/2, M=W/5, B=J=3W/10. Direct substitution A=M+J F(β) and |G|=J|β|³/(2r) gives 0≤A≤W and |G|≤W/2 throughout the two intervals, without assuming that the candidate is a split. Thus a normalized row changes by at most W(h²+|h|)/2. Exact interval bounds are |h_p|<0.0028 and |h_q|<0.0069. Together the two rows change the contrast by less than 0.0049 W in each explanation.

Use 300 equally spaced midpoint times per magnitude, paired signs, T=2R/c and the common expanded-slab absolute energy budget ≤W from count.md with b_max=12/13+1/1000. The true-speed contrast of the split has midpoint error at most W/300. The specified candidate is constant in time. Compare nominally formed readings with an additional calibrated absolute error ≤0.001 W per normalized row, in each explanation. Then the two sets of observable contrasts remain separated by more than

    W(0.0177 − 2·0.0049 − 4·0.001 − 1/300) = 17 W/30000.

The pointwise correction was applied after bounding the quadrature of the true channels. It needs no separate variation bound on G. The two speeds stay fixed over the window and are matched between signs within each world. The two competing worlds can use different true settings in the same boxes. Arbitrary common offsets cancel only if added in the same normalized units. A raw offset requires calibration. The count is sufficient, with no optimality claim. This is a designed observation model with an independently certified source budget, not evidence that such a detector exists.
