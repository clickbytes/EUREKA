# R91/T03 · Gaussian momentum coherence and controlled linearization

## Coherent packet model

Use the plan's one-dimensional Gaussian momentum probability density
\[
\rho(p)=\frac1{\sqrt{2\pi}\sigma_p}
  \exp[-(p-p_0)^2/(2\sigma_p^2)],\qquad
\int_{-\infty}^{\infty}\rho(p)dp=1.
\]
For two internal states sharing this momentum distribution, take the
conditional diagonal energies from the carrier model with (b=0), (c=1),
and endpoint mass parameters 3 and 4:
\[
H_3(p)=\sqrt{p^2+9},\quad H_4(p)=\sqrt{p^2+16},\quad
\Phi(p)=H_4(p)-H_3(p).
\]
After the momentum degree of freedom is traced out, the internal
off-diagonal element is multiplied by
\[
C(t)=\int\rho(p)e^{-i\Phi(p)t}dp.
\]
This is the coherence factor of the stipulated ideal state; its modulus is
the retained visibility. It does not describe a source-position readout,
emission process, or an empirical clock.

Linearizing at (p_0), with
\[
\Delta v=\Phi'(p_0)=\frac{p_0}{\sqrt{p_0^2+16}}-
                       \frac{p_0}{\sqrt{p_0^2+9}},
\]
gives the Gaussian approximation
\[
C_{lin}(t)=e^{-i\Phi(p_0)t}
  \exp[-(\sigma_p\Delta v t)^2/2],\quad
|C_{lin}|=e^{-(\sigma_p\Delta v t)^2/2}.
\]
The exponential visibility is a linearized result, not an exact identity
for a nonlinear dispersion.

## Truncated-domain remainder bound

Let (q=p-p_0) and retain the core \(|q|\le6\sigma_p\). Taylor's theorem
gives
\[
|\Phi(p_0+q)-\Phi(p_0)-\Phi'(p_0)q|
 \le \tfrac12Bq^2,
\quad
B=\sup_{|q|\le6\sigma_p}|\Phi''(p_0+q)|.
\]
Since
\[
\Phi''(p)=\frac{16}{(p^2+16)^{3/2}}
            -\frac9{(p^2+9)^{3/2}},
\]
a simple conservative bound is
\[
B\le \frac{16}{(p_{min}^2+16)^{3/2}}+
      \frac9{(p_{min}^2+9)^{3/2}},\quad
p_{min}=\max(0,|p_0|-6\sigma_p).
\]
Use \(|e^{-ix}-e^{-iy}|\le|x-y|\) on the core and the trivial bound 2
outside. The two-sided Gaussian tail is
\(\Pr(|q|>6\sigma_p)=\operatorname{erfc}(6/\sqrt2)\). Therefore the full
complex coherence error obeys
\[
|C-C_{lin}|\le \frac{tB\sigma_p^2}{2}
                   +2\operatorname{erfc}(6/\sqrt2).
\]
This bound is conservative and remains valid even when (p_0=0) and the
linear slope vanishes. At that symmetric point the quadratic phase can
still reduce visibility.

## Exact and numerical controls

The check uses (p_0=2), \(\sigma_p=0.01,0.1\), and (t=1,10\), all in
the declared natural units. It evaluates (C) by 60-digit and 75-digit
mpmath quadrature over the full real Gaussian, split at standardized
coordinates (-10,-6,0,6,10). The largest change between precision runs
is (7.84\times10^{-62}). The largest actual linearization error is
\(6.49\times10^{-4}\), below its corresponding conservative bound
\(2.30\times10^{-2}). The largest bound among the four listed settings
is (2.29\times10^{-2}).

At (p_0=0,\sigma_p=0.1,t=10), the slope-based approximation has unit
visibility, while direct quadrature gives visibility approximately
0.9999827724. The complex coherence differs from the linear prediction by
0.00415857; the Taylor/tail bound is 0.0291667. This confirms that zero
linear slope does not preclude quadratic dephasing.

For the carrier control (b=1), (H_4-H_3=1) is momentum independent;
the exact coherence is (e^{-it}) and visibility remains one for every
packet width. The outputs preserve this limiting control. All results are
conditional on shared Gaussian momentum statistics and unitary evolution;
they do not identify a production mechanism or physical clock.

Command: `.venv/bin/python experiments/R91/packet_check.py`.
Successful output:

```text
sigma= 0.01 t= 1 C= (0.6474333358862785325566 - 0.7621213291094855294047j) visibility= 0.999999422350054917 linear= 0.999999422331700077 remainder_abs= 6.563371e-7 certified_bound= 1.8977712e-5 50/75d_convergence= 7.5478886e-62 B= 0.37947532 tail= 1.9731753e-9
sigma= 0.01 t= 10 C= (-0.7255255123785706755733 - 0.6881113336798344364501j) visibility= 0.99994223665711209 linear= 0.999942234821794791 remainder_abs= 6.5622452e-6 certified_bound= 0.0001897416 50/75d_convergence= 4.2210132e-62 B= 0.37947532 tail= 1.9731753e-9
sigma= 0.1 t= 1 C= (0.647446164280389097288 - 0.7620356314005916510724j) visibility= 0.999942417924895799 linear= 0.999942234821794791 remainder_abs= 6.5916932e-5 certified_bound= 0.0022912853 50/75d_convergence= 6.2411503e-62 B= 0.45825627 tail= 1.9731753e-9
sigma= 0.1 t= 10 C= (-0.7209597595376822541526 - 0.6846650437448573941327j) visibility= 0.994258113871232185 linear= 0.994239968293406069 remainder_abs= 0.00064818516 certified_bound= 0.022912818 50/75d_convergence= 7.8349565e-62 B= 0.45825627 tail= 1.9731753e-9
p0=0 quadratic control: visibility= 0.999982772377672941 linear visibility= 1.0 difference= 0.0041585685 bound= 0.029166671 B= 0.58333333
PASS b=1 constant-gap coherence has unit visibility
PASS Gaussian coherence quadrature, linear visibility, curvature/tail bounds, and p0=0 control
```
