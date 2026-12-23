# R73 · T03 controlled continuum expansion and T04 nonlinear momentum map

**Status:** exact consequences of the cited lattice/Hamiltonian formulas; physical identification with measured clocks or SI speeds remains conditional.

## T03 · Walk continuum expansion

For D1-043's positive branch, `cos omega=cos k cos theta`, with `k=lambda p`, `theta=lambda m`, fixed p and m>0. Put `E=sqrt(p²+m²)` and take positive sufficiently small lambda so `|k|,theta<pi/2`. Series inversion about omega=0 gives

`omega = lambda E - lambda³ p²m²/(6E) + O(lambda^5)`.

The remainder is local for fixed finite p,m as lambda→0, away from branch/zone boundaries; it is not uniform when p,m scale with 1/lambda. Differentiating at fixed theta or k as appropriate,

`v=omega_k = p/E - lambda² m² p(p²+2m²)/(6E³) + O(lambda^4)`,
`D=omega_theta = m/E - lambda² p² m(2p²+m²)/(6E³) + O(lambda^4)`.

The continuum limit satisfies `v²+D²→1`. At finite lattice spacing D1-043's exact relation is `D²+v²/c_lim²=1`, where `c_lim=cos(theta)` is the walk's own limiting group speed. Thus the naive SEED-shaped lattice slack is

`D²+v²-1 = -v² tan²(theta) <=0`,

with leading term `-lambda² p²m²/E² + O(lambda^4)`. It vanishes at rest p=0 and in the zero-gap limit m→0 (within the corresponding limiting domain). It is not an exact violation of D1-043: it comes from comparing v to unit speed instead of `cos(theta)`. SEED's `beta²+g²=1` is a separate postulate for a homogeneous Hamiltonian; this walk comparison is a controlled continuum transformation, not evidence that the postulate is universal.

The expansion has a lattice correction of order lambda² in rates and norm slack, while the phase correction first appears at order lambda³. Rates are dimensionless lattice quantities. Restoring SI requires spacing/step calibrations and does not identify `cos(theta)` with measured c automatically.

## T04 · Nonlinear momentum transform

D1-084 takes `H(k,m)=sqrt(P(k)²+m²)`, where P is real and differentiable. Its gap response and group velocity are

`R=H_m=m/H`, `v=H_k=P P'/H`.

Exactly, `R²+(v/P')²=1` wherever P'≠0; the undivided statement is `R²+P²/H²=1`. Thus the SEED norm holds in transformed momentum `pi=P(k)` with velocity `dH/dpi=P/H`. The physical group velocity with respect to the original k is multiplied by P'. Same physical speed is retained only if P' is the calibrated constant scale (or if one deliberately changes the momentum/coordinate convention and calls pi the physical momentum). For P'=c constant, `R²+(v/c)²=1`, matching SEED's dimensionless norm. A nonlinear reparameterization cannot retain the same group speed at all k merely by relabeling the energy.

For `P(k)=sin k`, `H=sqrt(sin²k+m²)`, `R=m/H`, `v=sin k cos k/H`, and `R²+(v/cos k)²=1` where cos k≠0. At cos k=0, P'=0 and the quotient form is undefined, though the undivided identity remains valid; there v=0 while R<1 for m>0. This is not a constant-limiting-speed SEED relation in the original k coordinate. The linear control `P(k)=c k` gives `v=c²k/H`, `R=m/H`, and the ordinary normalized norm.

**R205/F01 correction.** The previous claim that D1-084's P''=0 is sufficient on an interval with P≠0 omitted the nonzero slope premise. A constant nonzero P gives v=0 for all m but R varies. D1-074's local sufficiency hypothesis H_kk≠0 fails there. See the [proof and counterexample](../R205/F01.md). Affine P with nonzero slope is the common-time case; periodic differentiable P on the full Brillouin circle cannot be globally linear. `sin k` therefore has a phase-dependent P' and no exact common-time calibration over the zone. This identity was already present in checked D1-084; the comparison of transformed momentum with SEED's homogeneous variables is the present conditional transformation.

## Provenance and evidence status

Pinned time-matters D1-043 gives the walk dispersion and exact rate/speed identity; D1-060 gives an equivalent unit-vector identity; D1-084 gives the nonlinear P(k) proposition and its common-time condition. SEED `dispersion-control.md` explicitly postulates the homogeneous norm and warns it is an input. The lattice series and variable change do not establish empirical clock coupling or Lorentz symmetry. Source status is retained.

## Verification

`continuum_check.py` checks exact lattice identities symbolically, the lambda expansion coefficients independently by high-precision finite differences, the exact slack and leading coefficient, and P=sin(k) versus P=ck including P'=0. Numeric controls use 50 digits and tolerance 1e-8 for normalized quantities.

Coordinator correction: the early derivation had the wrong sign and factor `v² sin²(theta)` for the uncalibrated norm residual. The independent script used the corrected `-v² tan²(theta)`; the written result above now matches the test and D1-043.
