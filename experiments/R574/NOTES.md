# R574 · A common response bound for two ways of averaging a weak quadratic clock

E-531 · [Protocol](PLAN.md) · [Run](RUN-001.md) · [Source](check.py) · [Transcript](results.txt) · [Review](review.md)

An instrument that averages a positive clock scale before taking its log generally reports a different number from one that averages the log. When the proper-time gates are translated copies, the two distinct conventions both preserve a useful directional response bound at small **fitted** strength. Its constants hold at every trial frequency in an explicit subinterval. This prepares the exact finite interpolation in [R575](../R575/NOTES.md).

## BS1 · One time scale for all trials

Use the regular square of [R572](../R572/NOTES.md) after 29c168b. Let $W=\omega_+$ and $v=W(t-t_c)$, $m=\omega/W$, $u=\omega t$, $R=t_c/t$. Put

$$g_\omega(v)=W^2 f_\omega(t)=R^2\sin^2(u)/(2m^2),\qquad \alpha=1/600000.$$

All quantities in this expression are dimensionless. The coefficient a is $B/W^2$ for a fixed positive square sensitivity folded into B. Under the fractional version the clock law is $b+c v+\ln(1+a g_\omega)$ in calibrated log units. The signed constant gain has been divided out once. This calibration assumes fixed competing response conventions. The same derivation works for a clock of either fixed sign when its output is in those calibrated units. The premise for fractional changes is discussed in [R546](../R546/NOTES.md) at EUREKA 6507683 against STO 27f8d868ed16cc121bd908dd641cb5859611d6a4. A log-quadratic clock reads $b+c v+a g_\omega$. The unknown drift c has reading units per unit v and equals a proper-time slope divided by W after calibration.

Assume $t_c\omega_-\ge3000$, $t_c(W-\omega_-)\ge2\pi$ and all gates inside $|v|\le1/200$. Restrict trials to $J=[W-2\pi/t_c,W]$. Then $\omega t\ge2999$, $1\ge m\ge1-2\pi/3000>0$, $R^2\le(1-\alpha)^{-2}$ throughout the hull.

## BS2 · Enough derivative control through third order

Primes now refer to dimensionless v. From [R572 BQ4](../R572/NOTES.md),

$$0\le g<1,\quad
 g'=R^2 m^{-1}\left[\tfrac12\sin 2u-\sin^2u/u\right],\quad
 |g'|<1,\quad |g''|<2,\quad |g'''|<3.$$

In fact the pair $(g'',g'''/2)$ differs in **each** coordinate from $e=(\cos(2\omega t_c),-\sin(2\omega t_c))$ by less than $1/50$. A direct verification is in [the checker](check.py). The time support and frequency premises yield these bounds simultaneously. Thus a normalized positive average over an arbitrary supported gate also satisfies the component bounds. At a fixed slope, a convolution with one normalized positive shape translated across centers also obeys them on the interval between those centers, provided the translated supports stay within the hull. This statement uses one fixed measure on relative displacements during differentiation.

## BS3 · The logarithm changes the two coordinates in a small box

Let $0<a\le1/1000$. Write $\Phi_a(g)=\ln(1+a g)/a$ with continuous value g at zero. With $D=1+a g\ge1$, the dimensionless derivatives are

$$
\Phi_a(g)''=g''/D-a(g')^2/D^2,\qquad
\Phi_a(g)'''=g'''/D-3a g'g''/D^2+2a^2(g')^3/D^3.
$$

Use $0\le1-1/D\le a$ and the BS2 envelope. The first coordinate changes by at most $3a$, the second by $(9/2)a+a^2$. Therefore their total absolute deviation from e, using the original component ceilings too, is at most

$$
\varepsilon_v=2/50+3a+(9/2)a+a^2<1/20.
$$

This extends continuously to an amplitude of zero. It applies at clock nodes without dividing by the slope or by a field strength. The lower bound on D is essential. For a law $\ln(1-a g)$ this branch would have to be reformulated with a domain ceiling.

## BS4 · Preserve the location of averaging

1. **Arithmetic log exposed at ordered gates.** Apply the [R572 divided differences](../R572/NOTES.md) with the actual fixed normalized gate profiles, using dimensionless $v$ for the timing columns. Its normalized contrast is $(2D_2,3D_3)$. For the log-fractional input apply the derivative box to the function $\Phi_a(g)$ first. Then positive averages of the two derivative controls give the same component bounds at the fixed advertised observation rows. This step requires arithmetic observation of the log clock, with no row-dependent change of the response denominator.
2. **Log taken after scale averaging.** Use a fixed common proper-time shape translated in v. Let the input in the log be $b+c v+\ln(1+a g)$ and the instrument report $\ln\langle \exp(Y)\rangle$. At relative displacement u0 from the jth center $v_j$, one gets
$$
b+c v_j+\ln M(c)+\ln[1+a\,g_c(v_j)],\quad
M(c)=\langle e^{c u_0}\rangle,\quad
g_c(v)=\frac{\langle e^{c u_0}g(v+u_0)\rangle}{M(c)}.
$$
This calculation requires unit gain in the exponent on the log-fractional branch. A powered fractional response with another signed gain needs its own bound. The tilt and the moment constant include the true trial slope. At any finite c the tilted weights are positive and normalized. They preserve the BS2 bounds, whatever c is, and the gate-image nuisance is affine in the centers. Apply BS3 to that convolution and take divided differences of the **centers**. The resulting direction box is valid for any one constant c associated with a given comparison. No differentiation through a running slope is required.

The cases differ when proper-time means and exponential levels are exchanged. The proof does not grant a simple projection of the log gate with arbitrary transfer normalization. [R573](../R573/NOTES.md) and [R578](../R578/NOTES.md) give the limitations if the shapes vary.

## BS5 · Other response cases and singular limits

With arithmetic log readings and an exact log-square response, the normalized jet is already that of g. For averaging a positive ratio whose **log** follows the exact quadratic, the response instead involves a log of an exponential of a. A comparison that includes that fourth instrument law needs its own bound. At zero known sensitivity there is no square driver available to fit a non-affine record. If the calibration merely reverses the signed ratio one must apply that inversion before reducing the gate rows, with its appropriate order law. A sign that changes between epochs can create a varying phase vector. These distinctions apply to each local derivative bound separately. The conditional math concerns a small dimensionless square shift under an assumed driver and a free clock calibration. Neither the signal law nor its physical strength is established by this calculation.
