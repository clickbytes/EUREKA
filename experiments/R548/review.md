# Independent review · R548

Scope: independently checked the frozen plan, analytical notes, and checker at execution checkout `fcbedf00c5d610fefc807de390add0ed804a423c`. Ran `.venv/bin/python -B experiments/R548/check.py`; all printed controls pass.

## Mandatory corrections

None found. For either sign of nonzero `k`, `d² exp(Y/k)/dY²=exp(Y/k)/k²>0`, so Jensen's direction and equality condition are correct. The endpoint chord bound uses the mean fraction `p` correctly for increasing or decreasing exponentials. Its gap is strictly concave in `p`; the stationary equation gives `exp(qp*)=(exp(q)-1)/q`, and the stated optimizer lies in `(0,1)` for every real `q≠0`. The `q=0` branch has zero gap.

The same-mean example is exact: the centered linear ramp has mean `μ` and average scale `e^μ sinh(a)/a`, strictly larger for nonzero real `a`. The Lipschitz/Hoeffding bound uses the full range `BT` and is a valid relative-gap ceiling. The one-percent arithmetic follows from `q=ln(1.01)`, `p*=ln(0.01/q)/q`; the absolute gap `1.2437896463e-5` and relative gap `1.2376118492e-5` are consistent. Offset scaling, the need for a calibrated zero for an absolute gap, and the distinction between averaging scale and exponentiating an averaged log are stated correctly.

## Optional clarifications

- The checker declares the ramp amplitude `a` positive, while the note allows any nonzero real `a`. Since `sinh(a)/a` is even and exceeds one for either sign, the proof covers the note; the symbolic control could use a real nonzero amplitude and make that symmetry explicit.
- The checker validates the stationary point equation and reports the one-percent values, but does not independently assert `0<p*<1` for general signed `q` or recheck the relative-gap quotient. Both follow from the displayed formulas; exact sign-case controls would improve coverage.
- The sharp upper chord endpoint is attained by a two-point exposure measure. The note correctly limits attainment for ordinary time densities and continuous records, so the sharpness language is appropriately scoped.
