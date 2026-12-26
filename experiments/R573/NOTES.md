# R573 · Constant-k transfer and affine comparison

**Status:** exact algebraic transfer examples and an obstruction; not a physical-law inference. The plan clock laws are dimensionless transfer examples only. In particular, no dimensional clock rate, calibration, or inference about nature is supplied here.

## Symbols and scope

Let a gate be a positive normalized exposure measure and define
\[
T_k[Y]=k\log\langle e^{Y/k}\rangle,\qquad k>0.
\]
For a uniform gate centered at proper time \(t_c\), half-width \(h\), and the prespecified proper-time line \(L(t)=a+st\), its comparator is the **gate image**
\[
T_k[L]=a+st_c+k\log\!\left(\frac{\sinh z}{z}\right),\qquad z=sh/k,
\]
with continuous value at \(z=0\). A midpoint comparator omits the last term and is wrong for finite aperture. The first nonzero correction is \(s^2h^2/(6k)\). A fixed centroid does not remove this aperture term.

The transfer is translation equivariant: \(T_k[Y+c]=T_k[Y]+c\). It is monotone and 1-Lipschitz in the sup norm, since \(Y\le Z+\epsilon\) implies \(T_k[Y]\le T_k[Z]+\epsilon\), with the reverse bound obtained symmetrically. But it does not commute with exposure averaging or with adding a nonconstant signal. For two equally weighted values \(A,B\),
\[
T_k[A,B] = (A+B)/2 + k\log\cosh((A-B)/(2k)),
\]
so the transfer gap is positive unless \(A=B\). For a small perturbation \(\epsilon f\),
\[
T_k[\epsilon f]=\epsilon\langle f\rangle + \epsilon^2\operatorname{Var}(f)/(2k)+O(\epsilon^3).
\]
Thus a constant-k known transfer has a nonlinear exposure-order correction even when the underlying baseline is affine. The affine case is special: an affine input has the closed gate image above, which must be evaluated separately at each row.

## Five frozen targets

- **BR1:** exact affine-line gate image and finite-aperture correction.
- **BR2:** positive-transfer monotonicity and sup-norm stability; expose noncommutation with a two-point positive gate.
- **BR3:** an affine-annihilating invariant applied to row residuals relative to each row's gate image. For equally spaced centers, \(r_3-3r_2+3r_1-r_0\) cancels any affine nuisance. Unequal centers require the corresponding divided-difference weights. This is a comparator identity, not a fit to naive midpoints.
- **BR4:** unmatched support is a separate timing branch: overlapping gates can have a contrast altered by a cell present in only one row. The three-cell exact witness in `check.py` demonstrates this dependence; it does not establish a timing budget for real data.
- **BR5:** short-span cumulant response, constant-k exact symmetric witness, and dynamic-calibration scope. The variance term is dimensionless only when \(Y/k\) is dimensionless; \(k\) has the units of \(Y\) in any dimensional application. The plan's clock examples take both as dimensionless.

## Obstruction and branches

A universal affine removal claim fails without further restrictions: after subtracting the correct gate image of \(L\), a nonconstant signal still contributes a gate-dependent log-moment term. Translation equivariance removes a constant offset, not the variance and higher cumulants of a varying signal. This is a precise algebraic obstruction to replacing the known transfer by an affine row correction for arbitrary positive exposures.

The requested R570 orientation `high, low, high, low, high` is treated as the signed witness orientation to test against the gate-image comparator. R573's five controls do **not** certify that the plan's oscillatory clock realizes that orientation; that requires the separate sign and aperture inequalities across its five gates. A fixed centroid preserves the baseline gate image but does not force the signal contrast. Nonlinear order matters because `T_k` is applied after exposure averaging. Timing mismatch matters because changing support changes the exposure functional. These are distinct failure branches.

All transfer identities are conditional on positive normalized exposures and constant \(k>0\). No simulation, external source, data, or empirical clock claim was used. Exact controls do not establish that the premises describe a physical clock.

## Completion after BR3 challenge · Transfer through real gates

E-530 · [Plan](PLAN.md) · [Initial audit](review.md) · [Second audit](review-2.md) · [Source](check.py) · [Full revised output](results.txt) · [Run record](RUN-001.md). Conditional clock transfer on one positive proper-time interval. EUREKA inputs c6f0d9b and the [R569 crossing proof](../R569/NOTES.md) at 8b869bd. Read-only STO input 27f8d868ed16cc121bd908dd641cb5859611d6a4. The draft's BR3 title is restricted to fixed affine **input lines** and matching translated apertures throughout. The following extension supports the wider detection theorem.

### BR1–BR2 · Signed order

