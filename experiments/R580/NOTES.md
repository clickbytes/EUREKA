# R580 · The order of averaging and the sign of a calibrated clock

E-537 · [Protocol](PLAN.md) · [Controls](check.py) · [Results](results.txt) · [Run record](RUN-001.md) · [Independent review](review.md)

**For both finite N12 conventions a small calibrated response can still be fitted exactly on any four of the specified translated exposures when the instrument averages a powered positive clock ratio.** A negative sensitivity changes the nonlinear bias. It preserves the fit under the bounds below. This includes the log-shift convention acquired after positive averaging, left open in [R574](../R574/NOTES.md). The constant in the sufficient condition is conservative.

## BY1 · Specify what is inside the mean

Use [R546](../R546/NOTES.md) with the pinned STO source in [the protocol](PLAN.md), and EUREKA [P188](../../papers/P188/paper.pdf) at its first working revision. The calibrated log level is $p+F(S)$ with $p=b+cv$ and either $F(S)=S$ or $F(S)=\ln(1+S)$. The reported level is

$$T_\gamma[Y]=\gamma^{-1}\ln G[\exp(\gamma Y)],\quad 0<|\gamma|<\infty.$$

Here $\gamma$ is the known exponent sensitivity of the raw positive scale to one calibrated log unit. The calibration outside the log divides by that **same** signed sensitivity. A separately imposed raw drift can be absorbed into p at this fixed gamma. Use one gamma, one response and one proper-time origin for both rivals. The measured scale must be positive. Dimensionless $v=W(t-t_c)$, $W=w_+$, $m=w/W$ and $g_w=(t_c/t)^2\sin^2(wt)/(2m^2)$ are those of [R576](../R576/NOTES.md) with a regular matter origin and additive positive square driver $S=a g$. For a mixture g is the normalized positive average of carriers weighted by strength and $a=n$ is their total. No temporal density is inferred from response alone.

Assume $w_-t_c\ge3000$, $(W-w_-)t_c\ge2\pi$, $|v|\le1/200$ on the hull. Every gate is a translated copy of one normalized nonnegative compact measure on relative proper displacement h expressed in v units. Use four strictly disjoint ordered support intervals. Free intercept and rate are fitted separately. Write $m_0=w_-/W$, $a_0=9n/8$, and assume

$$0<n/m_0^2\le10^{-3},\qquad a_0\le10^{-3},\qquad |\gamma|a_0/m_0^2\le10^{-4}.$$

At zero n the line fits directly. These sufficient inequalities include signed gains for which the direct log shift and the fractional shift are both allowed under the specified acquisition.

## BY2 · Tilt the whole trial and hold its drift fixed

At one fixed c the common weight is proportional to $\exp(\gamma c h)$. Denote this normalized measure by P and put $r=\gamma a$, $f=F(a g)/a$ with $f=g$ at zero. Up to the transferred affine line the response divided by a equals

$$H(v)=\frac{\ln\int e^{r f(v+h)}dP(h)}{r},\qquad H_{r=0}=\int f(v+h)dP(h).$$

Use expectations E with the additional normalized factor $\exp(r f)$. Compactness at a fixed finite slope permits differentiation under the integral. The rule $(E Z)'=E Z'+r\operatorname{Cov}(Z,f')$ gives

$$
 H'=E f',\quad H''=E f''+r\operatorname{Var}(f'),\quad
 H'''=E f'''+3r\operatorname{Cov}(f',f'')+r^2E[(f'-E f')^3].
$$

Derivatives use dimensionless v at fixed strength, frequency and slope. This operation shifts the entire fixed local gate. The acquisition line offset is $\gamma^{-1}\ln\int e^{\gamma ch}dw(h)$ for the original relative measure w. Its dependence on slope is retained. The transfer is order preserving even at negative gamma, since the inner and outer orders reverse together.

## BY3 · Control the trial turn

Let $l=m_0$ for the generating mixture and use $l=1$ for any rival with $w\in[W-2\pi/t_c,W]$. In this latter case the R574 high-edge estimates justify setting the envelope parameter l to one even though the trial frequency ratio m is slightly smaller. On either domain R574 and R576 give

$$0\le g\le l^{-2},\quad |g'|\le l^{-1},\quad |g''|\le2,\quad |g'''|\le3.$$

For the fractional law this gives $|f'|\le1/l$, $|f''|\le2+a/l^2$. The loss in the pair $(f'',f'''/2)$ from the point carrier, measured in sum of absolute coordinates, is bounded by $7.5a/l^2+a^2/l^3$. For the direct law that loss is zero. For both, the additional tilted correction is bounded by

$$
 |r|/l^2+\tfrac32 |r|(2+a/l^2)/l +4r^2/l^3 .
$$

Indeed Cauchy–Schwarz bounds the covariance by the product of the two suprema and the centered first derivative has magnitude at most $2/l$. Since $a/l^2\le.001$ and $|r|/l^2\le.0001$, the total cost including the $2/50$ carrier errors stays below .05. Both normalized contrast coordinates can take their derivative means at different centers. The bound is coordinatewise before summation. The same envelope applies at every trial c.

For any supplied levels match the first pair at each trial as in [R575](../R575/NOTES.md). The derivative in c of a reported row is the tilted mean of v because the factors gamma and its reciprocal cancel. Ordered supports give a strictly positive lower bound on the derivative of the first difference. Thus this fit is continuous and exact at every finite trial. The trial contrasts divided by a retain a continuous extension to zero strength. The signed-face construction BT4 now puts the entire disk of radius $.94a_0$ inside the attainable four-level contrast set.

## BY4 · Affine lines and the actual mixture

The normalized positive mixture has carrier comparison vector given by a positive average of $(\cos(2wt_c),-m\sin(2wt_c))$. The second coordinate retains the running m on the full band. This common comparison has norm at most one. Though the E weights in BY2 change with the whole mixture, every local derivative already lies in the same componentwise box around this fixed vector. In particular for the reported rows $Y$ with [translated center contrasts](../R575/NOTES.md),

$$\|\mathcal D Y\|\le1.05 n<.94(9n/8).$$

One field with free drift fits all four exactly in either convention at the specified gain. The residual after quotient matching is a line in centers with its first two entries zero. The strength slack is sufficient, and a hard common resource prior requires its own test. If the observations are perturbed, a rival budget covering the same perturbation keeps this particular fit feasible. The conclusion cannot force arbitrary error realizations into an exact disk with zero competitor budget.

## BY5 · The fifth sign and calibration failures

Use [R569](../R569/NOTES.md) on the support hull with its short phase and late lower bound. Order preservation survives at either fixed gain sign. A translated comparator still has a shared line image. The designed positive pair of [R570](../R570/NOTES.md) has strict point margins throughout its windows, which transfer by order and constant addition independently of gamma. Thus its five-row rejection survives when both BY1 and BO1–BO4 hold. This does not transfer the BU4 hard-cap constants, whose jet tolerances are tighter.

With equally weighted levels 0 and $\ln4$, at $\gamma=-1$ the calibrated output is $\ln(8/5)$, strictly below the arithmetic log $\ln2$. The positive unit exponent gives $\ln(5/2)$. Dividing by an assumed gain after an uncalibrated mean can change the margins and the inverse problem. At zero gamma the raw scale is constant. The continuous calibrated limit in BY2 would require an independently resolved derivative of the raw signal at zero. If $\gamma$ differs by row or weights vary freely, the common comparator can fail by [R578](../R578/NOTES.md). The proof gives no uniform conclusion at arbitrarily large strength or unbounded gain, and it establishes no realized coupling or laboratory sensitivity.
