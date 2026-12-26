# R596 · Independent challenge to the signed profile and dated clock table

26 December 2026 · reviewer modulus77 · [frozen questions 1 and 4](PLAN.md) · [D6-01](D6-01.md) · [D5-04](D5-04.md). I drafted the separate neutron-splitting target. I did not draft these two readers. The review uses primary PDF text, rendered source rows and exact arithmetic on the displayed values. I did not recover unprinted clock trajectories, re-estimate the methanol spectrum, or infer a simultaneous confidence support. All table choices and rival laws are retrospective. Derived challenge examples below are additional calculation checks awaiting their own challenge if separately promoted.

## D6-01 · Order, sign and price

I retained the chronology 1, 2, 3, 4, using the product of drops 13 and 24 upstairs and the product 14 and 23 downstairs. Expanding one reader pair gives
$$
(a+bX_i)(c+dX_j)-(a+bX_j)(c+dX_i)=(bc-ad)(X_i-X_j).
$$
Hence for each reader both products have multiplier $(bc-ad)^2/\prod_i(c+dX_i)$. A decreasing reader does not warrant reordering the gates. Sorting just one channel generally changes which phase pairs enter the product. A common shift of X is harmless in the abstract projective check but may violate its independently calibrated positive branch. In the proton channel $P=m_p/m_e$, subtraction of the leading electron response gives $f_p-1$ and the derivative of the share gives $f_p(1-f_p)$ in log-X units. All readers and contrasts here are dimensionless. The signed difference identity has no postulated law of radial evolution.

**Rival replay.** For $X=(1,2,3,4)$ the initial proton sequence gives $(N,D)=(1/6,1/8)$, while the unit quadratic optical-style rival $Q'=(2,4,8,14)$ gives $(60,48)$. This is an algebraic matter witness with arbitrary coefficients. Its contrast is $8-15/2=1/2$. For the second, proton-only curvature at $1/16$, I get $(2,49/32,17/12,89/64)$ with ordered cross ratio $168/143$ distinct from $4/3$. Its last slope is $-1/256$ per X. Both the positive-mass and declining-response requirements survive the endpoint challenge.

I independently enumerated the 256 vertices using exact fractions. For the first $P,Q'$ witness only, put **the same numerical half-width E around each of the eight readings, with independent directions**, in the dimensionless printed level coordinates of D6-01 L9. Repeating the check after changing units without transforming E would price a different support.

| E | Minimum J | Maximum J |
|---:|---:|---:|
| $1/256$ | $21607/98304$ | $25805/32768$ |
| $1/128$ | $-435/8192$ | $26599/24576$ |

Masks for the minima are $(-,+,-,+,-,+,-,+)$ in P then $Q'$ order. Reversing all eight signs gives each listed maximum. The smallest initial level spacing in P is $1/12$, well above $2/128$. Every ratio denominator and every signed comparison remains resolved throughout both boxes. A zero J in the wider box therefore survives **without a tie**. It follows by continuity along a segment between the opposite corners. Exact vertex results use the following independent replay pattern with rational inputs.

~~~python
from fractions import Fraction as R
from itertools import product

p = [1 + R(1, j) for j in (1, 2, 3, 4)]
rival = [2, 4, 8, 14]

def drops(levels):
    a, b, c, d = levels
    return (a-c)*(b-d), (a-d)*(b-c)

for E in (R(1, 256), R(1, 128)):
    residuals = []
    for signs in product((-1, 1), repeat=8):
        levels = [v + E*s for v, s in zip(p + rival, signs)]
        n, d = drops(levels[:4])
        m, l = drops(levels[4:])
        residuals.append(n*l - d*m)
    print(E, min(residuals), max(residuals))
~~~

Every original ordinate enters at most linearly, so the two extreme signs are exact for those rectangular supports. If a single reference creates multiple errors it must enter each row through the same nuisance. The 256 corners then bound the true range externally when the marginal box covers that nuisance, and a box intersection alone may be spurious. For example Y shifted by the same constant in all four entries contributes zero to every signed pair drop. Independent row corners would incorrectly charge it. Flipping the common sign of one reader leaves J unchanged. Multiplying one reader by g changes J by $g^2$, which prices the same support only if its uncertainty scale moves with it. A constant channel or unresolved pole requires the separate rank checks stated by the drafter.

**Exposure attack.** Matching the same time mask is necessary for the direct point comparison in the absence of an independent transfer. It is not sufficient for nonlinear static ratios. Take $P=1+1/X,\ Q=1+X$ with the first live gate equally weighting $X=1/2,3/2$, the other three gates at 2, 3 and 4. Both channels have identical weights. The first means are $7/3$ and 2. Hence $N(P)=1/4,\ D(P)=13/72$ on the averaged levels, while $N(Q)=4,\ D(Q)=3$. I obtain $18/13$ versus $4/3$ and $J=1/36$ despite valid instantaneous affine carriers. The result requires a shared effective driver per level for both nonlinear readers or an explicit bound on within-gate transfer. Using the common epoch alone would falsely reject a permitted source. An equally strong rival is the common relabeling $X\to X^2$ on the positive branch followed by the inverse square-root in both readers. Every printed level survives but the material functions need no longer be linear fractional in the new physical coordinate.

