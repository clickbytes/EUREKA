# R521 · Two sources bound the visible gradient of several fields

E-478 · 2026-12-26 · analytical execution of the frozen plan. No simulations, new measurements, or source-lab edits. This is a conditional leading-law result, not a joint observational fit.

## Assumptions and variables

Work in units \(\hbar=c=1\) with reduced Planck mass \(M\). Let \(\boldsymbol\phi=(\phi^1,\ldots,\phi^n)\) be canonically normalized scalar fields and let \(u\) be a dimensionless log ratio. Define the dimensionless field-space gradient

\[
\mathbf g=M\nabla_{\boldsymbol\phi}u,\qquad
\boldsymbol\alpha_X=M\nabla_{\boldsymbol\phi}\ln m_X.
\]

For source \(i\), assume \(\boldsymbol\alpha_i=\mathbf h+f_i\mathbf g\), with arbitrary common vector \(\mathbf h\). For the selected ordered test-body pair in experiment \(i\), assume \(\boldsymbol\alpha_A-\boldsymbol\alpha_B=d_i\mathbf g\), where signed \(d_i\) is the known difference in response to \(u\). These assumptions require the same field-space direction \(\mathbf g\) to control the tested mass responses and the clocked ratio. The scalar force is leading, weak-field, unscreened, and long range over each source-to-test baseline; source response is quasistatic. No statement about finite-range or screened forces follows.

## S1–S2 · Signed two-source relation and cancellation

In the standard reduced-Planck normalization, scalar exchange gives the leading differential acceleration \(\eta_i=2\boldsymbol\alpha_i\cdot(\boldsymbol\alpha_A-\boldsymbol\alpha_B)\). Therefore

\[
X_i\equiv\frac{\eta_i}{2d_i}
=\mathbf h\cdot\mathbf g+f_i\lVert\mathbf g\rVert^2,
\qquad(d_i\ne0).
\]

The signs of \(d_i\) and \(\eta_i\) are retained. For two sources with possibly different test pairs,

\[
X_E-X_S=(f_E-f_S)\lVert\mathbf g\rVert^2.
\]

Thus an exact signed pair of measurements with \(f_E\ne f_S\) determines the nonnegative invariant

\[
\lVert\mathbf g\rVert^2=\frac{\eta_E/(2d_E)-\eta_S/(2d_S)}{f_E-f_S}.
\]

The common vector \(\mathbf h\), including components transverse to \(\mathbf g\), cancels. Its projection along \(\mathbf g\) remains an unconstrained nuisance in either individual source channel.

Zero branches: if \(d_i=0\), that experiment has no differential response and \(X_i\) is undefined; it cannot enter the subtraction. If \(f_E=f_S\), subtraction cancels \(\mathbf h\) but also removes all \(\lVert\mathbf g\rVert^2\) information. If \(\mathbf g=0\), both source differences vanish and the ratio is clock-insensitive. A single-source limit cannot bound \(\lVert\mathbf g\rVert\) when \(\mathbf h\) is arbitrary: choose \(\mathbf h=-f_i\mathbf g+\mathbf h_\perp\) with \(\mathbf h_\perp\cdot\mathbf g=0\). For absolute upper limits \(|X_i|\le L_i\), the sharp box implication is \(|f_E-f_S|\lVert\mathbf g\rVert^2\le L_E+L_S\); equality is attainable by setting \(X_E=L_E\), \(X_S=-L_S\) (or reversing both signs).

## S3 · Clock rate and kinetic budget

At a common event and in the same canonical field coordinates,

\[
\dot u=\frac{\mathbf g\cdot\dot{\boldsymbol\phi}}{M},\qquad
|\dot u|^2\le \lVert\mathbf g\rVert^2\frac{\lVert\dot{\boldsymbol\phi}\rVert^2}{M^2}.
\]

If the instantaneous kinetic budget is \(\frac12\lVert\dot{\boldsymbol\phi}\rVert^2\le\rho_{\rm kin,max}\), then

\[
|\dot u|\le\lVert\mathbf g\rVert\frac{\sqrt{2\rho_{\rm kin,max}}}{M}.
\]

