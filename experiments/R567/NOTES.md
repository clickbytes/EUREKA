# R567 · Local mass witness under the conditional energy normalization

E-524 · Session 75 · execution at `fa5de0413608d4588228b06740c3a5d8e4b70ccc`. The committed plan was read. Execution follows the user's more specific local_mass witness and four gate centers; this is recorded as a scope deviation because PLAN.md names a broader R565 transfer. Conditional algebra only; no empirical identification.

## Model, units and signed parameter domain

In one proper-time frame let the dimensionless response be

\[ y(t)=y_0+A(t_c/t)^2\{\sin^2(\omega t)+b\sin^2(3\omega t)\},\quad A>0,\ b>0. \]

Here \(t,t_c,L\) have time units, \(\omega\) inverse-time units, and \(A,b,y_0\) are dimensionless. Both mode weights have positive common sign. Put \(\beta=(2\omega t_c)^{-1}\), \(d=\omega L\), and choose \(\omega t_c=1200\pi+\pi/4\). Thus \(\beta>0\), and the specified development witness is

\[b=\frac{1-2\beta-d^2/2}{3+2\beta-27d^2/2}.\]

On \(0<\beta\le10^{-3}\), \(16\beta^2\le d\le10^{-2}\), both numerator and denominator are positive (the numerator is at least \(1-.002-.00005\), denominator at least \(3-0.00135\)); hence this is a positive pair. It is not a fitted parameter. The exact conditional energy premise is

\[2\omega^2 A(1+9b)=N=6H_0^2(0.315)(0.0085),\qquad A=\frac{N}{2\omega^2(1+9b)}.\]

The factor 9 is the squared frequency ratio. This fixes a conditional amplitude; it does not supply an observation or a lower bound for real fields.

## Five frozen targets

**BL1, parameter map.** R513's illustrative mass labels convert by \(\omega=m/\hbar\). With its Julian year and \(\hbar\), \(\omega=3.54788814685\times10^{-7}\) to \(2.43557726838\times10^{-6}\ {\rm yr}^{-1}\). For R513's illustrative matter clock \(H_0=67.4/(977.8\times10^9)\ {\rm yr}^{-1}\), \(t_c=2/(3H_0)=9.67161226508\times10^9\) yr. The phase condition is an integer-cycle-plus-quarter-cycle condition. These are unit conversions and a declared model epoch, not measured frequencies or an age determination.

**BL2, exact gate geometry.** Centers are \(t_c+(-L,-L/2,L/2,L)\), with normalized nonnegative exposure supported within radius \(L/40\) about each center. Consequently the phase support radius is \(\omega L/40=d/40\); the gate centers themselves are at dimensionless offsets \((-d,-d/2,d/2,d)\). A constant \(y_0\) cancels from every difference. The supplied \(b(\beta,d)\) and the phase choice are the development witness for R565's alternating cubic contrast, whose center-only distance target is \(A d^3/2\). The exposure uncertainty is handled below rather than treating centers as point readings.

**BL3, normalization and required per-reading error.** If the two closed hypothesis sets each have deterministic per-reading error \(\epsilon\), a sufficient exclusion condition from a model distance \(D\) is \(D>2\epsilon\). Charging each side \(A d^3/8\) for exposure support leaves center-distance margin \(A d^3/2-2(A d^3/8)=A d^3/4\). Thus sufficient is \(2\epsilon<A d^3/4\), or \(\epsilon<A d^3/8\), provided the R565 center-distance bound applies to the signed parameter choice above. Equivalently \(\epsilon < N d^3/[16\omega^2(1+9b)]\). This is a sufficient margin, not an upper obstruction and not a measured capability. At 10- and 40-year full gate spans set \(L=5,20\) yr respectively, so \(d=\omega L\); for the endpoint masses the values are \(d=1.77394\times10^{-6},1.21779\times10^{-5}\) (10 yr span) and four times these (40 yr span). The resulting tolerance depends on \(b\) through the declared \(\beta,d\), and scales as \(d^3/\omega^2\). No drift-per-year limit is substituted for a point error.

**BL4, slope and gain fragility.** Let \(r(x)\) be the dimensionless local residual after removing the fitted constant, with \(x=2\omega(t-t_c)\); write its residual linear coefficient as \(s_x\), so locally \(r(x)=r(0)+s_xx+\cdots\). At the outer gates \(|x|=2d\), a sufficient small-error condition to keep the slope contribution below the per-side exposure budget is \(2d|s_x|\le A d^3/8\), i.e. \(|s_x|\le A d^2/16\). A fractional calibrated gain error \(g\) on a response of scale at most \(A\) is similarly safe under \(|g|\le d^3/8\). For a timing offset \(\delta t\), the exact first-order condition is \(2\omega|\delta t|\,\sup|r'(x)|\le A d^3/8\); hence \(|\delta t|\le A d^3/[16\omega\sup|r'|]\) on the stated support. These are conservative local sufficient bounds. The derivative supremum must be bounded over the actual calibration interval; no unprovided timing precision is inferred. A shared unknown constant clock zero is absorbed by \(y_0\), but a timing error changes phase and envelope and is not.

**BL5, physical feasibility boundary.** R513's 7.4e−30 to 5.08e−29 eV masses are illustrative conditional labels only. The tiny phase spans and cubic tolerances above do not establish that the real clock has the assumed square response, common-sign sensitivity, coherent frequencies, matter-era proper-time law, calibrated gain, or matched exposure kernels. No empirical comparison is made because no stored record here is shown to have the same dimensionless log-response units, time support, and covariance. The feasibility obstruction is the missing transfer from this conditional oscillator normalization to an actual co-sited, calibrated local clock record.

Reproduce only with `.venv/bin/python -B experiments/R567/check.py` (Python 3.12.16, SymPy 1.14.0). The script checks exact parameter positivity at the development-domain corner, the exact expression, phase convention and normalization inputs. It does not check the R565 global gate-distance theorem; that remains a stated conditional dependency.
