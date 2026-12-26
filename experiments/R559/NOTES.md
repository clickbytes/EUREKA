# R559 · One interval of exposure limits the possible moments at any mass

E-516 · [Plan](PLAN.md) · [Run](RUN-001.md) · [Algebra](check.py) · [Review](review.md)

**For a suitable finite exposure law, four readings give an implication every single regular matter-era square must satisfy at every positive frequency.** At the thresholds below we can include every phase wrap in one proof. Define the [three raw differences](../R554/NOTES.md) $d_0,d_1,d_2$. The ideal implication is

$$\boxed{\quad 2d_1\le d_0\quad\Longrightarrow\quad 4d_2\le3d_1.\quad}$$

A record with $d_0-2d_1>0$ **and** $4d_2-3d_1>0$ defeats a one-frequency explanation. The two contrasts must retain their signs within the error set. [R560](../R560/NOTES.md) shows that the two strict signs can coexist for regular modes. This study concerns that calibrated oscillator family, with no limit on its frequency or amplitude in the algebra.

## BD1 · Shaped exposure in a common proper-time frame

Use one homogeneous matter clock in the [R554](../R554/NOTES.md) regular model at EUREKA aee944a with positive square response, constant zero and $H=2/(3t)$. Take centers $jT$ with j from 1 to 4, calibrated $T>0$ and common known origin. The relative coordinate is $r=t/(jT)$ and $p=\omega T>0$. Choose $0<h<1$ and

$$Z_h=2h(1+h^2/3),\qquad dw(r)=r^2\,dr/Z_h,\quad 1-h\le r\le1+h.$$

The corresponding normalized kernel in t is $r^2/(jT Z_h)$ on the gate and zero elsewhere. Its units are inverse time. The nominal center is the midpoint of the support. The density gives a later centroid. This is feasible as an ideal positive timing prescription, conditional on known epochs and access to the calibrated record. For $h\ge1/7$ successive supports can touch or overlap. Deterministic correlated errors require a compatible joint bound. The profile precisely cancels the $r^{-2}$ envelope of the squared regular mode. Consequently a single mass with any $A\ge0$ yields

$$d_i=\frac{A}{Z_h p}\int_I z(x)^{2+i}dx,\qquad z(x)=\sin^2x,\qquad I=[p(1-h),p(1+h)].$$

This follows by substituting $x=pr$ in [R555](../R555/NOTES.md). Each d has dimensionless reading units. The same relation for any interval follows from a relative $r^2$ gate on that interval with the appropriate normalization. For a finite measure with several modes, sum these contributions before forming any ratios. The claim needs a single regular mode and a calibrated linear response to its square. The connection with STO is conditional on the [N12 clock convention](../R546/NOTES.md).

## BD2 · A signed area controls the upper edge

The test starts with $f(x)=z(x)^2(z(x)-1/2)$. It is even and π-periodic. On $[-\pi/4,\pi/4]$ its sign is nonpositive, including the node at zero. From $\pi/4$ to $3\pi/4$ the sign is nonnegative. One primitive is

$$F(x)=\frac x8-\frac7{64}\sin 2x+\frac1{32}\sin4x-\frac1{192}\sin6x.$$

Each extra period increases F by $\pi/8$. The integral from the beginning of a complete negative lobe through the ascending $z=3/4$ crossing is

$$F(\pi/3)-F(-\pi/4)=\frac{7\pi}{96}-\frac5{48}-\frac{9\sqrt3}{128}>\frac1{400}.$$

The strict bound uses $\pi>157/50$ and $\sqrt3<26/15$. This endpoint was selected during design. We make no claim that its value is optimal.

## BD3 · Why no distant alias escapes

Suppose a closed positive-length interval contains a point $x_0$ where $z(x_0)\ge3/4$. Translate by a whole number of periods so $x_0\in[\pi/3,2\pi/3]$. Split the integral at that point. On its left the integral is strictly positive for every nonzero length:

- Up to the previous sign change at $\pi/4$, the integrand is positive in the interior.
- Extending across the negative lobe, the smallest value after entering that lobe occurs at $-\pi/4$. It is at least the displayed strict margin.
- For earlier starts outside that lobe, moving the start toward the right through a positive portion only decreases the integral. The other local minima occur at $-\pi/4-k\pi$ for positive integers k, each adding $k\pi/8$ to the first minimum.

By reflection $x\mapsto\pi-x$ the same conclusion holds on the right. One of the two sides can have zero length. At least one contributes strictly positively. This proves $\int_I f>0$ for every such interval, however many full periods the dimensionless phase traverses. The number $1/400$ bounds the full lobe comparison. Intervals shrinking around $x_0$ can have arbitrarily small positive integral.

## BD4 · A division-free decision

When A is positive, $2d_1\le d_0$ is precisely $\int_I f\le0$. Thus z stays strictly below 3/4 on the whole compact interval. Integrate $z^3(4z-3)$ to obtain $4d_2-3d_1\le0$. The conclusion also holds at A zero. For positive exposure and positive p, isolated sampling nodes cannot make the full gate dark. Point gates at h zero satisfy the same implication by direct substitution $d_i=A z^{2+i}$, including all nodes. The converse fails as an exclusion criterion. Many incompatible records can miss this sufficient test. Positive regular mixtures with equal mass or coincident phase at the appropriate gates remain potential explanations.

For the phase-independent time offset in the readout, the two weights are particularly simple. On the dimensionless clock readings they are

$$
d_0-2d_1=(-7y_1+16y_2-9y_3)/8,\qquad
4d_2-3d_1=(11y_1-40y_2+45y_3-16y_4)/16 .
$$

Check both signs with the same four readings. Their coefficient sums vanish. They refer to a calibrated common origin in proper time even though the additively unknown clock baseline cancels.

## BD5 · A profile with two separated lobes defeats the rule

Take $p=n\pi+\pi/4$, integer $n\ge1$. Two relative times $r_L=(n\pi+\arcsin(1/4))/p$ and $r_H=(n\pi+\pi/2)/p$ lie within $1/(4n+1)$ of one. They give $z_L=1/16$, $z_H=1$. Give these times probability weights proportional to $2r_L^2/z_L^2$ and $r_H^2/z_H^2$. Both are finite and positive. The resulting single-frequency moment weights have ratio two to one. Hence $d_1/d_0=3/8$ and $d_2/d_1=43/48$. Both signs reject the single law if the exposure is falsely analyzed as the assumed connected effective uniform interval. For any prescribed positive fractional radius, choose n large enough. Strictness persists under sufficiently narrow positive lobes by continuity. Adding a sufficiently small floor of uniform weight even makes the full support connected.

The **uniform phase weighting after removal of the envelope** is essential to this particular proof. Connected support alone does not provide it. See [R561](../R561/NOTES.md) for a bounded mismatch. Arbitrary calibration drift, a different field history, signed sensitivity mixtures or an extra driver require a different test. This is an analytical exclusion rule without an observed record.
