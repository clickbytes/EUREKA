# R396 · Finite gates when the instrument reading is its own age

[Plan](PLAN.md) · [Check](check.py) · E-351. Parents [R390](../R390/NOTES.md) and [R382](../R382/NOTES.md). ORR, 2026-12-25 UTC. In R382 the log gain was affine in radar time. Here the measured unwrapped B reading h itself supplies the independent variable for the gain. This is a different physical hypothesis.

## F01 · Change variables before forming a contrast

Use three disjoint coasting gates of R382 labelled 1,2,3 in time order, with signed speeds b_A,b_B,b_A. The stable radar reference, immediate echo and constant direction hypotheses give a measured positive quantity

    Tᵢ = √(Δt_send,i Δt_receive,i) = √(1−bᵢ²) Δtᵢ

in reference seconds. The B reading increases strictly from lᵢ to uᵢ in its own seconds. Suppose on all gates

    dh/dt = √(1−bᵢ²) exp[F(bᵢ)+a+kh].

The slope k has units of inverse instrument seconds. The intercept a and motion response F use a fixed nominal conversion between the two kinds of seconds. The same a,k and F apply on all three gates. In the gaps require only increasing h and no resets. Acceleration-dependent frequency shifts, hysteresis after a change of state and time-varying propagation delays require extra models.

Multiply by exp(−kh) and integrate between the two recorded endpoints. For k=0 use the continuous limit.

    Iᵢ(k)=∫[lᵢ,uᵢ] exp(−kh) dh = exp(−klᵢ)[1−exp(−k(uᵢ−lᵢ))]/k
    Iᵢ(0)=uᵢ−lᵢ,       ln(Iᵢ/Tᵢ)=a+F(bᵢ).

Ratios inside logarithms use the nominal seconds conversion. This order of operations avoids replacing an integrated count by a point rate. All endpoints are finite, so any finite k with the correct integral gives a strictly increasing solution over the gate by inversion of the positive integral. A later singularity of the extrapolated rate is outside this assertion.

## F02 · Does a real slope exist?

Set H(k)=ln(I₃/I₁). Differentiating gives H′(k)=mean₁(h)−mean₃(h) with positive weights exp(−kh) on each gate. For l₃>u₁,

    −(u₃−l₁) ≤ H′ ≤ −(l₃−u₁) < 0.

The function decreases continuously from positive infinity to negative infinity. Thus H(k)=ln(T₃/T₁) has exactly one solution for every positive pair of T. With equal outer count widths, k=ln(T₁/T₃)/(l₃−l₁). For identical repeated endpoint intervals H would be zero at every k. That record is incompatible with continuous increasing h and separated gates, but can arise after a reset.

## F03 · Exactly which clock parameters follow?

    Δ = F(b_B)−F(b_A) = ln[I₂(k)T₁/(I₁(k)T₂)].

At rest F(0)=0 can be set as a calibration. Otherwise a constant shift of F can be removed from a. Under h→λh+d, λ>0, the inferred k becomes k/λ. All I multiply by the same λ exp(−kd/λ), leaving Δ unchanged. The result requires neither an absolute origin of h nor a fourth clock, but still uses A's measured time intervals. If b_B=b_A, any nonzero contrast rejects at least one of the model inputs.

## F04 · Losing one integer changes the answer

Use an instrument displaying phase modulo 1 s, with the cycle total known except for one possible missed cycle during gate 2. Compare the two unwrapped records

| gate | first history | second history | T in reference s |
|---|---|---|---|
| 1 | [0,1] | [0,1] | 1 |
| 2 | [3,4] | [3,5] | 4/5 |
| 3 | [6,7] | [7,8] | 1 |

Let b_A=0, b_B=3/5 and every gate last one radar second. Both histories have the same displayed ends, the same observed gap counts and k=0. They require Δ=ln(5/4) and ln(5/2). Strictly increasing readings across the gaps exist by interpolation. These are distinct response laws under the stipulated gate-only assumptions. Independent within-gate counts would distinguish them. A slip solely in a gap with k=0 leaves the widths unchanged and need not bias Δ. A claim that all slips necessarily spoil the result would be too strong.

## F05 · How costly is the reference?

With exact counter endpoints and bounded errors in ln Tᵢ of sizes εᵢ, the slope error is at most (ε₁+ε₃)/(l₃−u₁). The derivative of ln(I₂/I₁) is a difference of gate means of magnitude no greater than u₂−l₁. Thus a conservative contrast radius is

    ε₁+ε₂+(u₂−l₁)(ε₁+ε₃)/(l₃−u₁).

This assumes fixed speed assignments or errors already folded into the measured T. If each T is separately adjustable the equation Tᵢ=Iᵢ exp(−a−Fᵢ) fits any k and contrast. If only a common scale of T is unknown it cancels. An independent internal age with no relation to h would invalidate the change of variables in F01.

**Record, 02:51–02:53 UTC.** Derived the weighted-mean derivative in the instrument variable. A first gap-slip example at k=0 left the target unchanged. Moving the missed cycle to the middle gate gives the counterexample above. Next discriminant would be a bound on cycle loss from independently limited readout speed.
