# R191 · Source audit and affine comparison

[Frozen plan](PLAN.md) 7ef5f8a8107962e77af022db93ec9706d7ef709e. EUREKA inputs at d95bb8384a85ec7a195121215ffc1438e39ac633. The STO checkout and gitlink agree at 27f8d868ed16cc121bd908dd641cb5859611d6a4.

## F01–F04 · Which averages enter?

[STO E3](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/27f8d868ed16cc121bd908dd641cb5859611d6a4/proofs/correspondence.py#L25-L27) supplies the angular convention. As in the [R190 audit](../R190/sources.md), use real cycles ΔΦ/(2π) from ideal unwrapped phase increments. No Compton or common receiver-energy coupling is inferred. The [ranked P071/F03 question](../../docs/NEXT-FIVE.md) concerns fixed-momentum beats. Its inverse map cannot replace a thermal response law.

Use one common proper-time window T > 0 in seconds with positive calibrated local rates in Hz and fixed other inputs. Let x = θ/θ₀, with both temperatures in kelvin. Write ⟨f⟩ = ∫₀ᵀ f dτ/T and μ = ⟨x⟩. For normalized rates (1,x,g(x)), [P099/F02](../../papers/P099/registry.json) weights instantaneous ratios by dP = x dτ/(Tμ). Thus

$$
X=\int x^{-1}dP=1/\mu,\qquad
Y=\int [g(x)/x]dP=\langle g(x)\rangle/\mu.
$$

These dimensionless ratios must be positive. Neither reveals event order. Only the quadratic choice g(x) = x² gives ⟨x²⟩ = Y/X and variance (XY−1)/X² among these two laws. [P099/F04–F05](../../papers/P099/registry.json) bounds individual ratios and tests constancy under distinct powers. Separate bounds do not certify joint feasibility. No extra absolute counts, imposed waveform or monotonicity enter the inference.

## F05 · Independent affine arm

For g(x) = (1+x)/2, require Y = (1+X)/2 exactly. Failure rejects this law under the stated assumptions. Otherwise only μ = 1/X remains. Require both endpoints and μ in [ℓ,u]. On any proposed containing interval [m,M] within the band, also require both endpoints in that interval.

- If xᵢ = x_f = μ, a constant realizes zero span. If μ is a band edge this is the only possibility, including a collapsed band.
- For any nonconstant continuous history in [m,M], m < μ < M. Equality at either edge forces the nonnegative deviation from that edge to integrate to zero, hence vanish everywhere. If either endpoint differs from μ, a band-edge mean is infeasible.
- Conversely, for m < μ < M join xᵢ to m, m to M and M to x_f by [smooth ramps](../R190/smooth.md) of ε seconds each. Let J be their total integral of x in seconds and S = T−3ε. Dwell at M for (Tμ−J−mS)/(M−m) seconds and at m for the remainder of S. Since 3εm ≤ J ≤ 3εM, the upper dwell tends to T(μ−m)/(M−m) strictly between 0 and T. Sufficiently small ε gives exact positive waits and visits both extrema.

Set L = min(xᵢ,x_f,μ) and H = max(xᵢ,x_f,μ). Every feasible temperature span is at least θ₀(H−L), in kelvin. For L < μ < H use the construction on [L,H] to attain it. If L < H and μ equals one edge of this hull but lies strictly inside the band, extend that edge outwards by arbitrarily little. This gives the same infimum without attainment. For instance, in [1/2,2] with endpoints 1 and 3/2 and μ = 1 the infimum is θ₀/2. Every feasible path must dip below 1.

**[R190 controls](https://github.com/clickbytes/EUREKA/blob/d95bb8384a85ec7a195121215ffc1438e39ac633/experiments/R190/RUN-001.md?plain=1#L180-L192).** With endpoints 1 and band [1/5,9/5], (1,9/8) rejects the affine law. The quadratic arm admits x = 1 + sin(2πτ/T)/2. At (1,1) the quadratic variance vanishes. The affine arm permits both x ≡ 1 and that same sine profile, with different spans. The latter is a witness only.
