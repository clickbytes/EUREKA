# R566 · An unknown regular mass can absorb the local slope and curvature

E-523 · [Question](PLAN.md) · [Run record](RUN-001.md) · [Checker](check.py) · [Output](results.txt) · [Review](review.md)

**A regular oscillator can exactly match the first two derivatives of any specified positive mixture in a sufficiently broad frequency interval at a late epoch.** Its constant clock zero then matches the level. This gives a cubic upper bound on the best one-field approximation over an entire nearby span. The construction uses the same fixed matter origin for all modes.

## BK1 · Scale the two derivatives to common units

Use [R562](../R562/NOTES.md) after the correction at EUREKA 6507683. Write $H=2/(3t)$ for proper $t>0$. Use regular positive square response, constant clock calibration, dimensionless y and

$$
y=b+\sum_i B_i f_{\omega_i}(t),\qquad f_\omega(t)=
(t_*/t)^2\frac{\sin^2(\omega t)}{2\omega^2},
\qquad B_i\ge0,\quad\sum_i B_i=N .
$$

All frequencies are in a known continuous interval $[\omega_-,\omega_+]$ with $\omega_->0$. The finite sum is arbitrary, $B_i$ and N have units of inverse time squared, and $f_\omega$ has units of time squared. The calibration includes the fixed sensitivity. No bound on a competitor's rest phase is fitted. The phase follows from its regular origin. The epoch $t_*$ is a physical proper time fixed in both records. For $s=\omega t_*$ define the dimensionless response vector

$$
v(\omega)=
\begin{pmatrix}2\omega_- f_\omega'\\ f_\omega''+(4/t_*)f_\omega'\end{pmatrix}_{t=t_*}
=\begin{pmatrix}
(\omega_-/\omega)(\sin2s-2\sin^2 s/s)\\
\cos 2s-\sin^2 s/s^2
\end{pmatrix}.
$$

The second component uses $4/t_*=6H_*$ and cancels the leading envelope derivative exactly. The linear transformation of the two measured derivatives is invertible. No division by a reading, field value or derivative occurs.

## BK2 · Cover the directions in one complete turn

Suppose $s_-=\omega_-t_*\ge3000$ and $(\omega_+-\omega_-)t_*\ge2\pi$. Let $n=\lceil s_-/\pi\rceil$. Throughout $s\in[n\pi,(n+1)\pi]$ the band contains every proposed frequency. The unit vector $e(s)=(\sin 2s,\cos 2s)$ makes one full turn. The first coordinate of v loses a factor $s_-/s$. The loss never exceeds $2\pi/s_-$. Hence

$$\|v-e\|_2\le\gamma=\frac{2\pi+2}{s_-}+\frac1{s_-^2}<\frac1{300}.$$

At both endpoints v equals $(0,1)$ exactly. In between, $e\cdot v>0$. The angle correction from e to v therefore takes a continuous value in $(-\pi/2,\pi/2)$ and is zero at both endpoints. Adding that correction to the unwrapped argument of e gives a continuous argument of v with the same full turn. Every direction occurs by the intermediate value theorem. The proof does not require the direction to be monotone.

On the entire allowed band the vector $(s_-\sin(2s)/s,\cos(2s))$ has norm at most one. Thus $\|v\|_2\le 1+2/s_-+1/s_-^2$ globally, and $\|v\|_2\ge1-\gamma$ on the selected turn. The norm bounds apply through phase nodes. The first component of v vanishes at those nodes while the second equals one.

## BK3 · Fit through order two

Let $U=\sum B_i v(\omega_i)$. For U zero choose the zero field and a matching clock constant. Otherwise select a frequency on the turn at which $v/\|v\|=U/\|U\|$, then set $B_*=\|U\|/\|v\|$. It is positive and satisfies

$$ B_*\le N\frac{1+2/s_-+1/s_-^2}{1-\gamma}<1.004N.$$

