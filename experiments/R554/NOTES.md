# R554 · A four-epoch test of the regular matter-era branch

E-511 · [Plan](PLAN.md) · [Run](RUN-001.md) · [Exact check](check.py) · [Review](review.md)

**Four calibrated readings can reject every positive regular single-frequency square in a prescribed matter background, even with no frequency estimate and a free clock zero.** A particular combination of their differences equals a variance. A second mode of exactly the same frequency stays invisible. This removes the divergent mode in the [R551](../R551/NOTES.md) example by changing the physical question to distinct masses.

## AY1 · The boundary selects a phase

Adopt the oscillator in N12 of [STO](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/27f8d868ed16cc121bd908dd641cb5859611d6a4/docs/theory.md#L159) at 27f8d868ed16cc121bd908dd641cb5859611d6a4. Take $H=2/(3t)$ for all $t>0$ and constant angular frequency $\omega>0$. Then $t\phi$ solves the undamped oscillator equation. Requiring bounded $\phi$ as $t\downarrow0$ removes $\cos(\omega t)/t$. The remaining family is

$$\phi(t)=\phi_{\rm ini}\frac{\sin(\omega t)}{\omega t}.$$

This extrapolation to a common proper-time origin is a premise. A finite onset of matter domination with arbitrary matching data could leave a cosine admixture. For a clock with known response to the square, calibrate the sign and absorb its positive magnitude into each coefficient. Assume one local record at $t=jT,\ j=1,2,3,4$ with $T>0$. Use

$$y_j=b+\sum_i A_i\,\frac{\sin^2(jp_i)}{j^2},\qquad p_i=\omega_iT>0,\quad A_i\ge0.$$

Readings, A, b and p are dimensionless. In the exact log quadratic with $g_i=C_i/M^2$ and response $g_i\phi_i^2/2$, $A_i=C_i\phi_{{\rm ini},i}^2/(2M^2 p_i^2)$. This map requires the fixed scale reference and calibration identified in [R546](../R546/NOTES.md). A positive **sum** assumes separate square responses, with no cross terms, on a specified common background. The extension to several fields is additional to STO. No derivative measurement enters.

## AY2 · Three differences become moments

Set $z_i=\sin^2p_i\in[0,1]$. Double-, triple- and quadruple-angle identities give the contribution of one unit coefficient in chronological order,

$$\left(z,\ z(1-z),\ z(1-4z/3)^2,\ z(1-z)(1-2z)^2\right).$$

For the four readings define

$$d_0=y_1-y_2,\qquad d_1=\tfrac32d_0-\tfrac9{16}(y_1-y_3),\qquad
d_2=\tfrac14(y_1-y_4)-\tfrac54d_0+2d_1.$$

Substitution cancels b and gives the three raw moments

$$\boxed{d_k=\sum_i A_i z_i^{k+2},\qquad k=0,1,2.}$$

The three linear contrasts span the zero-free information since the coefficients on $y_2,y_3,y_4$ are triangular with nonzero diagonal. A single fitted zero then restores the levels if the contrasts agree.

## AY3 · Complete ideal test for one regular mass

For exact point data:

- $d_0<0$ contradicts the calibrated positive model. At $d_0=0$ require $d_1=d_2=0$. All readings are then equal. Zero amplitude or sampling at a common node gives a constant sequence.
- At $d_0>0$ set $z=d_1/d_0$. Require $0<z\le1$, $d_0d_2=d_1^2$ and at least one $p=\omega T$ in the permitted band with $\sin^2 p=z$. The upper endpoint $z=1$ includes the alternating case. The lower endpoint cannot carry positive weight for a finite coefficient.
- These conditions suffice. Choose $A=d_0/z^2$ and $b=y_1-Az$. The three contrasts agree, and the recovered offset matches the four readings. The sign of $\phi_{\rm ini}$ remains free.

The lifted determinant is a variance numerator. In the positive model,

$$d_0d_2-d_1^2=\sum_{i<j} A_i A_j z_i^2 z_j^2 (z_i-z_j)^2.$$

Thus a positive value requires at least two active, distinguishable phase values in this model. A negative value challenges **every** positive sum in it. A constant gain scales the determinant by its square. See [R558](../R558/NOTES.md) for all compatible moment triples including the open endpoint. Finite exposures can yield positive variance for a single mass. [R555](../R555/NOTES.md) derives that correction.

## AY4 · An entirely regular counterexample to a single field

Set $p_1=\pi/6$, $p_2=\pi/3$, $A_1=A>0$, $A_2=A/9$. Both fields are regular. They have equal initial weighted strengths $A_i p_i^2$ only if the amplitude ratio were $1/4$. Here the initial second strength is $4/9$ of the first. The chosen ratio instead equalizes their moment weights $A_i z_i^2=A/16$.

| Quantity | Value after removing the constant from readings |
|---|---|
| $y_1-b,y_2-b,y_3-b,y_4-b$ | $A(1/3,5/24,1/9,5/96)$ |
| $d_0,d_1,d_2$ | $A(1/8,1/16,5/128)$ |
| $d_0d_2-d_1^2$ | $A^2/1024$ |
| Phase-coordinate mean and variance | $1/2,\ 1/16$ |

The negative control for the **interpretation** is a pair at the same mass and the same regular phase. Their response is exactly the square of one rescaled mode. Another negative control is the pair $p,\pi-p$ with $0<p<\pi$ at point epochs. Only their total A is visible. [R557](../R557/NOTES.md) gives the mass and origin conditions. [R556](../R556/NOTES.md) provides the finite-width error test.

## AY5 · The clock origin and gain matter

An unknown additive reading zero b cancels. An unknown temporal origin changes all phases and the geometric envelope. For a regular mode with $p=\pi/2$ observed at $(j+1)T$, the four signal contributions in units of A are $(0,1/9,0,1/25)$. Assuming epochs $jT$ would yield $d_0=-A/9$. That apparent rejection is entirely due to the wrong origin. A sign reversal of the gain would also change the first-moment sign test. The negative-square version requires a common sign correction first. Independently signed terms evade the positive-mixture interpretation. With k zero the proposed calibrated ratio cannot be formed.

A single driver, a fixed calibrated sensitivity over the finite range, a common zero and a specified exposure law remain essential. STO S2 is a differential relation. This calculation alone cannot extend it to an exact clock response, infer the cosmic time origin, or establish that a local sensor follows these modes.
