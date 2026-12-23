# R80/T03 · Cooling crossing and bounded absorption

Coordinator branch after reassignment. Frozen plan 422bccb.
Mass-confusion pinned 81f9c6d0a154d31adfbe349c9c9fe3fd56e9613f
C-0007 and analysis/scales.py provide the historical constant-mass
crossing. We reproduce it in the source de Sitter approximation,
then introduce a distinct conditional toy absorption law.

Define A=ħc³/(8πG k_B) so T_H=A/M, and CMB temperature
T_b(t)=T0 exp(-H_L t). At fixed mass M0, the positive crossing
time is t0=log(T0 M0/A)/H_L when the background starts hotter.
Use H_L=H0 sqrt(Omega_Lambda) and source constants. The reported
rounded crossing times are reproduced by cooling_check.py.

For the toy net law let K=ħc⁴/(15360πG²) (photon-only emission)
and choose B=K/A⁴ so the net derivative is zero at T_b=A/M:
dM/dt=-K/M²+B M² T_b⁴. This is a declared blackbody-balance
model, not a claim about exact absorption cross sections,
greybody factors or an actual future black-hole environment.

Before the first crossing the ODE gives dM/dt>=0, hence M>=M0.
Dropping the negative emission term yields
d(1/M)/dt >= -B T0⁴ exp(-4H_L t). Define
zeta=B M0 T0⁴/(4H_L). When 0<=zeta<1 the integrated inequality
gives M(t)<=M0/[1-zeta(1-exp(-4H_L t))] <= M0/(1-zeta).
Before first crossing the mass cannot fall or blow up under this bound.
Continuity gives a first crossing in

t0 <= t_cross <= t0 - log(1-zeta)/H_L.

Indeed the lower bound follows because M>=M0, and at the upper time the
bound forces T_b M/A<=1. This is a rigorous bound within that toy
ODE, for positive finite coefficients and the stated initial condition. Units:
A in K kg, K in kg³/s, B in 1/(kg s K⁴), zeta dimensionless.
For zeta>=1 this particular bound is unavailable; no blow-up or
crossing conclusion follows. The constant mass result is a good
approximation only if the shift bound is small. The numerical
values use the historical inputs only.
