# R75 · T03 finite scale response and T04 composition confound

**Status:** exact consequences of the pinned two-origin mass model and conventional relativistic kinematics. They do not establish that transition energies follow total rest-mass coefficients.

## T03 · Exact finite S2 response

In the objectivity S2 toy model, `m_X=a_X Lambda+b_X v` with positive mass and nonnegative coefficients. Define `z=v/Lambda>0`, `t=ln z`, and the instantaneous Higgs-made fraction `f_X=b_X z/(a_X+b_X z) in [0,1]`. For species A,B the exact finite ratio change from z0 to z1 is

`Delta ln(m_A/m_B) = ln[(a_A+b_A z1)/(a_A+b_A z0)] - ln[(a_B+b_B z1)/(a_B+b_B z0)]`

`= integral_(t0)^t1 (f_A-f_B)dt`.

Thus the first-order S2 approximation is `(f_A(t0)-f_B(t0))Delta t`. Since `df_X/dt=f_X(1-f_X)`, the quadratic term is

`1/2 [f_A(1-f_A)-f_B(1-f_B)](Delta t)^2`.

Each `f(1-f)` lies in `[0,1/4]`, so the second derivative of the log-ratio has absolute value at most 1/4. The error after the linear approximation is bounded by `(Delta t)^2/8` for any signed finite interval, with no small-step assumption; the quadratic Taylor remainder after including the displayed second-order term is bounded by `|Delta t|^3/24`, because `max_{0<=f<=1}|f(1-f)(1-2f)|=1/(6sqrt(3))`, so the difference of the two third-derivative terms is at most `1/(3sqrt(3))<1/4`. These are conservative universal bounds. If a_X=0 or b_X=0, f is identically 1 or 0 respectively and the same bounds hold by continuity. If a_X=b_X=0 the mass is zero and the model is invalid.

**Transition sensitivity is not total-mass sensitivity.** Suppose two internal levels have positive masses `m_1=a_1 Lambda+b_1v`, `m_2=a_2Lambda+b_2v`, and transition energy proportional to `Delta m=m_2-m_1>0`. Its logarithmic sensitivity to z is

`f_transition = d ln(Delta m)/d ln z = (f_2 m_2-f_1 m_1)/(m_2-m_1)`.

This need not lie in [0,1] and is not the Higgs fraction of the whole atom. Explicit current-point example in units `Lambda=v=1`: level 1 has `(a1,b1)=(0.8,0.2)`, `m1=1`, `f1=.2`; level 2 has `(a2,b2)=(.4,1.6)`, `m2=2`, `f2=.8`. Then `Delta m=1` and `f_transition=(1.6-.2)/1=1.4`. All coefficients and level masses are positive. This is a consistent algebraic two-level instance of the source toy model, not an assignment of actual atomic transition coefficients. Treating the total mass coefficient as the transition sensitivity would miss this distinction.

## T04 · Equal kinetic energy versus matched gamma

For mass m and kinetic energy T, `gamma=1+T/(mc²)`. Under the SR null, ideal-clock rate is `1/gamma`. Under the distinct conditional P024 affine-rate model, with a common share `b in [0,1]`, the rate is `R=b+(1-b)/gamma`. At equal kinetic energy T for masses A,B,

`rho_b(T)=R_A/R_B = [b+(1-b)/(1+T/(m_Ac²))]/[b+(1-b)/(1+T/(m_Bc²))]`.

For equal-T settings T1,T2 the exact double ratio is `K_b=rho_b(T2)/rho_b(T1)`. It is generally not one when masses differ and T1≠T2, even though b is common: the unequal gamma values cause the apparent composition trend. At `b=0`, this reduces to the SR result `rho_0(T)=(1+T/(m_Bc²))/(1+T/(m_Ac²))`. At `b=1`, both rates equal one and `K_b=1`.

At matched gamma, set `T_A=(gamma-1)m_Ac²`, `T_B=(gamma-1)m_Bc²` at each setting. With a common b, `R_A=R_B=b+(1-b)/gamma`, so the double ratio is exactly 1 under this model too. If species have different shares b_A,b_B, equal gamma need not make their rate ratio one; the shared-b premise must be calibrated. Fixed kinetic energy is therefore not a substitute for a matched gamma protocol.

For small T/(mc²), `1/gamma=1-T/(mc²)+O(T²)`, so the rate contrast depends on the masses even with the SR-null/common-share law. At T=0, K=1. Equal masses also give K=1. Negative kinetic energy is outside the domain.

## Pinned-source comparison and provenance

`related/SPECIAL-THEORY-OF-OBJECTIVITY/proofs/scale.py` defines S2 for total masses `a_X Lambda+b_X v`, derives `d ln(m_A/m_B)=(f_A-f_B)d ln(v/Lambda)`, and its symbolic check differentiates total mass. It does not derive transition-energy sensitivities. `related/mass-confusion/docs/material-time.md` explicitly cautions against equating total rest energy with a measured transition energy and calls for matched gamma, isotope/charge/transition preparation. It notes `gamma=1+T/(mc²)` and gives an OH− scale illustration. These source limits are preserved. No empirical composition law or frequency shift is claimed.

## Verification

`composition_check.py` verifies the exact S2 ratio and derivatives, finite linear/quadratic error bounds for both signs, the positive two-level example, and both the SR-null and P024 common-share equal-T double ratios and matched-gamma controls at 50 digits. It includes rest, equal-mass, and invalid zero-total-mass controls. Normalized tolerance is 1e-8.
