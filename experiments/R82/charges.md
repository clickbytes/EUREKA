# R82 · Two-source scalar charge inference and exact Eötvös inverse

**Status:** conditional weak, linear scalar-coupling model using pinned STO trace-coupling conventions. No empirical refit is performed.

## T02 · Two source compositions

In the N1 mapping of the pinned TC2, `d_q=d_h-d_g` and a source with known charge `Q_E` has scalar charge `alpha_E=d_g+d_q Q_E`. Define the dimensionless response observable `D_E=-d ln(v/Lambda)/dU`. TC2 gives

`D_E=d_q alpha_E=d_q d_g+d_q² Q_E = X+Y Q_E`,

where `X=d_qd_g` and `Y=d_q²>=0`. For two known source compositions Q1,Q2:

`Y=(D_2-D_1)/(Q_2-Q_1)`,
`X=(Q_2D_1-Q_1D_2)/(Q_2-Q_1)`.

This inverse exists exactly when Q1≠Q2. Real charge solutions require Y>=0; Y<0 is an incompatible data/model pair. If Y>0, `d_q=±sqrt(Y)` and `d_g=X/d_q`; the simultaneous sign flip `(d_q,d_g)->(-d_q,-d_g)` is unidentifiable from these products. Then `d_h=d_g+d_q`. If Y=0, compatibility requires D1=D2=0; it fixes d_q=0 but leaves d_g unrestricted. If Q1=Q2, only X+YQ is measured and there is a continuous rank-one degeneracy. If both observations are zero at one source, that alone does not force both charges to vanish because X and YQ can cancel for a single Q.

The pinned core-number source charges are composition-dependent small numbers (for example O `Q≈0.07879`, Fe `Q≈0.08344` under its listed DD charge formulas). Distinct Q values give rank two in `(X,Y)` but can be poorly conditioned when their difference is small: noise in each D is amplified by `1/|Q2-Q1|`. Source charge is not a probe charge and does not by itself determine a clock transition sensitivity.

## T04 · Exact Eötvös inversion and normalization

With kinetic coefficient `k>0`, the TC1 exchange law gives for probes A,B in the field of source E

`a_X=g_N[1+alpha_E alpha_X/k]`,
`alpha_X=d_g+d_q Q_X` (when d_e=0 and the stated N1 composition mapping applies).

Let `DeltaQ=Q_A-Q_B`, measured mean acceleration `abar=(a_A+a_B)/2>0`, and `D_E=d_q alpha_E`. Then exactly

`a_A-a_B=g_N (D_E/k) DeltaQ`,
`eta=2(a_A-a_B)/(a_A+a_B)=(a_A-a_B)/abar`,
`D_E/k = eta abar/(g_N DeltaQ)`.

This inversion is valid for nonzero calibrated `g_N`, nonzero `DeltaQ`, and finite positive measured mean. It does not linearize the Eötvös denominator; all source/probe common-coupling terms are already retained in abar. If DeltaQ=0, eta=0 regardless of D_E/k and this pair has no sensitivity. If abar=0 the Eötvös parameter is undefined. If g_N is not calibrated, only the product `g_N D_E/k` is identified by the differential acceleration. An unknown k leaves only `D_E/k`; TC1 fixes k=1 by matching Damour–Donoghue's scalar kinetic normalization and exchange coefficient. Choosing k=1/2 doubles the exchange term and no longer matches their equations 2 and 8 (TC7 failure control).

For weak scalar exchange, when the coupling corrections to the mean are small, `abar≈g_N` and `eta≈(D_E/k)DeltaQ`. This is only the first-order simplification; the exact inverse above uses the measured mean and remains valid beyond that approximation within the linear source/probe charge law.

## Source comparison and scope

STO `trace_coupling.py` fixes `kappa=sqrt(4πG)` and dimensionless `varphi=kappa phi`, not the reduced Planck normalization. TC2 is the affine two-source formula. TC1 gives the exact Eötvös denominator and says k=1 matches Damour–Donoghue normalization; TC7 preserves the failed half-kinetic-term variant. `core_numbers.py` supplies the Q_E composition estimates and N1 mapping. Objectivity S2/S3 provides a separate two-origin mass/acceleration interpretation; matching that map to scalar charges is conditional. Electromagnetic couplings, transition-specific sensitivities, nonlinear field response, source geometry and field screening are excluded.

## Verification

`charges_check.py` uses exact rational source charges and charge values to recover X,Y and the sign pair; it tests equal-source rank loss, Y<0 incompatibility, pure-trace and zero-charge limits. It independently computes exact probe accelerations and Eötvös eta, then recovers D_E/k with measured mean. SI control restores `g_N` in m/s² while charges and eta are dimensionless. Tolerances are exact symbolic/rational identities.
