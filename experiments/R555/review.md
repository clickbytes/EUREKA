# Independent mathematical review · R555

**Scope and replay.** Reviewed the corrected AZ1–AZ5 record and the check at `626e214`. Replayed `.venv/bin/python -B experiments/R555/check.py` with Python 3.12.16 / SymPy 1.14.0: exit 0, all six printed controls passed.

## Findings

- The three raw contrasts annihilate a common additive zero. Under one common normalized nonnegative relative exposure law, the gate integrand is `sin²(jpr)/(jr)²`; the angle identities produce `d_k=A∫r⁻² z(r)^(k+2)dw`, `z=sin²(pr)`. For `d0>0`, the induced positive measure proportional to `r⁻²z²dw` gives `d0 d2-d1²=d0² Var(z)`. This is a raw determinant; dividing by `d0²` gives the normalized variance and requires `d0>0`.
- The derivative ceiling `|d[sin²(pr)]/dr|<=p` and hence `Var(z)<=(ph)²` on support radius `h` are valid. The gated-response derivative and `h M_j` center-deviation bounds are dimensionally consistent (`p,r,h` dimensionless), uniform over the declared continuous band when `p_+` is finite, and conservative. They do not prove a uniform exclusion margin against all one-mode fits. The shared-profile premise is essential; the unequal-profile negative control correctly blocks the common-measure inference.
- The exact two-point exposure arithmetic and its positive determinant are correct. The preserved two-mass point witness is correctly labeled as not proving a one-mass finite-gate claim.

## Mandatory correction

**AZ4's continuous one-mass witness does not satisfy the frozen model.** The frozen premise is one fixed frequency `p` and gated phase `pr`, but the proposed `theta(r)=pi*r/4+(r-1)*r/4` is nonlinear in `r` and therefore corresponds to an exposure-dependent frequency/phase law, not a single fixed mass. The checker only verifies `z'(1)>0` for that substituted phase; it does not test the frozen one-mass premise. Replace the witness with a fixed `p>0` (for example `p=pi/4`) under the stated uniform exposure on `[2/3,4/3]`, and establish that `z(r)=sin²(pr)` is nonconstant on that interval (analyticity plus nonzero derivative at some interior point suffices). Then the positive induced-weight variance proof applies. Update the check and run record to preserve the invalid witness as a rejected control and record the correction; the current passing script alone does not close this issue.

**Disposition:** AZ1–AZ3 and the exact two-point result are sound under their conditions. R555 has one mandatory AZ4 premise mismatch; do not treat its current continuous witness as verified evidence for the frozen fixed-frequency model until corrected.
