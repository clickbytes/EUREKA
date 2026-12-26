# R568 · Local cubic four-row contrast

E-525 · [Plan](PLAN.md) · [Algebra](check.py) · [Run record](RUN-001.md) · [First challenge](review.md) · [Final review](review-2.md)

## BM1 · The design question

On $[-2,2]$ in dimensionless coordinates consider $P(x)=x^3+c x+b$. Pick any c, a free b, and four distinct ordered points. For a strict alternating sequence maximize the minimum magnitude of the three adjacent differences. This is a joint optimum over timing and linear tuning. For an adversarial unrestricted slope, no design forces alternation. In a clock application the designed coefficient comes from a field strength ratio, while a separate unaccounted reading drift changes it.

## BM2 · A global maximum, with no symmetry assumption

A pattern $(-,+,-)$ requires a negative derivative twice with a positive derivative between by the mean-value theorem, impossible for the upward convex parabola $3x^2+c$. To get $(+,-,+)$ the parabola must have two distinct roots $-r,r$ inside the observing interval. Hence $0<r<2$ and $c=-3r^2$. The ordered intermediate derivative points force $x_0<-r<x_2$, $x_1<r<x_3$ and allow the two inner samples to sit on different sides of either extremum. The following argument handles all of them.

The largest possible first upward step is from the left endpoint to the local maximum at $-r$, since $x_0<-r$, $x_1<r$. The largest possible middle drop is from the maximum to the minimum. The largest possible last upward step is from the minimum at r to the right endpoint. All three are attained together on $(-2,-r,r,2)$. The best gap at fixed r is therefore

$$g(r)=\min(8-6r^2+2r^3,\ 4r^3).$$

The first polynomial decreases strictly on $(0,2)$ by $6r(r-2)<0$. The other increases strictly. They cross at $r=1$ because their difference is $2(1-r)(r+2)^2$. Thus **the maximum smallest gap is four**, uniquely attained at $(-2,-1,1,2)$ with $c=-3$ up to the free constant. At a repeated epoch the minimum gap is zero. At $c\ge0$ or $c\le-12$ the necessary two interior derivative roots fail. Reversing the sign of the clock response reverses all changes without affecting their absolute values.

The earlier record at 9cae43a stopped at a lower bound on the largest absolute level. That quantity cannot alone bound the minimum of the three alternating steps. We keep its exact interpolation control below.

## BM3 · Contrast and spacing controls

For exact values, the barycentric weights $w_i=1/\prod_{j\ne i}(x_i-x_j)$ annihilate constants, linear and quadratic terms and give a unit dot product with the cube. At our optimum these are $(-1,2,-2,1)/12$. They remove an affine contribution to the signed contrast. A single-field competitor with another frequency can also have nonzero third divided difference. The sign of this contrast alone does not furnish the [R564](../R564/NOTES.md) phase result.

For three equal steps of spacing s the contrast weights are $(-1,3,-3,1)/(6s^3)$. If the minimum alternating magnitude is m, the weighted adjacent differences give $4m\le6s^3$. Since $s\le4/3$, the maximum is at most $32/9$. Equality occurs at $(-2,-2/3,2/3,2)$ with $c=-28/9$. The gain in minimum gap at the optimized unequal spacing is $4/(32/9)=9/8$ under the same span and unit cubic coefficient. For a cubic coefficient c3 of inverse-time-cubed units and a half-span L in time, use $x=2(t-t_c)/L$. The physical gap at the optimum is $|c_3|L^3/2$ in reading units when the response is normalized this way.

## BM4–BM5 · Finite support and shared errors

For $P=x^3-3x+b$ and perturbation in x of at most $1/20$ about each chosen center, every reading lies on its prescribed side of b by more than $3/2$. This follows from the lower outer edge $P(1.95)-b>3/2$, the two inner edges $P(0.95),P(1.05)<b-3/2$, derivative signs and oddness about b. The full window spans $[-2.05,2.05]$. If unmodeled deviations per reading relative to a shared constant are bounded by $r_0$ and the residual linear coefficient is bounded by $r_1$, every absolute margin remains above $3/2-r_0-41r_1/20$ when this is positive. A small additional quadratic bounded in coefficient by $r_2$ subtracts $(41/20)^2r_2$ from the lower margin. These bounds survive averaging with any nonnegative normalized gate supported within the declared windows. A common shift of the constant changes neither the margin nor the allowed boxes.

For the known positive scale K multiplying the square-normalized cubic, the physical adjacent gap is above twice the retained margin times K. Two closed per-side measurement budgets e each preserve separation from a sign-incompatible model when $4e$ is below that gap bound. A constant signed response calibration scales the gap by its absolute gain. A time-dependent calibration can absorb arbitrary level changes if left free. An unknown linear slope can destroy the order even when the interpolation contrast survives. For instance add $4x$ to $x^3-3x$ to get the increasing record $x^3+x$. This exhibits the precise role of a drift prior.

For [R565](../R565/NOTES.md) at 6d6221a use $v=x/d$ and $K=A c d^3/2$ before the exact denominator correction. The width $d/20$ in x becomes $1/20$ in v. The live proof bounds dilution and the Taylor remainder separately, and the denominator varies within support. The optimum above concerns the nominal monic cubic. Those error terms can change the best schedule for the full dynamical problem. The [R567](../R567/NOTES.md) budget explicitly tracks physical phase and exposure duration.

Model premises derive from the frozen batch at fa5de04, EUREKA 6507683, STO 27f8d868ed16cc121bd908dd641cb5859611d6a4 as a conditional prior. The weights and proper-time conventions above require an input readout law independent of the mechanical equation.
