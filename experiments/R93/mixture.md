# R93/T04 · A convex mixture of conditional rate laws

## Rate mixture and exact dual

For \(-1<\beta<1\), let
\[
g_r(\beta)=\sqrt{1-\beta^2},\qquad
g_l(\beta)=1-\tfrac12\ln(1-\beta^2)-\beta\operatorname{atanh}\beta,
\]
and declare the candidate family
\[
g_\lambda(\beta)=(1-\lambda)g_r(\beta)+\lambda g_l(\beta),
\qquad 0\le\lambda\le1.
\]
This is a mixture in rate space. It is not a linear mixture of the dual
energy functions. Differentiation gives
\[
g_\lambda''(\beta)=-\frac{1-\lambda}{(1-\beta^2)^{3/2}}
                      -\frac{\lambda}{1-\beta^2}<0.
\]
Thus (g_\lambda) is strictly concave throughout the open speed interval.
It is even, \(g_\lambda(0)=1\), \(g_\lambda'(0)=0\), and
\(g_\lambda''(0)=-1\). Its derivative diverges with opposite signs at
\(\beta\to\pm1\), so the inverse momentum map covers all real (z).

The inverse Legendre relations are
\[
z=-g_\lambda'(\beta)=
 (1-\lambda)\frac{\beta}{\sqrt{1-\beta^2}}
 +\lambda\operatorname{atanh}\beta,
\qquad
f_\lambda(z)=g_\lambda(\beta)+\beta z.
\]
Because \(-g_\lambda'\) is strictly increasing from \(-\infty\) to
\(+\infty\), each real (z) has one \(\beta\) and the recovered
\(f_\lambda\) is even and strictly convex. The energy slope is
\(f_\lambda'(z)=\beta\), hence the speed cap \(|f_\lambda'|<1\) holds.
This construction has the normalized rest expansion
\[
g_\lambda(\beta)=1-\frac{\beta^2}{2}
 -\frac{3-\lambda}{24}\beta^4
 -\frac{15-7\lambda}{240}\beta^6+O(\beta^8),
\]
and its dual energy has
\[
f_\lambda(z)=1+\frac{z^2}{2}
 -\frac{3-\lambda}{24}z^4
 +\frac{45-39\lambda+10\lambda^2}{720}z^6+O(z^8).
\]
In particular (f''_\lambda(0)=1) for the entire family, so Newton
calibration alone does not choose \(\lambda\).

The endpoint rate is
\[
\lim_{\beta\to\pm1}g_\lambda(\beta)=\lambda(1-\ln2).
\]
For \(\lambda<1\), the inverse (z(\beta)\) diverges with leading root
scale \((1-\lambda)/\sqrt{1-\beta^2}\); at \(\lambda=1\) it diverges
logarithmically as \(\operatorname{atanh}\beta\). The dual remains defined
for all finite real (z), with speed approaching the endpoint only as
\(|z|\to\infty\).

## SEED norm control

The stipulated SEED norm for a homogeneous energy law is
\[
N(z)=f'(z)^2+[f(z)-zf'(z)]^2
     =\beta^2+g_\lambda(\beta)^2.
\]
The root endpoint \(\lambda=0\) satisfies (N\equiv1). For any
\(\beta\ne0\), write \(|\beta|=\tanh x\), (x>0). Then
\[
g_l-g_r=1+\ln\cosh x-x\tanh x-\operatorname{sech}x,
\]
whose derivative is \((\sinh x-x)/\cosh^2x>0\), and whose value at
zero is zero. Therefore (g_l>g_r>0), so every \(\lambda>0\) has
\(N>1\) for (0<|\beta|<1\). No positive mixture weight satisfies the
exact SEED norm identity at all speeds. At the high-speed endpoint the
norm residual tends to \(\lambda^2(1-\ln2)^2\); it remains zero for the
root model and is positive for every \(\lambda>0\). This rejects the
positive mixtures only under the exact SEED norm premise. It is not
empirical evidence for a clock law.

## Numerical checks

Exact symbolic checks establish strict concavity, Legendre inversion,
series coefficients, the strict norm inequality, and both endpoint maps.
At \(\beta=0.1,0.6,0.95\), the check computes (z), the dual energy
\(f=\beta z+g\), and the SEED norm residual at \(\lambda=0,0.25,0.5,1\)
using 60-digit arithmetic. The root residual is zero to working precision;
every positive \(\lambda\) has a positive residual. At \(\beta\to1\),
the computed (g) and residual limits agree with the exact formula.

Command: `.venv/bin/python experiments/R93/mixture_check.py`.
Successful output:

```text
beta lambda z(beta) f(z) SEED_norm_residual
.1 0 0.10050378152592 1.0050378152592 1.5557538194653e-61
.1 .25 0.10046167307721 1.0050346534261 2.0875081372259e-6
.1 .5 0.1004195646285 1.005031491593 4.175018475303e-6
.1 1 0.10033534773108 1.0050251679268 8.3500457540114e-6
.6 0 0.75 1.25 -7.7787690973264e-62
.6 .25 0.73578679513999 1.2432858878286 0.0029053871007141
.6 .5 0.72157359027997 1.2365717756571 0.0058173540202624
.6 1 0.69314718055995 1.2231435513142 0.011661027315861
.95 0 3.0424349222967 3.2025630761017 0.0
.95 .25 2.7397713974887 2.9429101696986 0.018186608833355
.95 .5 2.4371078726807 2.6832572632955 0.037927521229971
.95 1 1.8317808230648 2.1639514504892 0.082072256712985
beta->1 lambda= 0 g_limit= 0.0 norm_residual_limit= 0.0
beta->1 lambda= .25 g_limit= 0.07671320486001367 norm_residual_limit= 0.005884915799894425
beta->1 lambda= .5 g_limit= 0.1534264097200273 norm_residual_limit= 0.0235396631995777
beta->1 lambda= 1 g_limit= 0.3068528194400547 norm_residual_limit= 0.09415865279831081
PASS strict concavity, Legendre inverse expansions, SEED norm control and endpoint limits
```