If N vanishes, the zero competitor fits exactly. For nonzero U, choose $b_*=y(t_*)-B_* f_{\omega_*}(t_*)$ to obtain a regular record $b_*+B_* f_{\omega_*}$ matching value, first derivative and second derivative. The free-strength condition grants this competitor even if its gain is a little above N. A strict budget $B_*\le N$ may require an extra obstruction test. One can safely start from a true record using at most $1/1.004$ of a hard cap if both hypotheses share that cap.

As a check, hold a competing frequency fixed at a node $\omega_* t_*=n\pi$. Its slope is zero at that reference epoch for every strength. A generating frequency at $(n+1/2)\pi$ has a strictly negative regular slope due to dilution. The derivative matching can fail with such a frequency prior. A known zero likewise supplies an extra value equation omitted in this amplitude problem.

## BK4 · Remainder for arbitrary local windows

Take $0<L<t_*$, $t_-=t_*-L$ and restrict all observations to the closed interval $[t_-,t_*+L]$. Differentiation gives

$$
f_\omega'''=(t_*/t)^2\left[-2\omega\sin(2\omega t)
-6\cos(2\omega t)/t+9\sin(2\omega t)/(\omega t^2)
-12\sin^2(\omega t)/(\omega^2 t^3)\right].
$$

Its absolute value has units of inverse time. The residual after matching the first two derivatives and the value has both positive and negative contributions, with total absolute normalized weight at most $N+B_*\le2.004N$. Taylor's theorem at the common epoch thus bounds its maximum absolute deviation on all of the interval by

$$\boxed{\mathcal E_3=\frac{2.004\,N L^3}6\left(\frac{t_*}{t_-}\right)^2
 \left[2\omega_++6/t_-+9/(\omega_- t_-^2)+12/(\omega_-^2 t_-^3)\right].}$$

This uniform sup error also bounds every normalized nonnegative arithmetic exposure on the interval with the same kernel for the two records. When both closed reading budgets are at least $\mathcal E_3/2$, the componentwise midpoint vector can be reported by both explanations. This is a worst-case overlap result. A separated record at a much smaller budget is consistent with the construction.

### Conditional illustrative comparison

Use [the R562 premises](../R562/NOTES.md), $t_*=2/(3H_*)$ in a prescribed pure matter history and $\omega_\pm$ from [R513](../R513/check.py) via $m/\hbar$ at its two illustrative endpoints. With $H_*=67.4/(977.8\times10^9)$ per year the lower endpoint phase exceeds 3000 and the band admits the full turn. Let $N=6H_*^2(0.315)(0.0085)$, an illustrative total signal strength separate from the fitted clock offset. Rational conversions enclose the following values.

| Full proper-time span | Conservative upper bound on distance | Rounded sufficient budget per side for guaranteed overlap |
|---|---:|---:|
| 10 Julian years | $1.56\times10^{-26}$ | $7.8\times10^{-27}$ |
| 40 Julian years | $1.00\times10^{-24}$ | $5.0\times10^{-25}$ |

No observational precision was used. The lower bound on $s_-$ is sufficient, conditional and conservative. The gain budget can explicitly admit up to 1.004 times the specified strength under both hypotheses, or the true normalization can be reduced as above. Strengths in a particular particle model could couple to the chosen frequency through additional equations.

## BK5 · How to read the exponent

The construction in [R562](../R562/NOTES.md) used either generating mass and the corrected $2N$ triangle inequality. Here permission to vary mass over the whole stated interval buys another power of duration by matching the curvature. For a fixed-power comparison with $\omega_-$ tending to zero, the broad-band argument loses its lower norm. With unknown proper-time origin the rival may choose the true origin if that value belongs to the allowed nuisance set. If either the oscillator is supplied with an external phase at a late epoch, the readout includes other time drivers or the transfer of a square is uncalibrated, the jet calculation changes.

The example of [R565](../R565/NOTES.md) belongs to this family of bounded histories when its coefficient and masses fit the hypotheses. Its strictly alternating pattern at a small enough error budget is compatible with a cubic upper approximation. The four levels can separate only at a correspondingly fine scale. This is a deterministic trade-off. The evidence covers conditional scalar equations, specific response maps and prescribed proper time. It leaves the particle law, the actual expansion and the observational response to be established independently.
