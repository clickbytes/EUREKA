# Independent review · R572

**Disposition: major mathematical gap; the four-reading compatibility claim is not established.** Reviewed only the R572 draft and checker at EUREKA `0bf0967c255144825154c66bb80f30f0e9f43bcb`. No source file or upstream input was changed.

## What survives

The ordered-gate determinant identity is sound: multilinearity gives a Vandermonde-weighted mean of point divided differences, and the generalized mean-value theorem bounds each scalar divided difference. Exact annihilation of constants and linear functions by the second and third divided differences also holds. These facts apply to normalized positive measures on strictly ordered disjoint supports; they do not supply a joint vector ball by themselves.

## Required exposure-covering result is missing

T3 needs a **fixed** contrast map, evaluated against the reference jet at the fixed time `t_*`, over every permitted exposure in the complete gate hull. The draft's displayed `f'''/(2ω)` coordinate uses the running frequency, while T4 needs the fixed `ω_+` scaling. The run log notes this correction, but the reviewed NOTES do not give a single auditable bound for the actual fixed map. A per-coordinate divided-difference range is not a proof of a shared exposure-covering ball unless both coordinates are bounded against the same fixed reference with a stated Euclidean radius.

Even granting such a bound `|u(ω)-v(ω)|≤ρ<1`, with `v(ω)=(cos(2ωt_*),-sin(2ωt_*))`, the response curve lies in a thin annulus. It does **not** contain a ball centered at the origin. The valid coverage statement is directional: the nonzero continuous curve has the same winding number as `v`, hence intersects every ray. State and prove that statement with the actual fixed contrast scaling. Do not call it ball coverage. If “exposure-covering ball” means a ball of allowed gate perturbations, specify its norm and show the whole exposure-integral image lies in it.

The broad-prior premise must explicitly contain one full one-turn interval `[ω_+−2π/t_*,ω_+]`, have `ω_-t_*≥3000`, obey the gate-hull bound `|t−t_*|≤L` and `2ω_+L≤0.01`, and permit every amplitude `A≥0` without a cap. The plan's “specified upper band” does not itself impose these conditions. Under those conditions, the fixed-reference directional argument can support arbitrary contrast magnitude only because amplitude is unbounded. The zero contrast requires the explicitly allowed `A=0` closure; it is not represented by a strictly positive amplitude.

## Consequences and controls

T4's algebraic reconstruction is otherwise appropriate once nonzero response-direction coverage is rigorously established: the fixed contrast map must be invertible on the two-dimensional quotient, and the remaining nullspace must be exactly the affine gate-image subspace. This is a compatibility theorem conditional on the oscillator family and prior, not evidence for the oscillator law and not a universal statistical minimum.

The targeted checker passes, but it does not check the analytic exposure bounds or directional coverage. One assertion compares a divided difference with a derivative at the arithmetic mean and passes because it asserts `... != 0 or k > 0`; this is tautologically true for `k=2,3`. The accompanying run log says this comparison was removed, but it remains in `check.py`. Treat the checker as confirming only the determinant identities and affine annihilation; this review does not modify it.

## Mandatory high-level challenge: free drift

Before closing the fate of free drift, challenge the quantifiers at the model level: is drift an arbitrary affine nuisance shared by all readings, a postprocessed static translation, or an independently varying function over exposure supports? The four-reading result removes only the first class exactly. It does not show that a physical free drift is affine over the whole observation window, nor that its allowed prior contains the full frequency turn. A narrower prior, bounded amplitude, gate overlap, extra nuisance curvature, or time-varying drift invalidates this compatibility proof without refuting free drift generally. Keep that verdict open until a high-level comparison covers those alternatives and the full exposure image.

## Targeted replay

Command: `.venv/bin/python -B experiments/R572/check.py` from repository root.

Full output:

```text
PASS Newton determinant / divided-difference identities (k=2,3)
PASS affine annihilation and strictly ordered positive Vandermonde
```

Exit status 0. No checker failure occurred in this replay. The stale tautological assertion above is an audit finding, not a replay failure.
