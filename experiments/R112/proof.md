# R112 proof · Two-channel spectral inverse

## Scope and notation

Let $x=\nu/\nu_c>0$ be lab frequency relative to the calibrated sharp rest threshold, and let $\mu_+$ and $\mu_-$ be finite, nonnegative, direction-labelled lab spectral energy-density measures (J/m$^3$). Their known total energy densities are $M_+=\mu_+((0,\infty))$ and $M_-=\mu_-((0,\infty))$. Define the inclusive upper tails
\[
U_j(q)=\mu_j([q,\infty)),\qquad q>0,\quad j\in\{+,-\}.
\]
The inclusive convention means an atom exactly at threshold is absorbed. No density or smoothness is assumed unless stated in T05. Let $\eta=\operatorname{atanh}\beta$. A boost sends the two collinear frequencies to $e^{-\eta}x$ for $+$ and $e^{+\eta}x$ for $-$, so their lab threshold locations are respectively $q_+=e^\eta$ and $q_-=e^{-\eta}$.

Write $P(\eta)$ for signed absorbed pressure, positive in the $+$ direction, and $Q(\eta)$ for unsigned absorbed energy flux divided by $c$. Both have pressure units (energy/volume), matching the units of $U_j$. P051/F01 gives the ideal absorption law; for these collinear directions the pressure magnitude equals the flux divided by $c$. Thus $P$ and $Q$ have the same unit, but distinct signs and channel semantics.

## T01 · Invert the two channels

The direction-resolved absorbed contributions are
\[
A_+(\eta)=e^{-2\eta}U_+(e^\eta),\qquad
A_-(\eta)=e^{+2\eta}U_-(e^{-\eta}).
\]
The squared Doppler factors are the energy-density (equivalently momentum-flux) factors in the boosted frame. Signed and unsigned readouts obey
\[
P=A_+-A_-,\qquad Q=A_++A_-.
\]
Solving this $2\times2$ linear system gives
\[
A_+=(Q+P)/2,\quad A_-=(Q-P)/2,
\]
and therefore, for any scanned threshold $q>0$,
\[
\boxed{U_+(q)=q^2\frac{Q(\ln q)+P(\ln q)}2},\qquad
\boxed{U_-(q)=q^2\frac{Q(-\ln q)-P(-\ln q)}2}.
\]
Each direction requires its own calibrated reading at the indicated rapidity. The inverse is exact for finite measures, including atoms. The necessary pointwise channel consistency condition is $Q\ge |P|$; in addition the recovered tails must lie in $[0,M_j]$ and be nonincreasing in $q$. With error bars, feasibility is a joint interval problem: for sorted thresholds $q_i$, recovered intervals $[l_i,u_i]$ admit a nonincreasing selection only if $u_i\ge l_j$ for every $i<j$ (and this condition is sufficient). Checking adjacent pairs against a local tolerance alone can miss a global conflict. Violations beyond a jointly feasible error assignment refute the ideal two-channel model or calibration.

## T02 · Exact tails, atoms and finite coverage

For a single line $\mu=w\delta_{x_0}$, $U(q)=w$ for $q\le x_0$ and $0$ for $q>x_0$. The inclusive tail is left-continuous in threshold: the line is still included at $q=x_0$, while the right limit excludes it. Two or more lines add by superposition. The code checks a threshold exactly on a line and thresholds on either side.

For rapidity coverage $|\eta|\le a$, both direction-resolved channels cover only
\[
q\in[q_{\min},q_{\max}]=[e^{-a},e^a].
\]
The known totals $M_j$ do not determine the unscanned spectral shapes. The aggregate energy density below $q_{\min}$ is determined as $M_j-U_j(q_{\min})$, but its internal distribution is not resolved by thresholds at or above $q_{\min}$. The tail at $q_{\max}$ gives the aggregate above that endpoint, but not its internal shape. At both endpoints the readings include atoms exactly at the endpoint. A scan of a line outside the interval can reveal only a zero tail (line below) or its total line weight as a constant tail (line above), not its frequency.

The two-channel reconstruction is stronger than the combined P051/F04 signed scan. From $P=A_+-A_-$ alone one equation contains two unknown directional tails; choosing a change in one tail and a compensating change in the other can leave $P$ unchanged. $Q$ supplies the missing independent sum.

## T03 · Error amplification and rapidity choice

Suppose measured pressure and flux-over-$c$ have absolute errors at most $\epsilon_P$ and $\epsilon_Q$ in pressure units. Then each separated contribution has error at most $\epsilon_A=(\epsilon_P+\epsilon_Q)/2$, and the recovered tail at threshold $q$ has error
\[
|\widehat U_j(q)-U_j(q)|\le q^2\epsilon_A.
\]
If both channels have a common bound $\epsilon$, this is $q^2\epsilon$, with worst amplification $e^{2a}$ over the symmetric finite scan. The error bars must also be intersected with $[0,M_j]$; the exact monotonicity check becomes a tolerance check between adjacent thresholds.

