# R578 · A finite-width alias of the five-level clock test

E-535 · [Plan](PLAN.md) · [Run record](RUN-001.md) · [Exact controls](check.py) · [Output](results.txt) · [Independent review](review.md)

**One affine proper-time trend can generate an apparent five-row alternation when the instrument takes a log after averaging a positive ratio and the widths change from row to row.** A common translated shape or an explicit bound on each comparator image recovers the conditional test. Known centroids suffice in the arithmetic branch.

## BW1 · The proper-time reference seen by the clock

Use [R569](../R569/NOTES.md), [R570](../R570/NOTES.md) and [R573](../R573/NOTES.md) as of EUREKA 6000246. The conditional square convention comes from [R546](../R546/NOTES.md) with STO 27f8d868ed16cc121bd908dd641cb5859611d6a4. Take five ordered, strictly disjoint proper-time supports with nonnegative normalized measures, common epoch, centroids $t_j$ and relative displacements $u=t-t_j$. Let the calibrated reading and the reference $L(t)=a+s t$ be dimensionless. The slope has units of inverse proper time. An arithmetic average sends L to $a+s t_j$. For one fixed nonzero signed calibration $\kappa$ in reading units the positive-scale law instead gives

$$
T_j[L]=\kappa\ln\langle e^{L/\kappa}\rangle_j=a+s t_j+c_j(s),\qquad
c_j(s)=\kappa\ln\langle e^{s u/\kappa}\rangle_j.
$$

Both signs preserve order and constant addition. At fixed s the center schedule alone gives a common affine comparator of slope s exactly when all $c_j$ coincide. Allowing a different apparent slope requires the correction sequence to be affine in the centers. Equal translated relative profiles guarantee a common offset for every slope. For compact supports equality of offsets through an open interval of slopes also implies equality of the profiles by analyticity of the moment functions and polynomial approximation on the common containing interval.

## BW2 · Ordered finite windows with identical centroids under two schedules

Fix $s\ne0$ and use a uniform exposure on $[-h,h]$ relative to each center. Its offset is

$$
c(h)=\kappa\ln[\sinh(sh/\kappa)/(sh/\kappa)].
$$

Set $h=|\kappa/s|\ln2$. Compare two strictly positive half-widths h and $2h$ at each center, with adjacent center gaps greater than $4h$. Both have the same specified centroid in every row. The wider-to-narrower ratio of moment factors is $\cosh(\ln2)=5/4$. For positive $\kappa$ assign wide, narrow, wide, narrow, wide. For negative $\kappa$ reverse the widths. Relative to the single line $L(t)+[c(h)+c(2h)]/2$ evaluated **at the centroids**, the five residuals have signs $+,-,+,-,+$ and common magnitude $|\kappa|\ln(5/4)/2$. For any fixed strictly separated five-center schedule the example fits by taking sufficiently large $|s|$, or one can use any two smaller distinct widths at nonzero slope for a weaker strict margin since $\sinh(z)/z$ increases for $z>0$.

This is an affine input with a dark field. Each true gate applied to L gives precisely the reported level. A test using the true line images accepts that line. The error arises when centroids replace the actual transfer. With a fixed sign of $\kappa$ the discrepancy from the unshifted line has a single weak sign by Jensen. The free intercept in the shifted witness is necessary for this construction. A genuinely common translated shape cannot produce the alternating alias at any slope.

## BW3 · Independent apparatus uncertainty

Suppose all possible supports are inside the original ordered phase-safe windows. A reference image error can be charged separately from level error by [R573](../R573/NOTES.md). If an actual centroid differs from its nominal value by at most $\tau_j$ and all displacements about the **actual** centroid satisfy $|u|\le h_j$, the price relative to the nominal center line is bounded by

$$
B_j=|s|\tau_j+\frac{s^2h_j^2}{2|\kappa|}.
$$

Indeed convexity bounds $\langle e^{s u/\kappa}\rangle$ above by the average of its two endpoint values since the mean displacement vanishes. Its lower bound is one. The second derivative of $\ln\cosh z$ is at most one with zero first derivative at zero. This proves the bound at either sign. Because every shape offset has the same sign, for one known $\kappa$ a shared free intercept can center the range of shape offsets at half the maximum bound, halving that part of the worst-case price. For arithmetic log levels only the first term is needed.

