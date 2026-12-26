# R543 independent review

**Disposition: no mandatory correction.** I checked the frozen plan, derivation, all three signs of `K=Qa⁶`, and the symbolic controls.

The offset column is `L1=12HQ+2Q̇=2a⁻⁶(a⁶Q)̇`, so a constant offset is a symmetry on the interval exactly when `Qa⁶=K` is constant. The converse is sound: if this coefficient is not identically zero, two solutions of the induced linear equation cannot differ by a nonzero constant. Choosing two independent mode states gives a rank-two moment matrix at an epoch, and with the offset fixed by that converse it cannot be one square.

For `dτ=a⁻³dt`, `ṙ=−3Hr` and `Q=Kr²`; direct substitution gives `ẍ+3Hẋ+Qx=r²(x″+Kx)` and the third-order operator `Lz=r³(z‴+4Kz′)`. The time change is monotone for `a>0`; units remain consistent (`τ` is time and `K` has units time⁻²).

The sign cases are correct:

- `K>0`: every real third-order solution is `A+B cos(2√Kτ)+D sin(2√Kτ)`. With `R=√(B²+D²)`, the stated matrix has eigenvalues `0,2R`, hence is positive semidefinite rank at most one, including `R=0`. Its quadratic form is one real mode squared; the remaining constant is absorbed by the free zero.
- `K=0`: a square plus a constant has quadratic coefficient `D=q²`. If `D>0`, choosing the slope `√D` matches any linear coefficient; if `D=0`, a square requires the linear coefficient to vanish. For sums of squares, `D=0` forces every slope to vanish, hence also the linear coefficient. The `z=τ` obstruction is valid.
- `K<0`: each physical sum of squares has nonnegative coefficients of `e^{2√−Kτ}` and `e^{−2√−Kτ}`. Those coefficients are matched by the squared mode with their square roots, and its cross term is absorbed in the offset. Conversely a real field square cannot have a negative coefficient of either independent exponential; `−e^{2τ}` is therefore an obstruction for every constant shift when `K=−1`.

For `Q=μ+κa⁻³`, the coefficient simplifies to `6H(2μ+κa⁻³)`. Under the stated nonnegative coefficients with at least one positive, a nonzero `H` makes it nonzero; at constant `a` it vanishes. The distinct varying-background case `Q=Ka⁻⁶` is correctly separated. Equal records before averaging remain equal under a common linear gate operation; the notes also avoid claiming the converse for finite gates.

The checker verifies the transformed operator and representative controls, while the notes carry the full sign classification. It is not a standalone proof of the `K=0` and `K<0` necessity statements, but those coefficient comparisons are explicit and complete in the derivation. No sign, zero branch, units, or scope issue requires correction.