Equality requires both saturation of the kinetic budget and \(\dot{\boldsymbol\phi}\) parallel or antiparallel to \(\mathbf g\). A transverse velocity is an exact counterexample to any positive lower drift claim: for \(\mathbf g=(3,4)\) and \(\dot{\boldsymbol\phi}\propto(-4,3)\), the kinetic energy is nonzero while \(\dot u=0\). With the illustrative R511 budget \(\rho_{\rm kin,max}=3M^2H_0^2\Omega_m x\), the upper rate is

\[
|\dot u|\le H_0\sqrt{6\Omega_m x\lVert\mathbf g\rVert^2}.
\]

This is instantaneous. It does not imply a drift of one sign over an exposure or a cosmological history. Reading the local clock as this derivative also assumes its sampled fields follow the common homogeneous background at the event.

## S4 · Relation to earlier conventions

For one canonical scalar, R448 writes \(\beta=M\,du/d\phi\); hence \(\lVert\mathbf g\rVert=|\beta|\). If the common source vector is aligned as \(\mathbf h=c\mathbf g\), R521's equation becomes \(X_i=(c+f_i)\beta^2\), and the R448 convention \(du/d\Phi=2(c+f_i)\beta^2\) gives \(\eta_i=d_i\,du/d\Phi\). R448 therefore has an extra alignment and specified-\(c\) premise absent from the arbitrary-\(\mathbf h\) two-source cancellation.

R478/R474 use \(q=d_h-d_g\) and \(\beta=q/\sqrt2\), because \(\kappa M=1/\sqrt2\). In R521's one-field, linear two-origin limit this means \(\lVert\mathbf g\rVert=|q|/\sqrt2\), not \(|q|\). R478's reviewed full fit reports \(|q|\simeq4.45\times10^{-5}\), or \(|\beta|\simeq3.15\times10^{-5}\); it uses a larger data set and a statistical fit, so that number is not directly interchangeable with the hard absolute-scale illustration below.

## S5 · Conditional scale illustration

Use only the archived scales requested by the plan: \(|\eta_E|\le2.5\times10^{-12}(0.00283)=7.075\times10^{-15}\); \(|\eta_S|\le2.1\times10^{-13}\); \(|d_E|=0.00283\); \(|d_S|=0.005241\) (R517's Be-minus-Al convention); and \(f_E-f_S=0.081-0.053=0.028\). Treat these as separate absolute caps for an algebraic envelope, not simultaneous observations or a joint confidence region. Then

\[
L_E=\frac{7.075\times10^{-15}}{2(0.00283)}=1.2500\times10^{-12},\quad
L_S=\frac{2.1\times10^{-13}}{2(0.005241)}=2.0034\times10^{-11},
\]
\[
\lVert\mathbf g\rVert^2\le\frac{L_E+L_S}{0.028}=7.6016\times10^{-10},\qquad
\lVert\mathbf g\rVert\le2.7571\times10^{-5}.
\]

For the R511 illustrative share \(x=0.0085\), \(H_0=67.4/(977.8\times10^9)\,\mathrm{yr}^{-1}\), and \(\Omega_m=0.315\), saturating its kinetic budget gives the conditional ceiling \(|\dot u|\le2.4088\times10^{-16}\,\mathrm{yr}^{-1}\). The source limits come from different experiments and are not same-epoch data. This number is a scale comparison only; it is not an empirically combined limit.

For comparison under R448's stronger aligned-source premise and the corrected Earth charge \(f_E=0.081\), the Earth cap alone gives \(|\beta|\le\sqrt{2.5\times10^{-12}/[2(c+0.081)]}\): \(1.846\times10^{-6}\) for \(c=2/7\), or \(3.928\times10^{-6}\) for \(c=0\). At the same illustrative kinetic budget these correspond to \(1.613\times10^{-17}\) and \(3.432\times10^{-17}\,\mathrm{yr}^{-1}\). They are smaller because \(\mathbf h=c\mathbf g\) is fixed instead of arbitrary. No combined confidence or experimental statement is inferred.

The S5 box bound is sharp algebraically but does not establish a common local gradient across the distinct epochs, a long-range mediator, or a particular field trajectory. More fields do not improve the clock bound without direction information: parallel velocity saturates it, transverse velocity gives zero. The derivation is conditional and makes no novelty claim.

Reproduce with `.venv/bin/python -B experiments/R521/check.py`. The check verifies the signed symbolic identities and exact rational box arithmetic; it does not verify physical premises or combine data statistically.
