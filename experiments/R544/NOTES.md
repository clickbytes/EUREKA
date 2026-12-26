# R544 · Damping makes the isotropic part visible

E-501 execution of the frozen plan at `54b3900`. Conditional analytical result under the homogeneous constant-coefficient model in R535 and the oscillator controls R511–513. No data, fitting, or experimental inference.

## AO1 · Constant underdamped dynamics and units

Let the dimensionless components of the field be `x(t)∈R²`, satisfying

`x¨+3H x˙+Qx=0`, with constant expansion `H≥0`, `Q>0`, and `Q>9H²/4` (strictly underdamped). Here `H` has units time⁻¹ and `Q=ω₀²` has units time⁻². The damped angular frequency is

`Ω=sqrt(Q−9H²/4)` (time⁻¹),

not `sqrt(Q)` when `H≠0`. With `γ=3H/2`, the general solution is

`x(t)=e^(−γt)(a cos(Ωt)+b sin(Ωt))`,

for constant dimensionless vectors `a,b`. A change of time origin changes `a,b` but not the following decomposition.

## AO2 · Elliptic and isotropic parts

The positive squared signal `z=||x||²` is

`z(t)=e^(−3Ht)[K+C cos(2Ωt)+S sin(2Ωt)]`,

where `K=(||a||²+||b||²)/2`, `C=(||a||²−||b||²)/2`, and `S=a·b`. Define `ρ=sqrt(C²+S²)`. The Gram identity

`K²−ρ²=||a||²||b||²−(a·b)²=||a∧b||²≥0`

shows `0≤ρ≤K`. Thus the signal is a damped isotropic term `K e^(−3Ht)` plus a damped elliptic harmonic with amplitude `ρ`. `ρ=K` iff `a,b` are linearly dependent (including one zero vector); `ρ=0` iff `||a||=||b||` and `a·b=0`, a circular two-component solution. All of `K,C,S,ρ,z` are dimensionless.

## AO3 · Explicit single-field competitor and sup bound

Let `z_2(t)=e^(−3Ht)[K+ρ cos(2Ωt−φ)]` denote the same signal after choosing phase `φ` for `(C,S)`. A one-component solution with the same `H,Q`,

`x_1(t)=sqrt(2ρ)e^(−3Ht/2) cos(Ωt−φ/2)`,

has square `z_1(t)=e^(−3Ht)ρ[1+cos(2Ωt−φ)]`. Give its log reading a free constant offset chosen so the difference is centered between the endpoint values on `[0,T]`. Then the residual is

`r(t)=(K−ρ)e^(−3Ht)−(K−ρ)(1+e^(−3HT))/2`.

For `H≥0`, its exact sup norm on `[0,T]` is

`E_match=(K−ρ)(1−e^(−3HT))/2`.

This is the best constant-offset error for this **matched-harmonic competitor** because the exponential is monotone and the minimax constant is the midpoint of its range. It is an upper bound on the distance to the full one-field competitor class, not proved to be the global minimax over all one-field amplitudes and phases. For any nonnegative normalized exposure gate `w`, `|∫w r dt|≤E_match`. Consequently two hypotheses with independent per-reading closed error bounds `ε≥E_match/2` can produce identical gated readings: take the midpoint of each pair of gate averages. This proves an indistinguishability region, not a sharp all-competitor separation threshold.

If the comparison interval is `[t_a,t_b]`, replace the exponential range by `|e^(−3Ht_a)−e^(−3Ht_b)|`; the result is `(K−ρ)/2` times that range. The fixed offset is permitted only because both models have a free constant calibration.

## AO4 · Gates, signs, and degeneracies

The gate inequality needs only `w≥0` and `∫w=1`; the gate itself has units time⁻¹. Since the residual is dimensionless, so is `E_match`, as is the per-reading error `ε`. If a signed or unnormalized gate is used, the factor becomes `∫|w|` and the stated bound need not hold unchanged.

When `K=ρ`, the two-component state is rank one in its cosine/sine coefficient vectors and the competitor matches exactly for any `H`. When `H=0`, the isotropic difference is constant and the free offset removes it exactly even if `K>ρ`; no separation is possible from this source of difference. If `ρ=0`, the target has no oscillatory component and the chosen competitor is a zero field plus offset; other one-field choices might approximate the decaying signal more closely, so `E_match` remains an upper bound only. If `Q=9H²/4` (critical damping) or `Q<9H²/4` (overdamping), the sinusoidal decomposition and this argument do not apply. If `K=0`, positivity forces `a=b=0`, a constant record.

## AO5 · Exact control and small-expansion limit

For `H=0`, any `a,b` give `z=K+ρ cos(2Ωt−φ)`. The single-field square `ρ[1+cos(2Ωt−φ)]` plus constant offset `K−ρ` equals it exactly. For a concrete control with two linearly independent mode vectors, take `a=(2,0)`, `b=(0,1)`. Then `K=5/2`, `C=3/2`, `S=0`, and `ρ=3/2`. The signal at `H=0` is `5/2+(3/2)cos(2Ωt)`, exactly the square of `sqrt(3)cos(Ωt)` plus the free offset `1`. The two independent modes are present, yet the reading is exactly indistinguishable. For `H>0` and linearly dependent `a,b`, `K=ρ` and the damped two-component signal is exactly one field as well.

For small `HT`,

`E_match=(3/2)(K−ρ)HT+O((HT)²)`.

The scale is dimensionless and vanishes continuously as `H→0` or `K→ρ`. No lower bound on `K−ρ` is assumed, so there is no positive uniform separation tolerance across all two-component states.

## Scope

The construction assumes both models share the same known `H,Q`, same homogeneous proper time, fixed calibration except for free additive offsets, and fixed other sensitivities. The exponential envelope and the competitor are conditional mathematical models; no source measurement establishes them. The calculated sup bound is for one explicit competitor; no global sharpness claim is made. Finite gates can only reduce the discrepancy relative to the sup bound.
