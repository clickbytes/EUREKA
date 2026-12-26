# R570 · Five whole windows with alternating heights despite affine drift

E-527 · [Plan](PLAN.md) · [Run record](RUN-001.md) · [Exact controls](check.py) · [Output](results.txt) · [Independent challenge](review.md)

**Five normalized exposures can conditionally separate a pair of finite regular modes from every one-field rival in a specified continuous band, even if the two explanations can choose their own arbitrary linear clock drifts.** The witness requires a designed phase and strength ratio. Under the conditional decade scales used below it needs dimensionless per-hypothesis uncertainties around $10^{-35}$. This is an analytical existence example.

## BO1 · Put one mode at a node and its partner at a turn of the sine factor

Use the proper-time [regular matter background](../R554/NOTES.md) and the phase and amplitude conventions of [R565](../R565/NOTES.md). Take a positive integer n, a common $t_c>0$ with $\omega t_c=n\pi$ and a second frequency $\lambda\omega$ where $\lambda=2+1/(2n)$. Its **sine factor** is at an antinode. The full regular field can still have a dilution slope. Use a response

$$
S(t)=A(t_c/t)^2\,[\sin^2(\omega t)+b\sin^2(\lambda\omega t)],\qquad A>0,\quad b>0.
$$

Both fields admit a finite origin. The two positive responses add without a cross term. In common proper units set $x=2\omega(t-t_c)$, $\beta=1/(2\omega t_c)$, $d=\omega L$ with central span $2L>0$. Then

$$\frac{2S}{A}=\frac{N(x)}{(1+\beta x)^2},\qquad N(x)=1-\cos x+b(1+\cos\lambda x).$$

Here N denotes a dimensionless trigonometric numerator. The energy-response budget in BO5 is denoted by $\mathcal N$ and has distinct units. Impose $2\le\lambda\le2.01$, $0<\beta\le10^{-3}$, $512\beta^3\le d\le1/100$. They are compatible at n = 1200. The matter-era law, known expansion and priors are extra hypotheses at EUREKA c6f0d9b. STO [N12](../R546/NOTES.md) at 27f8d868ed16cc121bd908dd641cb5859611d6a4 motivates a regular response. The plane of two free regular frequencies is an added comparison model.

## BO2 · Match a nearly flat quartic after removing a line

Let

$$b=\frac{1/2-d^2/6}{\lambda^2/2-6\beta^2-\lambda^4 d^2/6},\qquad C=\frac{b\lambda^4-1}{24}.$$

On the stated box the denominator is positive, $6/25<b<13/50$ and $11/100<C<7/50$. These conservative bounds follow by replacing the positive and negative terms separately at their endpoints. Define an affine level in x and hence in t,

$$\ell_S(x)=\frac A2(2b-4b\beta x-2Cd^4).$$

Subtract this reference **after multiplying it by the same denominator**. The square residual is

$$
\frac{2(S-\ell_S)}A=
\frac{C(x^4-4d^2x^2+2d^4)+4b\beta^3x^3
+2Cd^4(2\beta x+\beta^2x^2)+R_6(x)}
{(1+\beta x)^2}.
$$

The fourth coefficient follows from expanding cosines and the second from $1/2-b\lambda^2/2+6b\beta^2=-4Cd^2$. The full remainder obeys $|R_6|\le(1+b\lambda^6)|x|^6/720$ by Taylor through degree five. There is no division by a clock contrast. The role of the unknown line is to allow a rival arbitrary proper-time drift; the line used here is an algebraic witness.

## BO3 · Uniform margins over positive-duration gates

Set $v=x/d$, and use $v_i=-2,-\sqrt2,0,\sqrt2,2$ with radii $1/20$. Time centers are $t_c+L v_i/2$, radii $L/40$ and $\max |v|=U=41/20$. On the whole of the five windows $v^4-4v^2+2=(v^2-2)^2-2$ has signs $(+,-,+,-,+)$ and magnitude at least $6/5$. At the central edges $2-4/400>6/5$. At the inner windows use $|v^2-2|\le3/20+1/400$. The outer minimum is at 1.95 and its reflection.

Dividing errors by $d^4$ the three adverse costs in the numerator have upper bounds

$$\frac{4(13/50)U^3}{512},\qquad
\frac{14}{50}\left(\frac{2U}{10^5}+\frac{U^2}{10^{10}}\right),\qquad
\frac{[1+(13/50)(201/100)^6]U^6}{720\cdot10^4}.$$

Subtract these from $(11/100)(6/5)$ and divide by $2(1+U/10^5)^2$. The rational result exceeds $1/20$. In particular the entire point record is alternately above and below $\ell_S$ by more than $A d^4/20$. This uses the real proper-time width, including an independently located positive weight anywhere inside each support.

## BO4 · A log instrument with an affine nuisance

