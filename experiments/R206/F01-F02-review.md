# R206 · Independent cross-check of F01 and F02

Checked the [action and optical claims](F01.md) against [P031](../../papers/P031/final-equations.tex) and [the R78 inverse](../R78/optical.md), and the [radial claims](F02.md) against [P032](../../papers/P032/final-equations.tex) and [R79](../R79/radial.md). Both pass within their stated models.

## F01

Contracting the momentum equation with $U$ gives $-c^2 dm/d\tau$ on both sides, since the four-acceleration is orthogonal to $U$. Subtracting the parallel component leaves the projected force. This test preserves time-dependent mass changes at zero acceleration. Same-event release in common rest axes reduces the difference to the spatial log-ratio gradient only for the specified mass-proportional clocks.

In the optical product metric the conformal multiplier cancels from the exact ratio of spatial and negative temporal coefficients. Expanding its square root retains only the metric potential. The two calibrated signals therefore fix $S$ from dynamics and $S(1-f)$ from bending. Division identifies the share even when absolute calibration has an unknown common factor, provided the dynamics signal is nonzero and the relative calibration is known. The $f=1$ branch has zero bending and finite inverse slope.

## F02

At fixed scale the reciprocal logarithmic slope tends to two at small positive accelerations and one at large ones. The explicit two-scale construction invalidates an unconditional inverse. For the spherical exterior, expansion of $1/(1-e^{-a/r})$ gives $r/a+1/2+O(a/r)$. This supplies an independent check of the linear mass divergence and the $1/r$ acceleration tail giving a logarithmic potential. No infinite-radius weak-potential normalization follows. The factor of two compares the spherical mean and a reflected sheet at equal acceleration. In the optical integral the derivative of the variable share has positive sign with the inward convention and depends on the specified potential reference.

Replayed both exact controls successfully with the commands below. Historical fits and numerical significance were outside this check.

    .venv/bin/python -B experiments/R206/F01.py
    .venv/bin/python -B experiments/R206/F02.py
