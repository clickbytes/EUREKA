# R81/T02–T03 · Finite history trace averages

**Status:** exact conditional derivations and numerical controls. The flat dust+positive-Λ history is a GR background used to evaluate the O5 conditional closure; its inferred O5 Λ has the opposite sign, so it is not a self-consistent solution. The closed cycloid is an independent Λ=0 GR control. No empirical inference is made.

## Conventions and source status

Use signature −+++, cosmic proper time (t), and positive FLRW four-volume (dV_4=c a³(t) dt dV_c, with common c cancelling in averages), where (V_c) is a finite comoving coordinate volume. In SI, (T) is a stress-energy trace in Pa and (kappa=8pi G/c^4) has units m/J=Pa(^{-1})m(^{-2}); O5's conditional equation is (Lambda_{O5}=kappa\langle T\rangle/4), with (Lambda) in m(^{-2}).

Pinned source review: STO `proofs/closure.py` at `27f8d868ed16cc121bd908dd641cb5859611d6a4`, SHA-256 `297131d596f6a821e1eef42d2e995a1d9853150cb4d4482c3070e790aac5e0d5`. C1 derives the trace-subtracted equation and the Λ=κ<T>/4 relation when the averaged curvature term vanishes; C3 records dust (T=-\rho c^2) and its nonpositive sign; C4 explicitly treats a flat dust+Λ background with a fixed comoving volume and gives the historic average. These are source-local derivations/claims, not evidence that O5 describes our universe. `experiments/R80/histories.md` at current repository input (SHA-256 `e99802d56ff1758c3c26f87176310c37d10ef96bffc2831c2512f8091c85b7e5`) is the direct R80/T05 transformation of the pinned mass-confusion C-0002 Hubble-sphere count; it labels that as a changing physical boundary, not a fixed comoving collection. R80 is a computed conditional reformulation, not an independent observation.

## T02 · Flat dust+Λ, fixed comoving domain

Take Ωm,ΩΛ>0, Ωm+ΩΛ=1, no radiation, and normalize (a(t_0)=1). The flat Friedmann solution is

\[
a(t)=A\sinh^{2/3}(kt),\quad A=(\Omega_m/\Omega_\Lambda)^{1/3},\quad k=\tfrac32 H_0\sqrt{\Omega_\Lambda},\quad t_0=k^{-1}\operatorname{asinh}\sqrt{\Omega_\Lambda/\Omega_m}.
\]

Conserved dust gives ρm(t)=ρm0a⁻³ and (T(t)=-\rho_{m0}c^2a^{-3}). For a finite time record (t_i\le t\le t_f), the comoving-volume factor cancels:

\[
\langle T\rangle_{[t_i,t_f]}=
\frac{\int T a^3dt}{\int a^3dt}
=-\rho_{m0}c^2\frac{t_f-t_i}{I(t_i,t_f)},\quad
I=A^3\left[\frac{\sinh(2kt_f)-\sinh(2kt_i)}{4k}-\frac{t_f-t_i}{2}\right].
\]

This follows from (a^3=A^3\sinh^2(kt)) and the primitive (\int\sinh^2(kt)dt=\sinh(2kt)/(4k)-t/2). The numerator retains the minus sign from the −+++ dust trace; (I>0), hence the average and O5-inferred Λ are negative. Dimensions: (I) is time, so ρm0c²·Δt/I is Pa.

At the bang, (a^3\sim A^3k^2t^2). The four-volume denominator and the numerator are both integrable at (t=0): removing a cutoff interval ([0,t_i]) changes them by (O(t_i^3)) and (O(t_i)), respectively. Thus the finite-(t_f) average has a finite (t_i\to0^+) limit. For fixed (t_i), as (t_f\to\infty), (I\sim A^3e^{2kt_f}/(8k)), so the average tends to zero from below (linear numerator versus exponential denominator). This is a history-average limit, not a present local trace limit.

With the declared numerical controls Ωm=0.315, ΩΛ=0.685, (H_0=67.4\,\mathrm{km\,s^{-1}\,Mpc^{-1}}), the exact finite age has (H_0t_0=0.950985489951717382) and (H_0I(0,t_0)=0.267960757176551599). Using (\rho_{m0}=3H_0^2\Omega_m/(8\pi G)), the computed ⟨T⟩ is −8.57319530256×10⁻¹⁰ Pa and conditional ΛO5 is −4.45087602552×10⁻⁵³ m⁻². The cutoff (t_i=0.2t_0) gives ⟨T⟩/⟨T⟩(_{t_i=0})=0.804937600942. At (t_f=100/k), H_0 times the dimensionless average factor \(\langle T\rangle/(\rho_{m0}c^2)\) is \(-5.25871724656\times10^{-102}\), in inverse seconds. This logged product includes H_0 and is not the dimensionless ratio alone. The control (\Lambda_\mathrm{O5}<0) conflicts with the assumed positive-Λ GR background; it does not solve the coupled O5 equations.