A positive-square reader $Y=b_0+c_0t+k S$ can use the line $b_0+c_0t+k\ell_S(x)$. The gain k is a nonzero constant and either sign is allowed. At a positive fractional-square response $Y=b_0+c_0t+k\ln(1+S)$ impose in addition

$$0<A\le1/1000,\qquad A\beta^2\le d^2/500.$$

The square on the full support is below $2A$, since $N(x)\le 2(1+b)$ and $1+\beta x\ge1-U/10^5$. Also $0<\ell_S<A$. Choose the affine reference inside the log transfer to be the **tangent to** $\ln(1+\ell_S(x))$ at $x=0$. Since $\ell_S$ is affine its second-derivative correction in log is bounded by

$$\tfrac12(2Ab\beta U d)^2\le \frac{(2(13/50)U)^2}{1000} A d^4.$$

The mean-value theorem bounds the signed distance between $\ln(1+S)$ and $\ln(1+\ell_S)$ from below in magnitude by $A d^4/[20(1+2A)]$. After subtraction of the preceding quadratic distortion the absolute margin still exceeds $A d^4/25$. Multiplying the tangent by k and adding the actual baseline and trend supplies the proper clock line.

Apply the same output law to the chosen reference as to the hypotheses in each row. The [R573](../R573/NOTES.md) order rule covers arithmetic log levels and positive ratios averaged before a log if the same signed transfer applies to the line. A candidate may have any algebraic sign of its own fixed log sensitivity provided it is constant and positive inside the log. Assume its actual gate and readout permit the same reference image up to the stated budget. With closed errors $|k|A d^4/100$ under each explanation, every compatible competitor would be forced to alternate about that same line, since $2/100<1/25$. The resulting four interior roots are forbidden by [R569](../R569/NOTES.md). At $0<\omega' \le3\omega$, $\omega't\ge4$ over these exposures, the relevant angular cost is bounded above by

$$3Ud+2U\beta d/(1-U\beta d)<1<\pi/2.$$

The one-field test does not need to know either fitted slope. The **centroid of t** alone fixes the image for arithmetic log gating. An averaged positive ratio generally requires the whole profile or its controlled moment-generating factor. An offset free to change independently in each row destroys the comparison.

## BO5 · A perturbation and a duration price

A shift $\Delta b$ in the second weight changes S, after removing its own value and slope at the common origin of x, by

$$
\frac{A\Delta b}{2}\frac{\cos(\lambda x)-1+6\beta^2 x^2+4\beta^3 x^3}{(1+\beta x)^2}.
$$

For $|x|\le Ud$, this is at most $5A|\Delta b|d^2$. Thus $|\Delta b|\le d^2/1000$ moves the square by at most $A d^4/200$ after a new line. With this adjustment the fractional clock uses the revised tangent. Replacing b by $b+\Delta b$ in its slope estimate changes the bound by at most the factor $(1+|\Delta b|/b)^2<1.001$, and $\ell_S$ remains between zero and A after addition of the weight shift and its slope. The remaining transferred margin still exceeds $A d^4/25$ because $(1/20-1/200)/1.002-1.001(2(13/50)U)^2/1000>1/25$. All firing phases are on a true common epoch. A phase shift that moves the actual profiles outside the stipulated supports requires another test. A known zero, unknown affine detuning and an absolute energy budget are different constraints.

Use the illustrative [R567](../R567/NOTES.md) clock $t_c=2/(3H_*)$ with $n=1200$ and choose $\mathcal N=6H_*^2(0.315)(0.0085)=2A\omega^2(1+\lambda^2 b)$. This shares one prescribed envelope normalization. The positive pair and an allowed one-field comparison band may need different gain allocations as in [R571](../R571/NOTES.md). Individual frequencies lie inside the conditional [R513 labels](../R513/check.py). Unit sensitivity and decimal rounding give

| Span between outer centers | A at nominal ratio | Sufficient absolute per-side budget | Permitted $|\Delta b|$ in this construction |
|---|---:|---:|---:|
| 10 yr | $1.2560\times10^{-10}$ | $1.8121\times10^{-35}$ | $3.7984\times10^{-15}$ |
| 40 yr | $1.2560\times10^{-10}$ | $4.6390\times10^{-33}$ | $6.0775\times10^{-14}$ |

Use downward rounding if certifying a closed budget. The weight b depends on d. Each row of the duration table has its own designed pair. Fixed small A and a normalized signal within a common transfer are part of the proof. At zero A both levels and slopes can be affine, and the margin vanishes. The guaranteed tolerance is deliberately conservative. These spans and masses are conditional calculations with an extrapolated origin. They supply no evidence of achieved accuracy, amplitude tuning or signal detection.

The comparison requires one common proper-time origin and a fixed known nonzero signed calibration across the rows. Independent epoch offsets can remove the obstruction. Subtracting a transferred line leaves a slope-dependent tilt for nonlinear exposure.
