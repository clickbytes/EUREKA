**WITHDRAWN** · The free-offset error in this initial review invalidates its distance and example. See [R520](NOTES.md) for the correction. Retained for audit.

# Independent analytic review · R520 plan

I derived the fixed-phase distance in the raw two-channel record, quotienting only by the allowed independent offsets and common affine slope. This is an analytic review of the frozen question; no code or numerical phase search was used.

## Raw sharpness condition

Write the samples as `s(t)=U cos²(ωt+ψ/2)`, with `z=ωT`, and let `x(t)=a+k s(t)+b c t+e(t)`, where `a` is an arbitrary two-vector, `c` is the freely fitted common slope coefficient, and each component of `e` is bounded by `ε`. Comparing signal and null hypotheses allows their offsets and slopes to differ, so their nuisance difference spans the same subspace.

After the arbitrary channel offset is removed, the signal differences at `-T` and `+T` relative to the center have an even part and an odd part:

`E = -U sin²(z) cos(ψ) k`,  `O = U sin(z) cos(z) sin(ψ) k`.

For any channel component, the maximum absolute residual at the two endpoints is `max(|E_i+R_i|,|E_i-R_i|)=|E_i|+|R_i|`. The best common slope therefore leaves raw sup-norm distance

`d(ψ) = min over τ in R of max_i { U sin²(z)|cos ψ| |k_i| + |U sin(z)cos(z)sin ψ k_i - τ b_i| }`.

This expression includes zero components of `b` without division, handles signs, and is invariant under any nonzero rescaling of `b`. The exact uniform separation condition is `ε < (1/2) min_ψ d(ψ)`. Equality is touching of the two closed error tubes, hence not separation. This is the raw minimax condition for the stated fixed-amplitude, freely fitted-slope model.

If `b=0`, it reduces to

`ε < (U ||k||∞ / 2) min(sin² z, |sin z cos z|)`.

This branch has zero guarantee if `k=0` or `z` is an integer multiple of `π/2`. For `b != 0` and `k` parallel to `b`, the minimum is also zero: choose `cos ψ=0`, so the sampled signal is exactly affine and its odd part is absorbed by the common slope. More generally, `z ∈ (π/2)Z` gives a zero uniform guarantee: at `sin z=0` all three harmonic samples coincide, and at `cos z=0` the `cos ψ=0` phase is affine. These are real zero branches, not removable by a sign convention.

## Strict raw-versus-projected example

Take `b=(1,0)`, `k=(1,1)`, and `z=π/4`. Channel projection perpendicular to `b` keeps only channel 2, whose response is one. R513's projected offset-only threshold is therefore

`ε_proj = (U/4) sin²(π/4) = U/8`.

For the raw record, the second channel has no slope nuisance and contributes `U(|cos ψ|+|sin ψ|)/2` to `d(ψ)`. The first channel can choose the common slope to cancel its odd part, leaving `U|cos ψ|/2`; it cannot erase its even part. Thus `d(ψ)=U(|cos ψ|+|sin ψ|)/2`, whose minimum is `U/2`. The exact raw threshold is `ε_raw=U/4`, strictly twice the projected threshold. For example, any `ε` with `U/8 < ε < U/4` is not separated by that projected scalar statistic but is separated by the raw record. This is a counterexample to projected sharpness, while projection remains a valid sufficient test.

The raw criterion depends on relative signs and component magnitudes of `k` and `b` through the one-parameter minimization; replacing them by a norm or by a projection gain alone generally loses information. A global sign flip of `k` or of `b` leaves the condition unchanged (the phase or `τ` can be flipped); multiplying `k` by a gain `g` scales the raw threshold by `|g|`.

## Review guidance

R4 should compare the exact `min_ψ d(ψ)/2` against the projected R514/R513 threshold and classify projection as sufficient, not generally optimal. R5 should use the raw condition above to check the short-spacing limit and identify the phase attaining the minimum; the formula also gives direct zero and sign controls for the checker. A raw witness such as `(b,k,z)=((1,0),(1,1),π/4)` is useful because its strict gap is exact and needs no numerical search.
