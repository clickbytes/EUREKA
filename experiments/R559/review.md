# Independent review · R559

Reviewed the plan and execution at `c811aa6`, focusing on the signed-area implication over all phase intervals and the proposed failure under disconnected support.

## Derivation and domain

Under the declared `r²` exposure density, the regular response’s `r⁻²` envelope cancels. Substitution `x=pr` gives `d_i=C∫_I z^(2+i) dx`, with `z=sin²x`, `C=A/(Z_h p)≥0`, and `I=[p(1−h),p(1+h)]`. Thus `d0−2d1=−2C∫f`, where `f=z²(z−1/2)`. The primitive in the notes differentiates to `f`; `f` is even and π-periodic, and `F(x+π)=F(x)+π/8`.

The endpoint margin is

`M=7π/96−5/48−9√3/128 ≈ 0.016… > 1/400`.

The rational bounds used by the checker are valid and establish the strict lower bound. If a positive-length interval contains `z≥3/4`, choose such a point in one crest and split there. On the left, the only adverse lobe is the preceding negative lobe; its worst full-lobe-plus-shoulder endpoint is bounded by `M`, and every earlier local minimum gains `π/8` per period. The right side follows by reflection. At least one side has positive length, so `∫f>0`. This remains true through arbitrarily many periods. Consequently `d0−2d1≤0` implies `z<3/4` throughout the compact interval. Then `z³(4z−3)≤0` pointwise, yielding `4d2−3d1≤0`. For `A=0`, both contrasts vanish. At `h=0`, direct substitution gives the same implication, including dark sampling nodes.

The raw, offset-cancelling contrasts are correctly expanded:

- `d0−2d1=(-7y1+16y2−9y3)/8` (coefficient L1 norm `4`, sum `0`).
- `4d2−3d1=(11y1−40y2+45y3−16y4)/16` (coefficient L1 norm `7`, sum `0`).

The `1/400` lower bound is for the phase integral over a particular lobe-plus-shoulder, **not** a uniform raw-reading margin. The actual first contrast is `2C∫f`; its positive value can approach zero as the interval shrinks around `z=3/4`, and `C` can approach zero. Therefore the exact sign theorem supplies no nonzero noise tolerance. The notes properly require both observed strict signs to survive the joint error set and make no empirical claim.

## Disconnected and dark supports

The two-point construction is algebraically correct. Its envelope-corrected weights are in ratio `2:1` at `z=1/16` and `z=1`, giving moments proportional to `d0=3`, `d1=9/8`, `d2=129/64`; hence `d1/d0=3/8` and `d2/d1=43/48`. Both proposed exclusion contrasts are strictly positive. The times lie within `1/(4n+1)` of the nominal center, so the counterexample persists at arbitrarily small positive fractional radii. Narrow positive lobes preserve the strict signs by continuity; adding a sufficiently small uniform floor can make support connected. This defeats any extension based on support connectedness alone, while leaving the specifically uniform phase-weighted theorem intact.

Dark branches are handled: zero response makes both contrasts zero; positive continuous exposure cannot be wholly dark at `p>0`; a point gate can be dark at a node and still satisfies the implication. Multiple modes, nonuniform effective phase density, drift, signed mixtures, and field histories outside the stated regular branch are not covered.

## Required fixes and optional objections

**No mandatory mathematical correction found** for R559’s stated conditional theorem or its disconnected-support counterexample. One reviewability fix is recommended: the checker verifies the primitive, period increment, margin, endpoint signs, and one two-point witness, but it does not encode the general endpoint/minimum argument for BD3 or the contrast coefficient expansions. Add symbolic endpoint identities or retain the present proof as explicitly human-reviewed prose; a passing script alone does not verify that central all-period argument.

Optional: report a numerical value for `M` if desired, but do not describe it as a measurement-error margin. The raw contrast coefficient norms show the first-order worst-case bounds under per-reading absolute error `ε` are `4ε` and `7ε`; correlated errors need their joint set. The `h≥1/7` overlap note is a geometric support observation and does not invalidate the per-reading algebra, but an experiment would need a timing/error model for overlapping gates.

## Replay

Command: `.venv/bin/python -B experiments/R559/check.py` (Python 3.12.16, SymPy 1.14.0). Exit 0; all five BD control lines passed. The retained prior failed control is the BD5 uncancelled rational/trigonometric simplification, corrected by cancellation before evaluation; no failures occurred in this review replay. No simulations or other commands were run for this review.
