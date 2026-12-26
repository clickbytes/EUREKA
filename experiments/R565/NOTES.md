# R565 · Two bounded regular modes that reverse a nearby clock trend twice

E-522 · [Plan](PLAN.md) · [Run](RUN-001.md) · [Exact algebra](check.py) · [Full result](results.txt) · [Review](review.md)

**A regular positive two-frequency response in a prescribed expanding background can exhibit three successive changes of alternating sign in a window too short for two extrema of any allowed single oscillator.** The strength ratio is tuned and the resulting sufficient tolerance goes as the cube of the duration. Both modes are finite at the matter origin. This construction bridges the early epochs in [R560](../R560/NOTES.md) and a local positive proper-time interval. It uses no estimate of the one-field phase.

## BJ1 · Two bounded histories

Use dimensionless proper-time ratio $t/t_c$ and $H=2/(3t)$ for $t>0$. Let $\omega t_c=N\pi+\pi/4$ at integer $N>0$. For fixed $A>0$ and positive b take the signal in dimensionless square units

$$S(t)=A(t_c/t)^2\,[\sin^2(\omega t)+b\sin^2(3\omega t)].$$

Both fields solve the regular branch of [R554](../R554/NOTES.md) with respective angular frequencies $\omega$ and $3\omega$. The limits at the origin of the unsquared fields $\sqrt A(t_c/t)\sin(\omega t)$ and $\sqrt{Ab}(t_c/t)\sin(3\omega t)$ are $\sqrt A\,\omega t_c$ and $3\sqrt{Ab}\,\omega t_c$. Co-located clocks see their positive sum of squares. A coherent cross response, source, phase jump, changing sensitivity or different origin would alter this transfer. The conditional inputs through 6507683 are extra premises for [STO N12](../R546/NOTES.md).

Use $x=2\omega(t-t_c)$, $\beta=1/(2\omega t_c)$, $d=\omega L$ with $L>0$. The half-span of the four gate **centers** is L. Their support has half-span $41L/40$ at the width used below. Both d and β are dimensionless. By angle addition,

$$\frac{2S}{A}=\frac{1+b+\sin x-b\sin3x}{(1+\beta x)^2}.$$

## BJ2 · Choose a positive, fixed strength ratio

Choose

$$0<\beta\le10^{-3},\qquad 16\beta^2\le d\le1/100,\qquad
b=\frac{1-2\beta-d^2/2}{3+2\beta-27d^2/2}.$$

For example $N=1200$ gives $\beta<1/7200$ and $d=1/1000$ obeys the timing conditions. The [R567](../R567/NOTES.md) budgets choose d from the exposure schedule. The ratio b is held fixed across readings and specified separately for each proposed duration. At these limits $3/10<b<7/20$. With $G=1+b$ and $c=(27b-1)/6>1$ one has the identity $1-3b-2\beta G=-3cd^2$. Therefore

$$\frac{2S}A-G=\frac{c(x^3-3d^2 x)-G\beta^2 x^2+\mathcal R_5(x)}{(1+\beta x)^2},\qquad
|\mathcal R_5(x)|\le \frac{1+243 b}{120}|x|^5.$$

Use Taylor through degree four for each sine, so the bound is absolute for real x. Subtracting the midpoint reference G is only an algebraic convenience. The sign of successive level changes removes a constant in the reported clock.

## BJ3 · Four proper-time windows

Normalize the gate-center abscissae by $v=x/d$. Take $v_i=-2,-1,1,2$ and let the four independent, normalized nonnegative exposure measures have support within $|v-v_i|\le1/20$. Their proper-time radii are $L/40$. No top-hat, common kernel, symmetry or timing-weight estimate beyond these intervals is needed. The cubic $v^3-3v$ takes values $(-2,2,-2,2)$. Its values throughout all four windows retain the corresponding signs and absolute values at least $3/2$. Indeed it increases beyond v = 1, takes the value $1.95^3-3(1.95)>3/2$ at the low edge of the last gate, and has both values at 0.95 and 1.05 below $-3/2$ around the minimum. Oddness supplies the other two. [R568](../R568/NOTES.md) examines this choice of abscissae.

