# R543 · An exact ambiguity in the number of fields

E-500 · [plan](PLAN.md) · [run](RUN-001.md) · [checker](check.py) · [review](review.md)

**When $Q a^6$ is constant, every finite positive sum of squared modes with the same equation can be represented by one squared mode plus a constant.** A clock with a free zero cannot count those modes, even with a continuous noiseless record. For positive $Q a^6$ the conclusion extends to every real solution of the induced third-order equation. This resolves the free-offset question left by [R538](../R538/NOTES.md).

## AN1 · Symmetry and its converse

Use [R535](../R535/NOTES.md) and R538 at EUREKA 94d2dcd. Work on a connected proper-time interval with $a>0$, $H=\dot a/a$ and $Q$ prescribed, smooth and common to all dimensionless real modes. Each satisfies $\ddot x+3H\dot x+Qx=0$. The calibrated log record is $y=y_0+\sum_i x_i^2$ with constant unknown $y_0$. Positive coefficients are absorbed into the modes. This assumes a common scalar response without additional independently resolved drivers.

R535 gives $L(y-y_0)=0$ and $L1=12HQ+2\dot Q=2a^{-6}(a^6 Q)^{\cdot}$. Thus a nonzero constant shift preserves the equation exactly when $a^6Q=K$ is constant on the interval. If this condition fails anywhere, two compatible continuous records that agree must use the same zero. A rank-two state at even one epoch then precludes a one-field interpretation by R538. Such states exist by choosing two independent initial states. This proves necessity for **universal** concealment in this family. It does not imply that any particular multi-field record has rank two.

## AN2 · Remove damping by a change of time

Normalize a at one epoch and set $d\tau=a^{-3}dt$. This is an increasing coordinate with time units, not a change to the clock calibration. In the following primes mean derivatives in $\tau$. The factor $r=a^{-3}$ has $\dot r=-3Hr$, so

$$\ddot x+3H\dot x+Qx=r^2(x''+Kx),\qquad Lz=r^3(z'''+4Kz').$$

K has units of inverse time squared. A finite proper-time interval maps to an interval where these real solutions are unique. Neither a full oscillation nor access to an asymptotic epoch is required.

## AN3 · Positive K

With $\Omega=\sqrt K$ every real solution takes the form $z=A+B\cos(2\Omega\tau)+D\sin(2\Omega\tau)$. Write $R=\sqrt{B^2+D^2}$ and $v=(\cos\Omega\tau,\sin\Omega\tau)^T$. Then

$$z=(A-R)+v^T\begin{pmatrix}R+B&D\\D&R-B\end{pmatrix}v.$$

The matrix has zero determinant and trace $2R\ge0$. It factors as $bb^T$ for a real b including zero. The new offset absorbs $A-R$ and $b^T v$ is a real mode. A constant record maps to the zero field. If a nonzero field were required independently, that branch would fail. With the original offset fixed, $A=R$ would instead be necessary for a single square.

## AN4 · Other signs

- At $K=0$, write $z=A+B\tau+D\tau^2$. A square plus a constant exists exactly for $D>0$ or $B=D=0$. For $D>0$ take $x=\sqrt D\,\tau+B/(2\sqrt D)$. For a sum of squares D is the sum of squared slopes, so its vanishing also kills B. The linear solution $z=\tau$ of the third-order equation fails this test.
- At $K<0$, write $\lambda=\sqrt{-K}$ and $z=A+B e^{2\lambda\tau}+D e^{-2\lambda\tau}$. A square plus a constant exists exactly when $B,D\ge0$ by comparing coefficients of the independent exponentials. Take $x=\sqrt B e^{\lambda\tau}+\sqrt D e^{-\lambda\tau}$ and absorb $A-2\sqrt{BD}$. Both coefficients are automatically nonnegative for a sum of real squares. The solution $-e^{2\lambda\tau}$ fails for every constant shift.

These last two cases separate arbitrary solutions of the linear equation from physically allowed positive sums. The unstable sign is a mathematical control.

## AN5 · Where this applies

For the [R536](../R536/NOTES.md) law $Q=\mu+\kappa a^{-3}$ one has $L1=6H(2\mu+\kappa a^{-3})$. With nonnegative coefficients and at least one positive, a nonzero H anywhere breaks the symmetry. At constant a the symmetry is exact. A varying background with $Q=K a^{-6}$ also has the symmetry, even in expansion. The latter is a special mathematical example outside the nontrivial constant-plus-density law.

Equality including the adjusted zero holds before averaging. Any identical linear processing of the two predicted records therefore preserves the ambiguity. Conversely finite gates can create other ambiguities when the continuous symmetry is broken. See [R544](../R544/NOTES.md) and [R545](../R545/NOTES.md). Separate observations that fix the clock zero or distinguish individual field directions fall outside this theorem. No measured field multiplicity follows.
