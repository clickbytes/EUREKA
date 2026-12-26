# Independent review · R545

Scope: review of `PLAN.md`, `NOTES.md`, and `check.py` at checkout `0b9d2352b1715dce39af0c7520cc9ae7e52f2a45`. I independently checked the basis, response, inverse-error propagation, determinant margin, and zero/singular branches. I also ran `.venv/bin/python -B experiments/R545/check.py`; all printed controls pass.

## Mandatory corrections

None found. The oscillator basis solves `x''+3Hx'+Qx=0` for `H=2/(3t)`, `Q=T^-2` on `t>0`; its stated gate rows and determinant `-48/π^6` are correct. For `Y=Cθ+e`, the sign `θ=Ĉ−C^-1e` and the inverse-row `L1` radii are correct. At `ε=3/(64π²)`, radii for `(X,Z,W)` are `(1/32,39/512,1/8)`. The looser common radius `1/8` gives `X≥7/8`, `W≥3/8`, `|Z|≤1/8`, hence `XW−Z²≥5/16>0` for every admissible tuple. This is a valid robust exclusion certificate, not a compatibility test.

The explicit independent-mode witness has `a=(1,0)`, `b=(0,1/√2)` in `x=uf+vg` (equivalently `u=1,v=1/√2`), so its lifted determinant is `1/2`; the four readings and error bounds are dimensionless. The response has full rank, and the zero-field and singular-response discussion correctly avoids dividing by zero or applying an inverse when none exists.

## Optional clarifications

- The checker verifies the determinant margin for this concrete witness, but does not implement or test the generic endpoint-product / interval-square enclosure described in AP3. The proof in the note is sound; an exact helper with cases for `0∈I_Z` could improve reproducibility.
- The exact witness uses Dirac point-evaluation gates, which are normalized measures rather than ordinary finite-width kernels. The note already labels this idealization and limits the finite-gate claim to continuity of invertibility and positive margin; no finite-width or conditioning result is demonstrated.
- The exact response, inverse, determinant, and error radii checks are consistent with the displayed values. The recorded controls are algebraic checks under the stated model, not evidence that the physical calibration or dynamics hold.

**Coordinator clarification.** The two coefficients in the example are vectors in independent directions. The scalar shorthand above refers only to the separate nonzero magnitudes. Using both numbers in one scalar mode would give a nonzero cross term and zero determinant. In AP2 the center is the inferred coefficient vector, the inverse response applied to the measured readings. The AP3 checker has since been extended to cover boxes that include and exclude zero.