## BJ4 · Held-out phases and observation errors

At $|v|\le41/20$, the unwanted even term costs at most $(27/20)(41/20)^2 d^3/16$. The fifth-order remainder costs at most $(1+243(7/20))(41/20)^5 d^3/(120\cdot10000)$. The positive denominator is at most $(1+41/2000000)^2$. Subtract these upper costs from $3d^3/2$, then divide by that denominator. The result is **greater than** $11d^3/10$ by rational arithmetic. In particular S on each entire window lies alternately below and above $AG/2$ by strictly more than $A d^3/2$. This margin is preserved by nonnegative averaging, even when the weights differ.

A log clock $Y=Y_0+k S$ with known nonzero signed k therefore has adjacent ideal gaps greater than $|k|A d^3$. Under two simultaneous deterministic budgets $\epsilon=|k|A d^3/8$ per reading per hypothesis, any compatible rival would change an adjacent difference by at most $4\epsilon=|k|A d^3/2$. The alternating pattern is forced under both hypotheses, with a reversal if k is negative.

For the competing **single** real field allow any phase, common calibration zero and constant signed sensitivity, and any $0<Q(t)\le(3\omega)^2$ in the same expanding background. The time and rate premise of [R564](../R564/NOTES.md) holds on the union of the supports and their intervening gaps. Indeed with $\Omega=3\omega$,

$$
\int_{t_c-41L/40}^{t_c+41L/40}(\Omega+1/t)\,dt
\le 3(41/20)d+\frac{2(41/20)d\beta}{1-(41/20)d\beta}<1<\pi/2.
$$

Two distinct interior extrema of the competing square cannot fit. This contrasts point and exposure shapes after adding the constant, with the entire response sign or the phase of a competitor unconstrained. It rules out a field in a bounded dynamical class. A sufficiently fast mode can still alternate. The direction of the test reverses if the readout gain changes sign between gates.

## BJ5 · Clock response and the near-zero threshold

For a fixed $k\ne0$, use $Y=Y_0+k\ln(1+S)$ under the positive fractional law. With $A\le1/1000$, the support satisfies $0\le S<2A$ since $G<27/20$ and $1+\beta x\ge 1-(41/20)\beta d$. The monotone transfer retains at least $1/(1+2A)>9/10$ of the calibrated square-level margin. Every average lies on the required side of $\ln(1+AG/2)$ in normalized units. A positive scale average followed by log also lies on that side. The same two budgets still leave a strict adjacent margin. The competitor needs only a fixed response monotone in its square. See [R553](../R553/NOTES.md) for the distinction between point calibration and exposure order.

At $A=0$ the margin vanishes. At k zero all four ideal clock levels coincide. The unknown zero is constant in time and the envelopes require bounded measurement error. Arbitrary calibration drift can generate this order. A bound on the mass from an independently specified clean oscillator could support a shape test. A chosen background, adiabatic clock transfer and reference sensitivity remain physical input. The constructed pair has a prescribed common phase and controlled amplitude tuning. Other multi-mode mixtures may look exactly like one field within realistic budgets. The local upper limits on separation in [R562](../R562/NOTES.md) and [R566](../R566/NOTES.md) address the opposite question.

A second coherent direction of the same regular mass would again be hidden in its total amplitude. An arbitrary sign or gain change across the four epochs breaks the shared-response premise. This is a counterexample to universal single-mode compatibility in an analytical family with an upper frequency bound. No local clock record has been classified.

## Completion of the phase challenge

The [independent challenge](review.md) examined the R564 half-turn draft. The amended [R564](../R564/NOTES.md) at 7f93526 uses the correct quarter-turn bound, positive orientations only at the two axes and the continuity of a scalar gate representative. There is also a fixed-level proof here. The strict true margins force every admissible one-mode average to lie on its prescribed side of one common reference. Nonnegative normalized means on the four ordered windows then provide four ordered rival point levels on those sides. The continuous response must cross the selected level in each of the three intervening intervals. Passing back through the fixed monotone law gives alternating high and low square samples even if the competitor's own zero differs. The rival square would have at least two distinct internal stationary points. Its rotation budget is below 1. This closes both requested scope fixes.