**Source check.** [Bagdonaite et al., Eq. 1, Table I and concluding regression](https://arxiv.org/pdf/1311.3438#page=3) define the mass order $m_p/m_e$. I verified the −32.8 line sensitivity and the distinction between the 17 records of ten lines in one absorber, the basic $(1.5\pm1.5)10^{-7}$ result and the multivariable $(-1.0\pm0.8_{\rm stat}\pm1.0_{\rm sys})10^{-7}$. The authors treat a frequency-dependent source-position effect as a systematic scale. Those dates and line sensitivities cannot supply four paired independent P and Q epochs from this summary. One source comparison against the lab yields a fractional change under the adopted line mapping. It does not calibrate the profile reader of the second material.

**Decision.** Pass the signed invariant and its box rejection under stated level assumptions. A nonlinear transfer price or the shared effective level premise is indispensable. No inference of a proton fraction, independently resolved driver or spatial law from the cited absorber.

## D5-04 · Independent table and support challenge

I checked [Nemitz et al., version 1, p. 9 Eqs. 17–18, p. 10 Table 3, pp. 10–11 §2.11](https://arxiv.org/pdf/2008.00723v1#page=10). I inspected the rendered table and equation, since plain-text extraction drops some superscripts. The last two columns give $y({\rm Sr/SI}),u({\rm Sr/SI})$. The local random transfer is the column headed $u^{\rm Sr}_{a/{\rm lab}}$. Multiplication by $10^3$ converts all three from $10^{-15}$ to $10^{-18}$. The four displayed values, periods, duties and errors agree with the source. All four entries carry the comparator correction annotation in the d column and all report two hydrogen masers for the ensemble. The article describes thirteen Sr evaluations paired across the ensemble of eight Cs fountains, yielding 63 values. That count is not the number of independent Sr time levels. Eq. 17 uses the 2017 value ending in 229 873.0 Hz. The SI realization gives a dimensionless frequency ratio after division by the 9 192 631 770 Hz reference. At the printed fractional deviations, the sign of a negative table entry is a below-reference frequency, not a negative transition.

**Common versus independent terms.** Eq. 18 enters its Sr-side bracket with an overall negative sign. Each same-epoch pairing in the prescribed estimate shares that contribution. If the total pairing weights are one, its coefficient is −1 regardless of how many fountains are compared. The paper treats its local A transfer as independent over measurements and the local B part as fully correlated. Fully correlated errors with unequal standard deviations have different coefficients, so a row subtraction does not necessarily eliminate them. One-sided movement of the two Sr estimates in L8 can be implemented by the opposite signed shifts of their flywheel nuisance. An estimated random standard uncertainty neither declares a Cartesian admissible set nor certifies the actual measured row moved. The half-width choice is a removal test only.

**Exact recomputation.** Chronological center rows minus no extra correction give $(510,586,279,-224)$. The signed pair product calculation gives $(187110,225338)$, $N-D=-38228$, and $N/D=93555/112669$. Do not form $1+10^{-18}y$ in ordinary binary double and subtract nearly equal ratios. Exact integers in the shifted fractional chart avoid a gratuitous rank loss. The cost of the nearest-centering scale is only half of one table unit per central entry with nearest rounding. It cannot change the measured order by itself.

I enumerated every pair's absolute difference divided by the sum of its two support widths for each of the two declared stress boxes.

| Pair | Total marginal price | Local A only |
|---|---:|---:|
| ab | 76/1039 | 4/33 |
| ac | 231/928 | 231/611 |
| ad | 734/945 | 734/603 |
| bc | 307/949 | 307/562 |
| bd | 135/161 | 405/277 |
| cd | 503/855 | 503/538 |

This certifies the three distinct target events in L7 rather than treating a tie and a pole as the same event. When b meets c at their earliest total-budget contact, a and d remain at their centers and N is nonzero. Even D requires only one vanished factor. At the unit marginal support $a,b,c,d\in[56,212]$ jointly is possible. There the polynomial may vanish by rank loss. Crossing zero in a numerator is possible without losing the calibration sign. For the independent local support I recover an allowed correction $(-140,0,+111,0)$ with squared length $(140/338)^2+(111/273)^2$ and norm about 0.58041 in that illustrative scaling. This gives $N=-16200,\ D=116424,\ \mathcal C=-75/539$. A **single** common offset or fixed gain cannot give this reversal. A fitted gain at each epoch can.

**Signed trend rival.** The date midpoints relative to MJD 57539 are exactly $(-50,-35/2,15,45)$ days under the midpoint assumption. For the declared reader $y^*=y-\gamma T$, $b^*-c^*=307+(65/2)\gamma$. I obtain $(-16240,62658)$ as the product pair for $\gamma=-4$ in table units per day. For $\gamma=-614/65$ the levels are $(490,5469,5469,2614)/13$ in table units and the pole is real in this algebraic support. The maximum absolute shifts $30700/65,10745/65,9210/65,27630/65$ fit within the four printed marginal allowances. A linear transfer fitted to the same four outputs consumes at least the two offset and slope directions under a full-rank affine model. Varying centroids or the applied correction history changes this example. I did not charge this rival on top of the local-only example.

**Reader test.** Multiplying the crossed signed drops of the positive recoil reader by the four $(1+x_i)^2$ factors leaves the stated shape factor. Subtracting its two products gives $(x_a-x_b)(x_d-x_c)$. Reciprocal x pairs collide. The derivative of $x/(1+x)^2$ is $(1-x)/(1+x)^3$, confirming zero sensitivity at matched masses. Sr/Cs may have the leading inverse-electron mass dependence only with fixed caesium magnetic and electronic correction readers. Recoil in the hydrogen point example cannot stand in for caesium. The archived TAI d and a second uncertainty column do not supply a second species recording. For a nominally matched second observed ratio take the actual two response masks, flight and gravity corrections, PFS dependencies and the common transfer support before using a four-level null. The shared-gate counterexample for D6-01 applies here as well.

**Decision.** Pass for chronology, dimensions, offset and gain signs, arithmetic, singular masks and the support-limited decision. The chart values supply no held proof of four distinct field levels at the quoted costs, no second composition profile and no STO-specific gain. The accepted scope of this technical check leaves historical alias reviews and the author's scientific decision separate.
