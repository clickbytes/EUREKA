# R547 · Fractional quadratic response and its calibration baseline

E-504 execution of the frozen plan at `4abb883af44db22fc09817a6250087c28660885d`. Conditional transfer calculation prompted by the pinned STO notation; it does not assign that source a unique finite readout convention. No data or experimental inference.

## AR1 · Exact transformed square

Assume a dimensionless scale ratio `R(t)>0` is read as `Y=Y0+k ln(1+C x(t)^2/2)`, with fixed `C>0`, real nonzero `k`, and dimensionless `Y,Y0,x`. Let `B=exp(Y0/k)>0` and `q=exp(Y/k)>0`. Then

`q = B[1+(C/2)x^2]`,  `z_B=(2/C)(q/B-1)=x^2`.

The exact real-field domain is `q/B≥1`; equivalently `Y−Y0` has the sign of `k` or is zero. With common proper-time dynamics `x¨+3Hx˙+Qx=0`, this `z_B` is precisely the square to which the R538 moment and induced-equation tests apply. `H` has units time⁻¹, `Q` time⁻²; all readout quantities and `C,k,B,q,z_B` are dimensionless.

The scale `B` is a positive baseline, not an unrestricted additive zero in the transformed square. For fixed observed `q`, changing the candidate baseline from `B` to `B'>0` gives

`z_{B'}=(B/B')z_B +(2/C)(B/B'−1)`.

Thus the additive shift and positive amplitude rescaling are linked. The first-order form `Y−Y0≈(kC/2)x²` is only valid for `C x²/2≪1`; exactly, `dY/d(x²)=kC/(2+Cx²)`, with sign `sign(k)` and no singularity for `x²≥0`.

## AR2–AR3 · Transfer of the free-offset concealment result

Suppose a physical positive sum `S=Σ_i x_i²` under a common background has the R543 representation `S+c_*=u²` for a one-field solution `u`, allowing a constant offset. The positive scale record is

`q=B[1+(C/2)S]`.

A candidate one-field record with baseline `B'` and field `x_1` matches it when `x_1²=(B/B')S+(2/C)(B/B'−1)`. Taking `x_1²=(B/B')(S+c_*)` makes the match exact for

`B'=B(1−C c_*/2)`, provided `1−C c_*/2>0`.

For a physical sum of squares, one can choose a representation with `c_*≤0`: in the oscillatory case the squared harmonic has amplitude `ρ≤A`, and `c_*=ρ−A`; in the zero-frequency quadratic case, if `D>0`, Cauchy gives `c_*=B_1²/(4D)−A≤0`; if `D=0`, the sum-of-squares structure forces `B_1=0` and the record is the constant `A`, represented by the zero field with `c_*=-A`. In the exponential case choose opposite signs for the two one-field coefficients, giving `c_*=-2√(B_1D_1)-A≤0`. (For the exponential case, B₁ and D₁ are the squared norms of the two coefficient vectors, and A is twice their inner product. The bound follows from Cauchy–Schwarz.) Hence the baseline remains strictly positive and the R543 concealment transfers for physical sums under `Qa^6=constant`. For an explicit two-mode witness, set C=1 and take `H=0`, `Q=ω²>0`, `x_a=2cos(ωt)`, `x_b=sin(ωt)`. Then `S=1+3cos²(ωt)`, and `S−1=3cos²(ωt)`. With `c_*=-1`, the baseline changes to `B'=3B/2` and the candidate field has square `(B/B')(S−1)=2cos²(ωt)`; direct substitution gives `q=B[1+S/2]=B'[1+x_1²/2]`. A free log zero therefore still hides field multiplicity in this conditional family, although its action is a linked positive rescaling and shift after exponentiation. The zero-field/constant branch is included; no division by a field value is used.

This does not extend to every algebraic solution of the induced linear equation. Write `τ=t/T` with T a fixed positive time unit. For `H=0,Q=-T^{-2}`, `z=-e^{2τ}/10` solves the induced third-order equation but is not a square plus any constant: a real field square in this branch has nonnegative coefficient on `e^{2τ}`. Restrict to `τ∈[0,1]`; set `C=1`, `B=10`. Then `q=B(1+z/2)=10(1-e^{2τ}/20)>0`. The coefficient of `e^{2τ}` in `q` is negative, whereas a candidate `B'(1+x_1²/2)` has a nonnegative coefficient there for every `B'>0`. This is a positive scale record, yet no positive candidate baseline can turn its negative `e^{2τ}` coefficient into a one-field square. It is an algebraic obstruction, not a physical sum-of-squares witness.

## AR4 · Deterministic point-reading error and field zero

For a point reading `y` with absolute error `|Y-y|≤ε` and fixed candidate `Y0,k`, define

`q_- = min(exp((y−ε)/k), exp((y+ε)/k))`,
`q_+ = max(exp((y−ε)/k), exp((y+ε)/k))`.

The exact transformed interval is `[ (2/C)(q_- /B−1), (2/C)(q_+/B−1)]`. The endpoints `q_±` are bounds on `exp(Y/k)`; do not subtract `Y0` in them and then divide by `B=exp(Y0/k)` again. A candidate baseline is admissible at that reading only if the upper endpoint is nonnegative; a wholly negative interval rejects it. For a fixed admissible `B`, an interval crossing zero includes the field-zero branch. Exactly `x=0` iff `Y=Y0`, for either sign of `k`; near that branch, uncertainty is asymmetric after exponentiation. If the ideal reading is at the zero and the box is restricted to model-admissible errors, the transformed uncertainty is `[0,(2/C)(e^{ε/|k|}−1)]`.

These are pointwise reading bounds. They do not bound derivatives or R538 moment determinants from finitely many noisy samples, and exponentiating a time-averaged log is not the average of the exponentiated scale. No gate conversion is used here.

## Scope

The results assume fixed known `C,k`, common proper time and background, one common scalar response, and a candidate positive baseline. Unknown response parameters, timing error, gates, or extra drivers require a different joint error model. The exact identities do not validate the proposed readout physically.