For any finite nonzero $\kappa$ define $T_{\kappa,w}[Y]=\kappa\ln\int e^{Y/\kappa}dw$ on bounded real levels. For $\kappa<0$ both the inner and outer maps reverse order, so the resulting operator still preserves order. It sends a constant to itself and commutes with the addition of a common constant. If $|Y-Z|\le\epsilon$ throughout the exposure, the two pointwise inequalities $Z-\epsilon\le Y\le Z+\epsilon$ give $|T[Y]-T[Z]|\le\epsilon$. The variance term of the initial calculation has the sign of $1/\kappa$ for nonzero variance. This includes negative calibrated sensitivity when the corresponding physical ratio is inverted. If $\kappa=0$ the expression is undefined. Physical attenuation, a signed demodulation, dead time or time-varying sensitivity needs its own law.

At any affine $\ell(t)=a+s t$ a gate gives an effective proper-time location between the support endpoints for $s\ne0$. Indeed $T[\ell]=a+s t_{\rm eff}$ where $t_{\rm eff}=\kappa\ln\int e^{st/\kappa}dw\,/s$. This is sign-aware and independent of a. A mean of $\ell$ over normalized positive weights uses its ordinary centroid. For a known comparator and the same calibrated map on the signal, the pointwise condition $Y\ge\ell+m$ throughout a gate gives $T[Y]\ge T[\ell]+m$. The lower side uses the reversed inequality. This is the complete transfer needed for [the R570 pattern](../R570/NOTES.md). A uniform ideal margin larger than the **sum** of both row budgets suffices to force each sign under a rival. For an actual reported record the rejection threshold uses just the rival's box. At a tie the sign can be lost. Common waveform inside the rival's integral and its reference is essential. Two different model profiles may be compared if their reference responses either agree or their difference is charged.

### BR3 · The actual invariant and a failed replacement

On identical gates translated by centers $t_j$, $T_j[a+s t]=a+s t_j+\kappa\ln\langle e^{s u/\kappa}\rangle$ using the common relative displacement u in proper time. The last term is constant across the rows, even with known nonzero width. For equally spaced centers a second difference already annihilates this sequence. The displayed third contrast of the draft also annihilates it. For **an arbitrary signal** f under an affine nuisance,

$$T_j[a+s t+f]=T_j[a+s t]+\kappa\ln\int e^{f(t)/\kappa}\,d\widetilde w_{j,s},\qquad
d\widetilde w_{j,s}=\frac{e^{s t/\kappa}dw_j}{\int e^{s t/\kappa}dw_j}.$$

The new kernel depends on s. In a calibrated pair of equal-weight exposures at offsets ±h let the signal be +D at the late edge of the first row and zero everywhere else. Then the first residual after removal of the exact comparator is $\kappa\ln[(e^{-v}+e^{v+D/\kappa})/(e^{-v}+e^v)]$, $v=sh/\kappa$. Its derivative in v is nonzero at D nonzero. All other residual rows vanish. The third difference of these residuals therefore changes with the input slope. This invalidates an unrestricted affine-removal reading of the original BR3.

There is also a simple translation control. Translate a point gate across the fixed profile $g(t)=(t/T)^3$ at epochs $T,2T,3T,4T$. Its measured third difference is six for **every** nonzero signed $\kappa$. A profile fixed in the proper frame and translated kernels generally report a nonlinear sequence. A common shift of the level remains harmless.

### BR4–BR5 · Mismatched timing and slopes

If two exposure laws couple times within $\tau$ almost surely, then $|\ell(u)-\ell(v)|\le |s|\tau$ on the coupling. Applying the same order result on that joint probability space bounds the difference of the two ideal comparator images by $|s|\tau$ at any sign of the fixed response. No sup bound on an oscillator derivative is required. With only translated shifts the same value follows from constant translation of the line. If each support strays by at most $\tau$ around the same nominal time, comparison to the midpoint uses $|s|\tau$ and comparing the two possible kernels can cost $2|s|\tau$. For relative density error $dw'=(1+u)dw$ with $|u|\le\rho<1$, the change in the log line image is bounded by $-|\kappa|\ln(1-\rho)$ by comparing the positive integrals. Take the smaller proven budget when both premises hold. Prior slope information is needed for use of a deterministic uniform timing bound. At zero slope a common normalized constant passes through every gate. If the true and rival profiles differ but share the same translated shape within their own four or five rows, each line image differs by one common shift, absorbable in the rival zero at the same slope when their centering conventions permit.

For an exact overlapping-weight failure take five exposure windows with intersecting supports including two common times with distinct ideal levels from a monotonically increasing portion of one square. Alternate the weights concentrated at those times in the five rows. All levels then alternate around a constant despite arbitrarily small phase length. Their nominal timestamps alone do not order the representative times. Nonnegative signed-sensitivity conversion and gate order must be validated on the actual reporting model. If the sensitivity itself crosses zero within a window, using a constant signed k in the exponent is an extra premise.

The comparison requires one common proper-time origin and a fixed known nonzero signed calibration across the rows. Independent epoch offsets can remove the obstruction. Subtracting a transferred line leaves a slope-dependent tilt for nonlinear exposure.
