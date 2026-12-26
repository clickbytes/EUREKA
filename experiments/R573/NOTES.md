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
