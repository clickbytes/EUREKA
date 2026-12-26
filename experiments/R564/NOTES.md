# R564 · Three alternating changes need time to turn

E-521 · [Plan](PLAN.md) · [Run record](RUN-001.md) · [Exact checker](check.py) · [Output](results.txt) · [Initial challenge](review.md) · [Amended review](review-2.md)

Take four clock measurements, each a positive normalized exposure in its own time window. Separate the windows and order them by time. Remove the error budget from each adjacent difference. If the surviving signs alternate, any single homogeneous oscillator with a fixed monotone quadratic clock response must have enough time to traverse at least a quarter cycle between two internal turning events. A frequency ceiling and expansion bound can exclude that possibility. The test only needs a constant calibration zero shared by the four readings. No derivative estimate of the record is needed.

## BI1 · A global rotation budget with locally reversing angle

For one dimensionless real field x, proper time t and continuous coefficients let

$$x''+3H x'+Qx=0,\qquad 0<Q(t)\le\Omega^2,\quad\Omega>0.$$

H and Ω have units of inverse time and Q of inverse time squared. The equation permits time-varying Q. Choose a fixed inverse time Ω and $z=x'/\Omega$. A nontrivial state never reaches $(x,z)=(0,0)$ by uniqueness. On a closed interval with continuous H and Q use a continuous lift of $\arg(z+i x)$. Its derivative is

$$
\theta'=\frac{z x'-x z'}{x^2+z^2}
=\frac{\Omega z^2+(Q/\Omega)x^2+3H xz}{x^2+z^2}.
$$

The first two terms form a convex combination. Using $2|xz|\le x^2+z^2$ gives the safe upper bound

$$\theta'\le\Omega+\tfrac32|H|,\qquad
\theta(b)-\theta(a)\le\Delta_{[a,b]}=\Omega(b-a)+\tfrac32\int_a^b |H(t)|\,dt.$$

**Withdrawn:** the first draft at 9cae43a also claimed strict global positivity of the derivative and a phase requirement of π. Take $x=1,z=-1,H=\Omega,Q=\Omega^2$. The rate is $-\Omega/2$. Such states occur for allowed initial data. At $x=z=1$ the same system reaches the upper bound. The original code's derivative test subtracted the proposed answer from itself and failed to challenge the lower sign. It is superseded by direct substitution from the evolution equations.

## BI2 · Axis crossings still have a fixed direction

The square has zero derivative exactly at x zero or z zero. Their angles are integer multiples of $\pi/2$. At $x=0$ we have $\theta'=\Omega$ and at $z=0$ we have $\theta'=Q/\Omega$. Both are strictly positive. Each axis level can therefore be crossed only in the upward direction. If a level were reached a second time, continuity would require a return from larger to smaller values at that level. Strictly positive derivative there forbids this return. The angle may move backward inside one open quadrant. It cannot recross its boundary downward.

In particular consecutive stationary points of a nonconstant square are separated by a net angle of $\pi/2$, and any two distinct stationary events require at least that much forward rotation. A field node gives a minimum of the square and a velocity zero gives a maximum since $(x^2)''=-2Qx^2<0$ there. A constant positive square would require a constant nonzero solution, impossible at positive Q.

## BI3 · Exposures and shared errors

Let $I_j$ be four closed proper-time subintervals ordered with $\max I_j<\min I_{j+1}$. Each reading is the mean of a continuous clock law $b+g(x^2)$ under a normalized nonnegative measure supported in $I_j$. The same monotone g, increasing or decreasing, applies throughout. A further strictly monotone transformation after averaging also preserves an alternative ordering. The calibration excess b is constant. Gains may have either fixed sign. For the proof with a nonlinear outer transformation, move each ideal reading to a representative value of the **final** point response via continuity.

For each j the mean lies between the minimum and maximum on the entire containing time interval. The intermediate value theorem supplies an actual epoch $\xi_j\in I_j$ with that value, even if the measure omits the center. The four epochs are ordered. A strict pattern of adjacent differences with signs $(+,-,+)$ or $(-,+,-)$ passes back to the four square levels, reversing signs under a decreasing g. For a merely monotone g, strict output order still enforces strict input order. The mean-value theorem supplies three intermediate proper times with alternating signs of $(x^2)'$. Two further applications of continuity give two distinct interior zeros of that derivative, hence angle demand at least $\pi/2$.

Let $B_j$ be reported readings with deterministic closed errors e on the one-field fit. The observation rule at uniform radius e requires the three measured differences to alternate, each in magnitude **strictly above** $2e$. For row-specific radii use $e_j+e_{j+1}$. With a joint model use the support bounds of its signed adjacent differences. For a theoretical generating record and a rival each having radius e, require ideal consecutive differences above $4e$ to separate their boxes this way. At equality the ordering may become tied. A zero gain or zero field admits constant levels only.

## BI4 · Closed duration control

Put $I=[\inf I_1,\sup I_4]$. The two derivative zeros forced by strict changes both lie inside I. As $\Omega>0$, any strictly shorter intervening interval has strictly smaller $\Delta$. It follows that

$$\boxed{\Delta_I\le\pi/2\ \Longrightarrow\ \text{strict alternation in four gates excludes the stated single field}.}$$

In the matter law the bound is $\Omega(t_b-t_a)+\ln(t_b/t_a)$ with $t_a>0$. In the static limit with $Q=\Omega^2$, H zero, node and turning point spacing is exactly $\pi/(2\Omega)$. For any small $0<\delta<\pi/4$ use the square $\sin^2(\Omega t)$ at phases $-\delta,0,\pi/2,\pi/2+\delta$ after an arbitrary phase translation. The changes alternate strictly in a span with $\Delta=\pi/2+2\delta$. Thus equality in the safe duration condition is legitimate and a larger universal cutoff fails. The four samples can have strictly positive widths sufficiently small by continuity. The control attacks the original π threshold directly.

For $Q=0$ identically, $x'=\text{constant}\cdot\exp(-3\int H\,dt)$ has fixed sign or vanishes identically. Its square is monotone on each side of at most one node. The same simple conclusion does not follow from a point with Q zero in an otherwise arbitrary nonpositive-coefficient model. Where Q changes sign, changes of orientation at the axes need separate proof.

## BI5 · Challenges and scope

Overlapping supports remove time ordering. With all four containing a rising section of a single signal, the four weight functions can select earlier, later, earlier, later times inside that section. A signed kernel can report a value outside the signal range. A time-dependent zero alone can carry an arbitrary pattern even with x zero. The observation rule excludes such nuisances unless their effects are covered by the signed budget. A static zero carries no slope, yet an unknown slope changes the directions of some differences. The [R565 example](../R565/NOTES.md) specifies its own true direction with timing uncertainty.

The phase integral uses specified regular coefficients in a common proper-time frame with known response to one field and all other drivers fixed. The displacement of the **field** zero as a function of time would require a new dynamic equation. The additive clock zero here is independent of time. This test can reject the stated single slow square. Faster dynamics or another driver could also produce an alternating clock. Conditional source scope follows [R511](../R511/NOTES.md) and [R554](../R554/NOTES.md) at EUREKA 6507683, with STO 27f8d868ed16cc121bd908dd641cb5859611d6a4 as a separate pinned hypothesis.
