# R517 independent review

Scope: frozen plan and the two-source law, source charges, arithmetic, and error propagation. Reviewed `PLAN.md`, `NOTES.md`, `check.py`, `results.txt`, R454, R492, R511, R444, and R485. No source repository was modified and no simulation was run.

## Verdict

**No mandatory correction found.** R517's identification result is conditional on its stated calibrated, nonzero clock coefficient; known unequal source weights; common time gates; fixed response coefficients; and leading unscreened law. Under those premises its two slopes determine (C) and the common additive charge \(\mu\). This is an algebraic implication, not a measured detection.

## Independent checks

- R454 uses \(\eta = 2\Delta f(c + f_E)(C\phi/M)^2\). With \(u=C\phi^2/(2M^2)\), this is \(\eta = 4\Delta f(c + f_E) C u\). R517's \(d_i\) is the signed test-body charge difference and its \(\mu + f_i\) is the source charge. Thus \(Z_i=A_i+(\mu+f_i)Cu\) follows, including its normalization by \(4d_i\). Differencing two common-gate records removes each constant \(A_i\); using \(Y=Y_0+ku\) gives \(s_i=C(\mu+f_i)\). The stated formulas for \(C\) and \(\mu\) follow when \(f_a\ne f_b\) and \(s_a\ne s_b\). The latter condition follows from \(C>0\) and unequal weights in the noiseless model.
- The determinant condition in O3 is the correct collinearity condition for \((Y,Z_i)\) after allowing an independent intercept. The equal-\(Y\), equal-weight, zero-\(k\), and common-perturbation cases are described consistently. A common multiplicative gain remains degenerate with \(C\), as stated.
- For independent per-epoch closed bounds, the error on \(\Delta Z_i\) is \(e_i/(2|d_i|)\), and the error on \(\Delta Y\) is \(2e_Y\). When \(y>e_y\), the extrema of the ratio over the rectangular box occur among the four listed corners. The separate direct-intersection prescription is needed when the denominator interval includes zero; its stated all-\(C>0\) case is valid when both numerator and denominator intervals include zero.
- Recomputed R492's charge difference \(Q(9,4)-Q(27,13)=-0.005241028369764533\). The source weights \(0.081\) (Earth) and \(0.053\) (Sun) match the R492 conventions used here. The Earth \(d_E=+0.00283\) is explicitly an orientation choice from the R444 scale. R485's \(2.1\times10^{-13}\) is correctly treated as a historical solar upper scale, not a paired-change uncertainty.
- Independently recomputed the R511 illustrative \(\Delta u=3.816545650524901\times10^{-21}\), normalized contrast \(0.028\Delta u=1.068632782146972\times10^{-22}\), and all four \(\Delta\eta\) values in the O5 table. `python -B experiments/R517/check.py` also exits successfully with all PASS lines.

## Optional clarifications

- O4 could say explicitly that the quoted sign guarantee \(z>e_z\) is a guarantee about the measured numerator \(z\), with the already-assumed \(y>e_y\); if \(z+e_z<0\), the positive-\(C\) model has no fit to that contrast.
- Keep the O5 node scale visibly illustrative when this result is reused: it inherits R511's assumed \(C=1\) and 0.85% share benchmark and is not an observational forecast or sensitivity estimate. The current text already labels it illustrative and says no paired detections are supplied.
