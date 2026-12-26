# R523 · When does a time average still bound a clock drift?

E-480 · 2026-12-26 · execution of the frozen [plan](PLAN.md) at `ab6a04e`. Analytical result only; no simulations or new data. Inputs are R517 at `0dba8a5` and the earlier studies named in the frozen protocol. Conclusions below are conditional on the source, field, spatial, and gate assumptions stated here.

## Model, dimensions, and boundary

Use a canonical real scalar \(\phi\) with reduced Planck mass \(M\), in units \(\hbar=c=1\). Its field dimension is mass, and its homogeneous local value is the same one sampled by the clock and the source experiments. A dimensionless log-ratio shift is \(u(\phi)\); define the dimensionless field-space response \(g(t)=M\,du/d\phi\). The calibrated clock reading is \(Y=Y_0+k u\), with dimensionless known \(k\ne0\). Thus \(\dot Y=k g\dot\phi/M\) has units of inverse time.

Assume the leading, unscreened, long-range, quasistatic weak-field source law used in R517, a fixed spatial profile and source geometry, known signed test-pair responses \(d_i\ne0\), and source charges \(\mu(t)+f_i\). The instantaneous signed Eötvös response is
\[
 \eta_i(t)=2d_i[\mu(t)+f_i]g(t)^2.
\]
Here \(d_i,f_i,\mu,g,\eta_i\) are dimensionless. This does not cover screening, a short range, local backreaction, changing spatial profiles, or higher-order force terms. A gate \(w(t)\) is nonnegative, integrable, and normalized \(\int_I w(t)dt=1\); its units are inverse time. The normalized logged force is \(\bar\eta_i=\int_I w\eta_i dt\). A bound on \(\bar\eta_i\) is a bound on a signed mean, not on \(\int w|\eta_i|\) or a pointwise force.

## U1 · A shared gate extracts a squared-response mean

For two source channels with the *same* gate and \(f_i\ne f_j\), the arbitrary common charge cancels even if it varies in time:
\[
G_w\equiv\int_I w g^2dt
=\frac{\bar\eta_i/(2d_i)-\bar\eta_j/(2d_j)}{f_i-f_j}\ge0.
\]
If the signed averages are only known to satisfy \(|\bar\eta_i|\le E_i\) and \(|\bar\eta_j|\le E_j\), then
\[
0\le G_w\le \frac{E_i/(2|d_i|)+E_j/(2|d_j|)}{|f_i-f_j|}.
\]
The numerator is an outer interval bound; a claimed signed value that would make \(G_w<0\) instead contradicts this leading model (within its error interval). A common gate is essential if \(\mu(t)\) is unrestricted. A single source cannot remove the common charge. The identity bounds a mean square response, not the instantaneous response and not an absolute-value average.

## U2 · Matched clock slope and kinetic budget

For a canonical homogeneous field \(\rho_{kin}=\dot\phi^2/2\). If the clock-slope and kinetic-budget gates both equal \(w\), then weighted Cauchy gives
\[
S_w\equiv\int_I w\dot Ydt=\frac{k}{M}\int_I wg\dot\phi\,dt,
\qquad |S_w|\le\frac{|k|}{M}\sqrt{G_w\int_Iw\dot\phi^2dt}
=\frac{|k|}{M}\sqrt{2G_w\bar\rho_{kin,w}}.
\]
The right side has inverse-time units. It is a bound on that matched signed mean slope, not on instantaneous drift, a different gate's slope, or an endpoint difference. It requires a finite kinetic budget over the same support and the same proper-time measure. No cosmological density is inserted here; turning a model's energy budget into \(\bar\rho_{kin,w}\) needs its own dynamics and sampling assumptions.

## U3 · Different clock and kinetic kernels