### Why R80's Hubble-boundary record is different

R80/T05 integrates (M_H(t)dt), where each instant uses the mass inside that instant's physical Hubble sphere. Under its flat dust+Λ assumptions, the result is (\int_0^{t_0}M_Hdt=c^3/(6GH_0^2)), with units kg·s. It is not a four-volume average: it has neither the trace numerator nor division by (\int a^3dt), and the region changes with time. T02 instead keeps one finite comoving domain (physical volume proportional to (a^3)) and weights its material trace by positive four-volume. The two expressions therefore answer different boundary and weighting questions; no direct equality follows.

## T03 · Closed dust cycloid, Λ=0 control

For (a(\eta)=A(1-\cos\eta)), (t(\eta)=A(\eta-\sin\eta)/c), (0<\eta<2\pi), (dt/d\eta=A(1-\cos\eta)/c>0). Let ρmax be the density at maximum expansion (a=2A). Dust conservation gives
\[
\rho(\eta)=\rho_{\max}\left[\frac{2}{1-\cos\eta}\right]^3,\quad T(\eta)=-\rho(\eta)c^2.
\]
For any finite comoving cell the scale-factor prefactor in the four-volume cancels. Direct integration yields
\[
\int T a^3dt=-8\rho_{\max}c A^4\int_0^{2\pi}(1-\cos\eta)d\eta=-16\pi\rho_{\max}cA^4,
\]
\[
\int a^3dt=\frac{A^4}{c}\int_0^{2\pi}(1-\cos\eta)^4d\eta
=\frac{35\pi A^4}{4c},\quad \langle T\rangle=-\frac{64}{35}\rho_{\max}c^2.
\]
The exact moment is obtained by expanding the fourth power or symbolic integration. Near either singular endpoint, the weighted numerator integrand is proportional to (1-\cos\eta=O(\eta^2)); the denominator is (O(\eta^8)). Both full-history integrals converge despite divergent pointwise density. With the dust Friedmann normalization (\rho_{\max}=3c^2/(32\pi GA^2)), the O5 conditional value is
\[
\Lambda_{\rm O5}=\frac{\kappa}{4}\langle T\rangle=-\frac{12}{35A^2}<0.
\]
This is dimensionally m⁻² and negative. The cycloid's native GR dynamics has Λ=0; a nonzero inferred O5 value means this is an algebraic consistency control, not a cycloid solution to the closure model.

### Preserved failed quadrature attempt

The first numerical implementation wrote the weighted trace integrand with ((1-\cos\eta)^4) in its numerator and omitted the (A^3) factor from (a^3). It failed the 50-digit ratio assertion; the resulting numerical ratio was about −9.02897603760×10⁻⁹ Pa rather than −1.65101276116×10²² Pa for (A=2\times10^{10}\,\mathrm m). The algebraic route exposed both bookkeeping errors: ρ∝a⁻³ cancels (a^3), leaving only (dt/d\eta\propto(1-\cos\eta)), while (a^3) contributes (A^3). The corrected 50-digit quadrature passes below. No failed value is retained as a result.

## Reproduction

Run `.venv/bin/python experiments/R81/average_check.py`. It checks the analytic sinh primitive, exact cycloid moment, finite flat-history expression against 50-digit quadrature, cutoff/sign behavior, O5 sign, exact cycloid ratio, and a direct high-precision cycloid quadrature. Last successful output:

```text
PASS finite comoving dust+Lambda trace average and cutoffs
PASS closed cycloid exact full-history trace average
flat H0t0,I*H0,Tbar[Pa],Lambda_O5[m^-2] = 0.950985489951717382 0.267960757176551599 -8.57319530256e-10 -4.45087602552e-53
future H0*average ratio = -5.25871724656e-102  cutoff average ratio = 0.804937600942
cycloid rho_max[kg/m3],Tbar[Pa],Lambda_O5[m^-2] = 100460.906943 -1.65101276116e+22 -8.57142857143e-22
```

A previous execution failed at the cycloid quadrature assertion before correcting the density-volume cancellation and missing scale factor noted above. Current successful run: exit 0. Tolerance for the normalized cycloid comparison is (10^{-45}); flat quadrature uses (10^{-40}). No commits were made.
