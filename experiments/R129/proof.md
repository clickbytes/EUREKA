# R129 · Stable affine instruments and the root scale

## Model and scope

For one lab, let $z=pc/U\ge0$ be a calibrated dimensionless momentum coordinate. The candidate factor is

$$
D_k(z)=\frac1{\sqrt{1+k^2z^2}},\qquad k>0.
$$

Instrument $i$ has a stable but unknown offset and positive gain during one sequence:

$$
Y_{ij}=A_i+S_iD_k(z_j),\qquad S_i>0.
$$

The statements concern this stipulated response family. They do not identify $D_k$ with an operational clock rate. P022/F03 reaches this form only after its additional observed-rate norm and the conditional parameter choice $k=1-b$; that is separate from the B05 affine root $b+(1-b)D_1(z)$.

## Three calibrated momentum settings identify $k$

Choose $0=z_0<z_1<z_2$. The rest reading cancels each instrument's offset, and a ratio cancels its gain:

$$
Q_i=\frac{Y_{i0}-Y_{i1}}{Y_{i0}-Y_{i2}}
=\frac{1-D_k(z_1)}{1-D_k(z_2)}.
$$

Set $x=k^2$, $u_j=z_j^2$. Since

$$
1-(1+xu)^{-1/2}=\frac{x}{2}\int_0^u(1+xt)^{-3/2}\,dt,
$$

the invariant is the share of the positive kernel $w_x(t)=(1+xt)^{-3/2}$ in $[0,u_1]$ relative to $[0,u_2]$. Write $A(x)=\int_0^{u_1}w_x(t)\,dt$, $B(x)=\int_{u_1}^{u_2}w_x(t)\,dt$. Then

$$
Q'=\frac{A'B-AB'}{(A+B)^2}
=\frac{1}{(A+B)^2}\int_0^{u_1}\!\int_{u_1}^{u_2}
w_x(u)w_x(v)\left[\partial_x\ln w_x(u)-\partial_x\ln w_x(v)\right]dv\,du.
$$

Here $\partial_x\ln w_x(t)=-3t/[2(1+xt)]$, and its derivative with respect to $t$ is $-3/[2(1+xt)^2]<0$. Thus the bracket is positive for $u<v$, so $Q'(x)>0$ when the three settings are distinct. The exact endpoint limits are

$$
\lim_{k\to0^+}Q=(z_1/z_2)^2,\qquad
\lim_{k\to\infty}Q=1.
$$

Therefore every exact $Q\in\big((z_1/z_2)^2,1\big)$ identifies one and only one $k>0$. For strictly decreasing readings this yields $S_i=(Y_{i0}-Y_{i2})/(1-D_k(z_2))>0$ and $A_i=Y_{i0}-S_i$. Each stable instrument yields the same invariant under a common $k$; unequal invariants reject the common-family model under the stated stable-offset/gain premise.

Exact identifiability does not imply good conditioning at the endpoints. Expansions give

$$
Q=\frac{z_1^2}{z_2^2}\left[1+\frac34(z_2^2-z_1^2)k^2+O(k^4)\right]\quad(k\to0^+),
$$

$$
Q=1-\frac{1/z_1-1/z_2}{k}+O(k^{-2})\quad(k\to\infty).
$$

The slope $dQ/dk$ tends to zero at both extremes, so small response errors can cause large scale errors there.

## Calibration aliases and velocity control

If the nominal coordinate has an unknown common scale $z_j=\lambda\widehat z_j$, then

$$
D_k(\lambda\widehat z_j)=D_{k\lambda}(\widehat z_j).
$$

Only $k\lambda$ is identifiable. Rest remains at zero and cannot break this product alias. An independent momentum-scale calibration is required to separate $k$ and $\lambda$.

For the scaled-root kinematics $\beta=kz/\sqrt{1+k^2z^2}$, one instead has $D_k=\sqrt{1-\beta^2}$. At a controlled $\beta$, the response contains no $k$; this checks the speed relation but does not estimate the momentum scale unless $z$ is also calibrated.

## Missing rest, zero gain, repeats and drift

Rest is convenient but is not mathematically necessary if three distinct nonzero calibrated settings $0<z_1<z_2<z_3$ are available. The ratio

$$
\frac{Y_1-Y_2}{Y_1-Y_3}
=\frac{D_k(z_1)-D_k(z_2)}{D_k(z_1)-D_k(z_3)}
$$

uses the same positive-kernel argument on $[z_1^2,z_2^2]$ and $[z_1^2,z_3^2]$, and is strictly increasing in $k^2$. With only two nonrest readings, every candidate $k>0$ fits by choosing $S_k=(Y_1-Y_2)/(D_k(z_1)-D_k(z_2))>0$ when $z_1<z_2$ and $Y_1>Y_2$, then $A_k=Y_1-S_kD_k(z_1)$. A missing rest reading is harmless with three distinct known settings, but not with only two.

A zero gain collapses every reading to $A_i$, eliminating all shape information. Under stable gain and offset, a repeated setting gives the same reading and reversing a sequence preserves its setting-to-reading map; these are drift checks rather than new independent scale information. For additive linear drift $\rho t$, the palindromic sequence $0,z_1,z_2,z_2,z_1,0$ at times $0,\Delta t,\ldots,5\Delta t$ has symmetric pair means $A+5\rho\Delta t/2+S D_k(z_j)$, cancelling the drift into a common intercept. Arbitrary per-reading drift is unrestricted and can absorb any candidate $k$; no finite reversal pattern eliminates that adversarial case without a drift model.

## Difference from the B05 affine root

B05's standard root plus affine share is

$$
R_b(z)=b+(1-b)D_1(z).
$$

With an uncalibrated affine instrument,

$$
Y=A+S R_b(z)=(A+Sb)+S(1-b)D_1(z).
$$

For $0\le b<1$, this is exactly an offset and positive gain applied to the fixed $D_1$ curve. Unknown instrument offset and gain absorb $b$, so no number of settings can identify $b$ from this one instrument without an independent calibration or bridge. At $b=1$ the response is constant. By contrast, P022/F03 places a different norm on the observed rate and obtains the shape family $D_k$; its conditional $k=1-b$ can be identified by three calibrated momentum settings in the stated observation model. Neither construction by itself establishes a universal material-clock law.

## Reproduction and limits

Run `.venv/bin/python experiments/R129/check.py`. The check uses exact SymPy identities, limits and series only. It does not simulate data, fit parameters or establish a clock-to-material coupling. The analytic monotonicity proof supplies the sign argument not inferred from symbolic simplification alone.

[R202/F05 review](../R202/F05.md) restores broken equation delimiters, checks the positive-gain sign and gives both endpoint limits for triples without rest.
