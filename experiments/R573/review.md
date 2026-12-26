# Independent review · R573

**Disposition: partial; the positive-k transfer identities are mostly correct, but the static-translation and negative-k branches are absent.** Reviewed only the R573 draft and checker at EUREKA `0bf0967c255144825154c66bb80f30f0e9f43bcb`. No source file or upstream input was changed.

## Transfer domain and signs

For a positive normalized exposure measure and finite bounded `Y`, define
`T_k[Y]=k log⟨exp(Y/k)⟩` for every real `k≠0`. Translation equivariance holds for either sign:
`T_k[Y+c]=T_k[Y]+c`. Monotonicity and the sup-norm 1-Lipschitz bound also hold for either sign: the pointwise exponential sandwich reverses when dividing by negative `k`, and multiplication by `k` reverses it back. The draft restricts to `k>0`, so it omits a required valid branch.

The curvature changes sign. For two equally weighted values,
`T_k[A,B]−(A+B)/2 = k log cosh((A−B)/(2k))`, positive for `k>0`, negative for `k<0`, and zero only when `A=B`. For a small perturbation, the second-order term is `ε² Var(f)/(2k)`, likewise negative for `k<0`. `k=0` is undefined for this transfer and must be excluded. The checker declares `k` positive, so its successful run says nothing about the negative branch.

## Static translations and failed affine invariance

For a fixed exposure shape `μ` translated by center `τ`, the processed static profile is
`F_k(τ)=k log ∫ exp(g(τ+u)/k) dμ(u)`. Translation equivariance concerns adding a constant to `g`; it does **not** make `F_k(τ)` affine in `τ`, and it does not commute with the log-average. The proposed equally spaced third difference
`F(τ+3d)−3F(τ+2d)+3F(τ+d)−F(τ)` annihilates an affine sequence, but is generally nonzero for a static translated profile. An exact counterexample uses the normalized point exposure `μ=δ₀`, a positive normalized measure: for `g(t)=t³`, `F_k(τ)=k log exp(τ³/k)=τ³` for every `k≠0`, whose equally spaced third difference is `6d³`. Thus the third-difference invariant removes an affine baseline only; it is not invariant to arbitrary static translation followed by log-average processing. Finite-width gates add a generally nonlinear gate term in `τ`.

The draft's BR3 algebra is valid for rows already written as an affine sequence plus residuals, or for equal translated gate shapes applied to an affine input whose exact gate image is affine in the centers. It does not establish a general affine invariant for postprocessed static translations. A correct comparator must subtract the actual rowwise gate image of the specified affine baseline; this still leaves signal-dependent log-moment terms and cannot universally remove them. Unequal shapes or widths require their own rowwise comparator and can destroy even the common aperture correction.

## Scope corrections

The two-point noncommutation witness is signed: its gap is positive for positive `k` and negative for negative `k`. Avoid describing it as universally positive. The affine gate image and finite-aperture formula remain valid for negative `k` by continuity, with `z=sh/k`; the quadratic small-aperture correction changes sign through `1/k`. Any “high/low” orientation or timing/error budget derived from that curvature must be recomputed by sign branch. No such plan-specific sign/aperture proof is supplied here, and the draft correctly does not claim that its controls establish it.

The mandatory high-level challenge for free drift remains open: distinguish an affine shared nuisance from a freely varying drift passed through static-translation exposure processing. An affine contrast can eliminate the former, while the latter generally produces nonlinear row dependence after `T_k`; it cannot be declared removed from centroid subtraction or from the third difference alone.

## Targeted replay

Command: `.venv/bin/python -B experiments/R573/check.py` from repository root.

Full output:

```text
PASS BR1 affine gate image and finite-aperture correction
PASS BR2 translation equivariance and noncommutation witness; order/Lipschitz proof recorded in notes
PASS BR3 affine-annihilating invariant uses gate-image comparator
PASS BR4 unmatched-support timing counterexample
PASS BR5 constant-k nonlinear transfer cumulant and exact symmetric witness
```

Exit status 0. No checker failure occurred in this replay. The missing negative-k and static-translation coverage are review findings, not failures of the existing positive-k algebraic controls.