For a specified lab threshold $q$, the needed rapidity is fixed: $\eta=\ln q$ for the $+$ channel and $\eta=-\ln q$ for the $-$ channel. There is no independent rapidity optimization once the threshold and direction are fixed. A log-symmetric window $[e^{-a},e^a]$ minimizes the required maximum $|\eta|$ for a given log-frequency span centered on $\nu_c$. If a target feature can be moved by choosing the calibrated rest threshold, moving a feature with $q>1$ toward $q=1$ reduces $q^2$; for $q<1$, moving it toward $q=1$ increases this factor, and a lower threshold gives a smaller absolute tail-error factor. This is a calibration/design choice, not a way to improve a fixed threshold’s inverse.

## T04 · Finite-window null witness

Take scan range $|\eta|\le\ln2$, hence $q\in[1/2,2]$, and normalize each beam’s total energy density to one unit. Define two distinct $+$ spectra supported at $x=(1/10,1/5,2/5)$ with energy-density weights
\[
\mu_A=(5/12,1/12,1/2),\qquad
\mu_B=(1/4,7/12,1/6).
\]
Both have total energy one. Their dimensionless photon counts are equal:
\[
\int x^{-1}d\mu_A=\int x^{-1}d\mu_B=35/6,
\]
because the weight difference is $(1,-3,2)/6$ and $10-15+5=0$. Let both $-$ spectra be identical, for example $\delta_{1/4}$. Every $+$ line lies strictly below $q_{\min}=1/2$, so both recovered upper tails vanish at every scanned threshold. The $-$ tails coincide. Therefore both channel records $P,Q$ are identical throughout the finite scan, while the $+$ spectra differ.

Outside coverage, at $q=2/5$, the $+$ tails differ: $U_{+,A}=1/2$ and $U_{+,B}=1/6$. This gives an explicit separating threshold and demonstrates that equal total energy, equal photon count, and exact two-channel data on a finite rapidity interval still do not identify arbitrary spectra globally. It does not show nonuniqueness inside the scanned tail interval. Separately, any finite grid of sampled thresholds has an unprobed open gap: for any three ordered frequencies $x_1<x_2<x_3$ in that gap, the vector $v=(x_2^{-1}-x_3^{-1},x_3^{-1}-x_1^{-1},x_1^{-1}-x_2^{-1})$ annihilates both total energy and inverse-frequency count; a sufficiently large positive baseline and small perturbations $\pm\lambda v$ produce distinct positive spectra with identical tails at every grid node. This is finite-grid loss even inside a continuously scanned window.

## T05 · Band and smooth spectral targets

For $q_L\le a<b\le q_H$ inside the continuously scanned window, the half-open band energy is exactly
\[
\mu_j([a,b))=U_j(a)-U_j(b).
\]
This remains true with atoms, with the stated inclusive tail convention. If only sampled thresholds are available and endpoints are rounded to the nearest grid node of mesh $h$, a density bound $d\mu_j/dx\le L$ implies endpoint bias at most $Lh/2$ each; with channel errors bounded by $\epsilon$, the band error is at most $2q_H^2\epsilon+Lh$. Without the density bound, atoms between sample nodes defeat such an interpolation guarantee.

For a smooth acceptance $\phi$ whose derivative is supported in $[q_L,q_H]$, with known total energy density $M_j$ and $\phi$ constant below $q_L$, Stieltjes integration gives
\[
\int\phi(x)d\mu_j(x)=\phi(q_L)M_j+\int_{q_L}^{q_H}\phi'(q)U_j(q)dq.
\]
For continuous tail data with uniform channel error $\epsilon$, the target error is at most $\epsilon\int_{q_L}^{q_H}q^2|\phi'(q)|dq$. For grid data with spacing at most $h$ and density cap $L$, linear interpolation of a $L$-Lipschitz tail has error at most $Lh/2$; combining node noise and interpolation yields
\[
|\Delta\langle\phi\rangle|\le\left(q_H^2\epsilon+Lh/2\right)\int_{q_L}^{q_H}|\phi'(q)|dq.
\]
These are deterministic worst-case bounds, not a statistical noise model. No unrestricted smooth target or joint-direction spectrum is inferred beyond the measured window.

For comparison, P050/F02 recovers an angular measure from the third distributional derivative of its angular force kernel. Here separation of the two measured channels first exposes each spectral tail directly; recovering a density from that tail would require differentiation and would be noise-sensitive. The direct band and smooth-function bounds above avoid differentiating the data.

## Assumptions, source pins and reproduction

Registry assumptions A01–A05 state the measure, absorber, channel, finite-window, and optional density-bound premises. Upstream parents are EUREKA P051@1/F01 and F04 and P050@1/F02 (the angular scan inverse; P050/F03 is its noisy bound) at frozen EUREKA plan commit `61b8302108ac64046e8a39bc8e849ce86cfa6119`. SIRA N13 (`c3aba9c3d5674c2bb3574b4199a6ba1ce8501b3f`), MATTER (`bd4b4f2ed3e8a3b8c352ec05f1108e9a30c46323`) and SPECIAL-THEORY-OF-OBJECTIVITY (`27f8d868ed16cc121bd908dd641cb5859611d6a4`) were read as contextual inputs only; no claim from them is a premise or empirical validation. Reproduce with `python experiments/R112/check.py` from the repository root. See `experiments/R112/RUN-001.md` for the frozen plan hash and actual output.
