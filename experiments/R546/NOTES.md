# R546 · A proposed clarification for STO N12

E-503 · [plan and amendment](PLAN.md) · [run](RUN-001.md) · [check](check.py) · [review](review.md)

**A quadratic fractional response gives a curved force–clock relation in a log clock.** With three distinct calibrated clock levels and simultaneous signed forces, the coupling could still be recovered even when both zero points are unknown. This is a conditional transfer note for the author. No changes were made to STO.

## AQ1 · Which quadratic?

At STO commit [27f8d86, S2](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/27f8d868ed16cc121bd908dd641cb5859611d6a4/docs/theory.md#L68), a differential mass ratio uses a change in $\ln(v/\Lambda)$. [N5, N7 and N12](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/27f8d868ed16cc121bd908dd641cb5859611d6a4/docs/theory.md#L152-L159) discuss logarithmic limits, linear coupling and a quadratic shift denoted by $\delta v$. Specify the exact finite variable before using the inverse. This note does not assume which convention the author intended.

Let $R=v/\Lambda_{\rm QCD}$, $R_*$ its value at the field origin, $u=\ln(R/R_*)$, $s=R/R_*-1$ and $x=\phi/M$ dimensionless with reduced Planck mass M. Fix other drivers. Interpreting a fractional v shift as s also requires fixed $\Lambda_{\rm QCD}$ relative to the chosen reference, or an explicit response for the ratio itself. Compare

- **Log quadratic** $u=Cx^2/2$, the variable used in [P187](../../papers/P187/paper.pdf).
- **Fractional quadratic** $s=Cx^2/2$, hence $u=\ln(1+s)$ with $s>-1$.

They agree at first order in the shift. S2 alone does not guarantee a constant finite clock sensitivity or constant composition fractions. We require an independently calibrated reading $Y=Y_0+ku$, known nonzero k, and [P187 F01](../R534/NOTES.md) at each common state. The signed, normalized two-source contrast gives $P=(du/dx)^2$. Source and test coefficients must be known at each visit. Both the clock and the contrast are dimensionless. The reader is a local matter clock and the motion of test matter. The scale response is through $d\ln R=d\ln v-d\ln\Lambda_{\rm QCD}$ with M fixed in the coordinate convention. STO does not fix the additional scalar force law.

## AQ2–AQ3 · Shape and size

For a log quadratic $P=2Cu$. For a fractional quadratic,

$$P=\frac{2Cs}{(1+s)^2}=2C(e^{-u}-e^{-2u}),\qquad \frac{dP}{du}=2C\frac{1-s}{(1+s)^2}.$$

At a fractional 1% increase, $u=\ln(1.01)=0.00995033085$. Applying the straight-line rule $C_{\rm app}=\tfrac12\,dP/du$ would return $0.97049309C$. The secant from zero to that point gives $C_{\rm app}/C=s/[(1+s)^2\ln(1+s)]=0.98518940$. These are errors of about 2.95% and 1.48% in an idealized inference. They are not shifts in a measured limit. Both ratios approach one at zero. Keeping only first-order clock and force coefficients cannot justify resolving these differences.

## AQ4 · A three-level inversion with two unknown zeros

With absolute references available, $(ds/dx)^2=e^{2u}P=2Cs$. Transform both axes. If the force result instead reads $Z=P_0+P$, where $P_0$ is constant **after** normalization, set $t=e^{-Y/k}$ and $b=e^{Y_0/k}>0$. The letter t here labels a positive clock coordinate, not time. Since $e^{-u}=bt$,

$$Z=P_0+\alpha t+\beta t^2,\qquad \alpha=2Cb,\quad \beta=-2Cb^2.$$

Three distinct t values determine the polynomial by interpolation. For a nonconstant physical solution,

$$\boxed{b=-\beta/\alpha,\qquad C=-\alpha^2/(2\beta),\qquad Y_0=k\ln b.}$$

Check $\alpha\beta<0$ and $s_i=1/(bt_i)-1$ with $s_i/C\ge0$. These conditions are sufficient at the level of unrelated field positions since $x_i=\pm\sqrt{2s_i/C}$. They say nothing about a time history. The inferred $P_0$ is the constant polynomial coefficient. Translating Y rescales t and the fitted coefficients but leaves C invariant. The free clock shift is useful only with an absolute response model for the derivative. An unknown gain multiplying P scales the inferred C. Neither unmatched gates nor generic time-dependent source biases are covered.

For example $t=(1/2,1/3,1/4)$ and $Z=(7,7+4/3,7+3/2)$ give $(P_0,\alpha,\beta)=(7,12,-24)$ and $(b,C)=(2,3)$. This deliberately large algebraic example checks signs. It is not a weak-field estimate. Nearly coincident clock levels make interpolation ill-conditioned. A fourth level tests the polynomial restriction.

## AQ5 · When three levels discriminate

For positive C and $0\le s<3$, $P_{uu}=2C(e^{-u}-4e^{-2u})<0$. Any three distinct levels in that range are strictly concave in u, also in Y, so an exact affine log law with any offset cannot fit them. This is a noiseless criterion. It applies to small fractional shifts if the extra response assumptions are valid.

Outside that range, the slope vanishes at $s=1$ and changes sign. Curvature vanishes at $s=3$. For $e^{-u}=(4/9,2/9,1/9)$ the three log levels are equally spaced and $P/(2C)=(20,14,8)/81$ is an arithmetic progression. Thus a straight line can coincide at all three points. Its slope is negative, so a log quadratic with separately required positive coupling is already excluded. With either sign permitted and both offsets free the ambiguity is real. For $C<0$ use $-1<s\le0$, with positive curvature. At $C=0$ no clock variation remains. Fewer than three distinct levels cannot determine three coefficients. One level at zero shift is allowed. A zero of only one of $\alpha,\beta$ is impossible for finite b and nonzero C.

**Suggested wording for N12.** Specify whether the quadratic law defines a fractional shift or a log shift of a named scale ratio. State the order retained in mapping it to a measured clock ratio. If the fractional form is exact, use the transformed contrast above and distinguish individual clock readings from their exposure averages. See [R547](../R547/NOTES.md) and [R548](../R548/NOTES.md).
