# R75 · Two-origin finite ratios and variable-mass dynamics (T01–T02)

Frozen plan `experiments/R75/PLAN.md` at `d4eed64`; execution checkout is `4a4b2710828e5e64d27b7467f98125968b040482` (the plan was frozen in its own prior commit). Pinned source: objectivity `fa10bc3c638e98bb2607ba72ccc7e8e1f99a477d`, `proofs/scale.py` S1–S3 and README status. This branch changes only `experiments/R75/scale.md` and `scale_check.py`; no commits.

## T01 · Finite scale-ratio inverse

### Transform S1/S2 directly

For kind `i`, the pinned two-origin model is
`m_i=a_iΛ+b_iH`, where `Λ,H>0` are mass scales in kg and `a_i,b_i≥0` dimensionless. Put `x=H/Λ>0`. For two kinds `A,B`,

`r=m_A/m_B=(a_A+b_Ax)/(a_B+b_Bx)`.

Solving gives the finite inverse
`x=(a_A−r a_B)/(r b_B−b_A)`.
It is valid exactly when the denominator is nonzero and the result is positive; these conditions enforce the model's positive-scale domain. The local monotonicity check is
`dr/dx=(b_Aa_B−a_Ab_B)/(a_B+b_Bx)²`.
If the coefficient vectors are proportional (`a_Ab_B−b_Aa_B=0`), then `r` is constant and no ratio measurement can identify `x`; the inverse is singular. Otherwise the ratio is strictly monotone and its attainable range for `x>0` is the open interval between the one-sided limits
`r_0=lim_{x↓0}(a_A+b_Ax)/(a_B+b_Bx)` and
`r_∞=lim_{x→∞}(a_A+b_Ax)/(a_B+b_Bx)`.
Limits may be infinite if the corresponding denominator coefficient vanishes; their limit notation covers these nonnegative coefficient edge cases without dividing by zero. The endpoints are not attained for finite positive `x`. This gives the necessary-and-sufficient range test alongside the inverse formula.

Under S1's common transformation `(Λ,H)→(sΛ,sH)`, all `m_i` multiply by `s`, so `r` is invariant and `x` is unchanged. S2's local differential form follows from `f_i=b_iH/m_i`:
`d ln m_i=(1−f_i)d lnΛ+f_i d lnH`, hence
`d ln(m_A/m_B)=(f_A−f_B)d ln(H/Λ)`.
Thus only differential origin fractions can distinguish the ratio under a change in relative scales; a common scaling is a unit change in this model.

### Source status

`related/objectivity/proofs/scale.py` defines S1–S3 with `sympy` identities and labels the two-origin mass relation as assumption A-S1. The source README calls O6 proved **in the two-origin model**. It also explicitly assumes clock frequency proportional to total mass (Compton frequency). That is not generally true for arbitrary atomic transition frequencies. Our finite inversion is an algebraic consequence conditional on those coefficients and that mass model, not an empirical claim about nature.

## T02 · Variable-mass relativistic action and acceleration comparison

Take a prescribed one-dimensional scalar mass field `m(x)>0` and action from
`L=−m(x)c² sqrt(1−v²/c²)`, with no other force. Write `γ=(1−v²/c²)^−1/2`. The Euler–Lagrange equation is
`d(mγv)/dt=−m'(x)c²/γ`.
Expanding the left side,
`d(mγv)/dt=mγ³ a + m'γv²`.
Using `γv²+c²/γ=c²γ`, solve for the coordinate acceleration:

`a=−(c²/γ²) d ln m/dx`.

At rest, `γ=1`, reducing exactly to native S3:
`a_rest=−c² d ln m/dx`.
The factor `1/γ²` is a finite-velocity correction for coordinate acceleration. It is not a new scalar force law independent of the action. This derivation assumes a prescribed static field, constant labels and no other applied force; at finite speed the result is valid locally on the chosen worldline.

For the two-origin field, let `δ(x)=ln(H(x)/Λ(x))` and `f_i=b_iH/m_i`. Then
`d ln m_i/dx=d lnΛ/dx+f_i dδ/dx`.
At rest the common gradient cancels in the species difference:
`a_A−a_B=−c²(f_A−f_B)δ'`.
If both bodies have the same instantaneous speed `v`, their coordinate-acceleration difference is
`a_A−a_B=−(c²/γ²)(f_A−f_B)δ'`.
If their speeds differ, each term carries its own `γ_i^−2`; no common factor can be taken out. Dimension check: `δ'` is m⁻¹, and `c²δ'` is m/s². Signs follow directly: if `f_A>f_B` and `δ'>0`, A accelerates more negatively along increasing x.

This compares a differential clock ratio to differential acceleration through the same S2/S3 coefficient, under the source's mass-proportional clock premise. At finite velocity, the shared factor relates instantaneous coordinate accelerations only for matched velocities. The rest result is not extrapolated to unmatched finite-velocity trajectories.

### Independent physical-unit control

The script uses `Λ=4.0×10²⁶ kg`, `H=1.6×10²⁶ kg`, coefficients `A=(.7,.2)`, `B=(.3,.5)`, `c=299792458 m/s`, and `δ'=2×10⁻²⁰ m⁻¹`. It recovers `H/Λ` from the exact finite ratio. The resulting fractions are `f_A≈.1025641`, `f_B=.4`; the sign and matched-speed attenuation are checked in SI.

Command: `.venv/bin/python experiments/R75/scale_check.py`

```text
PASS finite two-origin ratio inversion and common scaling
PASS proportional coefficients and invalid-ratio controls
PASS variable-mass relativistic action, rest and finite velocity
Lambda,H,mA,mB,ratio,x = 4.0e+26 1.6e+26 3.12e+26 2.0e+26 1.56 0.4
proportional ratio = 0.5
delta_prime, a_diff_rest, a_diff_beta_.6 = 2.0e-20 0.000534644106325491519 0.000342172228048314572
Euler-Lagrange residual = 0.0
```

At `v=.6c`, `γ=1.25`, so the coordinate-acceleration difference is the rest value times `1/γ²=.64`. The finite-action Euler–Lagrange residual is below `1e-45` relative. The proportional-coefficient case and an out-of-range ratio are rejected as non-identifying/invalid. No empirical violations or bounds are asserted.