Alternatively start with a known translated shape and perturb its relative weights by a normalized density factor in $[1-\rho,1+\rho]$ with $0\le\rho<1$. The shape cost relative to that reference is bounded by $-|\kappa|\ln(1-\rho)$, uniformly in s. Use a separate translation charge for any independent shift of the profile origin. A direct coupling to a nominal kernel with all paired times within $\tau$ instead gives the total $|s|\tau$. Use the tightest applicable estimate, charging a single physical uncertainty only once.

A reported reading needs a strict signed margin larger than the rival error plus its comparator-image cost. For predicted separation, the total costs of both hypotheses must be below the ideal margin. In [R570 BO4](../R570/NOTES.md) the margin exceeds $|k|A d^4/25$. After two level budgets of $|k|A d^4/100$ each, one more **combined** reference-image allowance $E=|k|A d^4/100$ still leaves strict room. This extra allowance may be spent on a single mismatched image or divided among several. All common offsets can be absorbed in one intercept when testing measured signs about a line and a common translated profile. For a prespecified physical witness the actual baseline offset must be included consistently across hypotheses.

## BW4 · A timing price for a specified witness slope

Take the unit convention and nominal pair at [R570 BO5](../R570/NOTES.md). In years of proper time, $H_*=67.4/(977.8\times10^9)$ per year, $t_c=2/(3H_*)$, $\omega t_c=1200\pi$, $\lambda=4801/2400$, $d=\omega L$, $\beta=1/(2\omega t_c)$, $2A\omega^2(1+\lambda^2 b)=6H_*^2(0.315)(0.0085)$, with b and C from BO2. Retain the designed phase and strength ratio for each separate span. The square line and the tangent for the log of a fractional shift have total slopes

$$
s_S=c_0-4kA b\beta\omega=c_0-2kA b/t_c,\qquad
s_F=c_0-\frac{2kA b}{t_c[1+A(b-Cd^4)]}.
$$

Here $c_0$ is the actual baseline drift. For the illustrative $c_0=0$ and $k=1$ the absolute fractional tangent slope is smaller than the square slope because $0<A(b-Cd^4)<A$. One proper year in the conversion below means exactly 31,557,600 seconds. The table charges E entirely to one relative translation of the line image, $\tau=E/|s_S|$, with all actual supports still inside the stipulated windows. It uses no data.

| Outer span | $|s_S|$ per year, rounded | E, rounded | Translation budget rounded down |
|---|---:|---:|---:|
| 10 yr | $6.49032\times10^{-21}$ | $1.81211\times10^{-35}$ | 88 ns |
| 40 yr | $6.49032\times10^{-21}$ | $4.63901\times10^{-33}$ | 22.5 µs |

The scale grows almost as duration to the fourth because b changes slightly with d. The [checker](check.py) brackets $\pi$ by the alternating arctangent series in Machin's identity, propagates rational endpoints through the two budgets and verifies the rounded-down translations. This calculation prices a reference-line mismatch only. A translation of a signal beyond a guaranteed support, a change in the extrapolated origin, or independent unknown clock frames requires a new phase analysis. No value here estimates actual field energy, observed slope or achieved timing.

## BW5 · What must be supplied with the rows?

The rival may choose an arbitrary affine drift. Only the chosen **comparator** slope enters the timing price. On observed rows a finite trial witness slope may be certified directly with its own image costs. For a design guarantee with unbounded baseline drift, a uniform nonzero tolerance for independent time shifts cannot follow from the tangent alone. A calibrated bound on $|c_0|$ plus the signal slope bound permits a conservative allocation. If the total slope vanishes, a normalized gate maps the constant exactly.

One sufficient instrument record consists of ordered support bounds on the same proper clock, measured centroids, a calibrated nonzero transfer and a repeatable normalized relative profile translated across all five rows. In this case even an unknown common profile supplies one shared affine offset for each trial slope, absorbed in the fitted zero. Alternatively record the individual time weights and evaluate their moments at the chosen slope with a certified error. Neither choice undoes the slope-dependent tilt of a nonconstant signal. The exclusion uses pointwise order on whole supports. Ties lose strict signs, vanishing signal gain or strength erases the designed margin, and an energy restriction can change the number of rows needed as in [R576](../R576/NOTES.md). No simulation, source measurement or calibration of an actual STO clock is inferred.
