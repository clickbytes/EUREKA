# R95/T01–T02 · Warm free-energy null and caloric reconstruction

## Pressure reconstruction and null function

For a one-species fluid in local reversible thermodynamic equilibrium,
define Helmholtz free density \(F(n,T)\), with number density (n>0),
temperature (T\ge0), pressure
\(P=nF_n-F\), entropy density \(s=-F_T\), energy density
\(\epsilon=F+Ts\), chemical potential \(\mu_{ch}=F_n\), and fixed-(n)
heat-capacity density \(c_V=\partial_T\epsilon\). At fixed temperature,
\[
\partial_n(F/n)=\frac{nF_n-F}{n^2}=\frac{P}{n^2}.
\]
Therefore a known pressure law reconstructs
\[
F(n,T)=n\left[C(T)+\int_{n_*}^{n}\frac{P(\tilde n,T)}{\tilde n^2}
                                      d\tilde n\right].
\]
The arbitrary differentiable (C(T)) is a pressure null direction:
\(F\mapsto F+nC(T)\) leaves the full (P(n,T)) unchanged. It changes
the caloric variables by
\[
\Delta s=-nC'(T),\quad
\Delta\epsilon=n[C(T)-TC'(T)],\quad
\Delta\mu_{ch}=C(T),\quad
\Delta c_V=-nT C''(T).
\]
With (k_B=1), (F,P,\epsilon,s,c_V) are respectively energy density,
energy density, energy density, entropy density, and heat-capacity density;
\(C) is energy per particle and these shifts carry the matching factors
of (n).

## Two positive caloric models with identical full pressure

In normalized units on (1\le n\le2,\ 0\le T\le2\), choose
\[
P(n,T)=n^2,\quad
F_A=n^2-\frac{a}{2}nT^2,\quad
F_B=n^2-\frac{a+b}{2}nT^2,
\qquad a=0.1,\ b=0.05.
\]
Both yield exactly (P=n^2), positive free density and positive chemical
potential on the stated compact domain. Their caloric variables are
\[
s_A/n=aT,\quad s_B/n=(a+b)T,\qquad
\epsilon_A=n^2+naT^2/2,\quad \epsilon_B=n^2+n(a+b)T^2/2,
\]
\(\mu_A=2n-aT^2/2\), \(\mu_B=2n-(a+b)T^2/2\), and
\(c_{V,A}/n=aT,\ c_{V,B}/n=(a+b)T\). Entropy and heat capacity are
positive for (T>0); both tend to zero at (T=0), satisfying this
third-law limit. The models are calorically different at every positive
temperature despite identical pressure and identical zero-temperature
energy calibration.

## What entropy and heat capacity calibrate

An entropy measurement determines (C'(T)) after subtracting the chosen
pressure-dependent primitive; integrating leaves one additive constant
in (C). An energy calibration at one reference temperature fixes that
constant. A full fixed-density heat-capacity curve determines $C''(T)$ at $T>0$ where both models have two temperature derivatives. See [R209/F03](../R209/F03.md).
Two integration constants remain. A third-law condition
\(\Delta s(0)=-nC'(0)=0\) fixes the slope constant, and a reference energy
fixes (C(0)). The third law alone does not determine the warm caloric
function.

Finite entropy and heat-capacity samples still leave smooth freedom. Add
to (C_A) the perturbation
\[
D(T)=\eta T^3(T-1)^3(T-2)^3,\qquad \eta=10^{-5}.
\]
At (T=0,1,2), (D,D',D'') all vanish, so the pressure, entropy,
heat capacity, and energy records agree at those temperatures. Between
the samples the thermodynamic functions differ. On (0\le T\le2),
product-rule bounds give \(|D'|\le192\eta T\) and
\(|T D''|\le2208\eta T\). Since (a=0.1>2208\eta), the perturbed
entropy and heat capacity remain positive at (T>0). The perturbation
also preserves (C(0)=C'(0)=0), so the stated third-law and zero-temperature
energy calibrations do not remove this finite-sample ambiguity.

## Verification

`warm_check.py` verifies the pressure null and caloric shifts exactly,
checks both positive reference models, and confirms the triple-root
perturbation preserves the sampled (C,C',C''). It scans the stated
finite domain at 60 digits and independently integrates (P/n^2=1) at
50 digits for pressure reconstruction. Full output:

```text
PASS exact pressure null, entropy/energy/chemical-potential/cV transformations
PASS two positive caloric models: common P=n^2, s_A/n=aT, s_B/n=(a+b)T, cV shifts positive
PASS hidden cubic-root perturbation preserves C,C',C'' at T=0,1,2 and changes between
60-digit minimum sampled s/n and cV/n on T in (0,2]: 0.000199999051467320812 0.000199998114349403914
analytic perturbation bounds: |delta s|/n<=192 eta T, |delta cV|/n<=2208 eta T; a=0.1>2208 eta
50-digit pressure integral= 0.7 linear exact= 0.7 absolute residual= 0.0
PASS positive finite-domain controls and pressure-integral reconstruction
```