Let \(v\ge0\), \(\int vdt=1\), be a clock-slope kernel, \(w\) the source gate, and \(h\ge0\) a kinetic-budget gate. For positive budgets, given \(\int wg^2dt\le G\) and \(\int h\dot\phi^2dt\le K\), the exact transfer bound is
\[
\left|\int v\dot Ydt\right|\le \frac{|k|}{M}\,C(v,w,h)\sqrt{GK},\qquad
C(v,w,h)=\mathop{\rm ess\,sup}_{t:wh>0}\frac{v(t)}{\sqrt{w(t)h(t)}}.
\]
This follows by writing the integrand as \((\sqrt w g)[v/\sqrt{wh}](\sqrt h\dot\phi)\). The factor is optimal for the function class constrained only by these two weighted budgets, without a field equation or extra restrictions linking response and trajectory. It is finite only if \(v=0\) almost everywhere where \(wh=0\), and the ratio is essentially bounded on the remaining support. If the product of budget weights vanishes on a clock-active set of positive measure or the ratio is essentially unbounded, no finite bound follows from these two budgets alone; one can concentrate admissible functions there. Equality requires the active support to lie where \(v/\sqrt{wh}=C\) and the two weighted factors \(\sqrt wg\) and \(\sqrt h\dot\phi\) to be proportional with aligned sign. If the essential maximum occurs only on a measure-zero set, the constant is sharp as a supremum but no nonzero ordinary square-integrable functions attain equality.

## U4 · Different source gates fail with unrestricted universal charge

For different gates \(w_i,w_j\), the normalized difference is
\[
\int w_i(\mu(t)+f_i)g^2dt-\int w_j(\mu(t)+f_j)g^2dt.
\]
The common charge no longer cancels. Exact invisible witness: on \(I=[0,2]\), set \(w_i=1\) on \([0,1]\), \(w_j=1\) on \([1,2]\), \(g=1\), and \(\mu=-f_i\) on the first half and \(\mu=-f_j\) on the second. Both signed source averages vanish although \(G=\int wg^2dt=1\) for the uniform gate and \(g\) is nonzero. This is admissible under unrestricted time-dependent universal charge and invalidates an unconditional inference from mismatched source gates. The counterexample does not say real charges vary this way; it states what the plan's premises alone allow.

## U5 · Endpoint secant and continuous uniform least-squares slope

On one fixed interval \([0,T]\), for absolutely continuous \(Y\), the endpoint secant and the continuous uniform OLS slope are different linear functionals of \(\dot Y\):
\[
S_{sec}=\frac{Y(T)-Y(0)}T=\int_0^T\frac1T\dot Y(t)dt,
\qquad
S_{OLS}=\frac{\int_0^T(t-T/2)Y(t)dt}{T^3/12}
=\int_0^T\frac{6t(T-t)}{T^3}\dot Y(t)dt.
\]
Both kernels are nonnegative and normalized, but their weights differ. If source and kinetic budgets are uniform (\(w=h=1/T\)), the secant transfer factor is 1, whereas the OLS transfer factor is \(\max_t 6t(T-t)/T^2=3/2\). Thus a matched-mean bound does not transfer unchanged to OLS; \(3/2\) is the optimal uniform-gate multiplier. Its maximum occurs at one time point, so it is approached by concentrating weighted response and velocity around \(T/2\), not attained by nonzero ordinary \(L^2\) functions. The smooth witness \(Y=(t/T)^3\) gives \(S_{sec}=1/T\) and \(S_{OLS}=0.9/T\), showing the two estimators are not interchangeable. This is a same-interval mathematical comparison, not a reconstruction of any historical record.

## Findings and scope

U1–U3 provide conditional bounds only when the force law, common source gate, known source responses, canonical kinetic budget, and clock kernel relation all hold. U4 is an exact counterexample to removing the common-gate condition under time-variable universal charge. U5 gives the precise same-interval transfer factor and an estimator witness. There are no imported numerical limits or empirical detection claims. Next action: independent review of the gate hypotheses and support-hole equality statement.

Reproduce: `.venv/bin/python -B experiments/R523/check.py`.
