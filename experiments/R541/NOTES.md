# R541 · Detecting drift and identifying a frequency require different precision

E-498 · [plan](PLAN.md) · [run](RUN-001.md) · [checker](check.py) · [review](review.md)

**For the illustrative R513 endpoint masses, the worst-phase five-reading separation threshold is about $5.54\times10^{-31}$ per dimensionless clock reading.** This is an analytical comparison with a competing oscillator of arbitrary amplitude. It is not a forecast for any instrument. The model omits cosmological damping and medium evolution over the record.

## AL1 · What is being distinguished?

Take the R539 equal rectangular exposures at five centers $jT$ for $j=-2,-1,0,1,2$ in common proper time. Under the true hypothesis let

$$y_j=A+X\cos(j\theta)+Y\sin(j\theta),\qquad \theta=2\omega T,\quad X^2+Y^2=V^2,$$
$$V=\frac{U}{2}|\operatorname{sinc}(\omega\delta)|,\qquad c=\cos\theta,\quad s=\sin\theta.$$

U is a fixed positive amplitude in the original cosine-squared law. A sign reversal of the gate transfer can be absorbed in phase. The alternative has a specified frequency $\nu$, $d=\cos(2\nu T)$, free nonnegative amplitude and arbitrary phase. Each hypothesis has its own arbitrary constant and per-reading absolute error $\epsilon$. All readings are dimensionless, other sensitivities fixed. Take $|c|,|d|<1$, $c\ne d$, $V>0$ and nonzero alternative gate transfer. The alternative is then precisely a linear subspace as in [R540](../R540/NOTES.md) at decb1b3.

## AL2 · Two independent residuals

Define the half-sum $a_j=(y_j+y_{-j})/2$ and half-difference $b_j=(y_j-y_{-j})/2$. Apply the following linear map F to the record,

$$E=a_2-y_0-2(1+d)(a_1-y_0),\qquad O=b_2-2d b_1.$$

Here $y_0$ is the center sample. By the double-angle identities,

$$F y=(E,O)=D(X,Y)^T,\qquad D=2(c-d)\operatorname{diag}(c-1,s).$$

The map has rank two because the outer samples enter with opposite symmetries. Its kernel is the entire three-dimensional alternative space.

## AL3 · Exact worst phase

Let $\rho$ be the maximum Euclidean length of $D^{-1}Fe$ over $|e_j|\le1$. The maximum occurs at one of the 32 sign corners, since each point is a convex combination of those corners and the norm is convex. The two error boxes can intersect for some phase precisely when the radius-V circle meets $2\epsilon D^{-1}F[-1,1]^5$. This image is convex and contains zero. A segment to a farthest point supplies every smaller radius. Thus separation for **every** phase holds exactly for

$$\epsilon<\epsilon_*=\frac{V}{2\rho}.$$

At equality, split the realizing difference equally with opposite signs between the two errors. The factor two would disappear for testing one fixed noiseless record against a noisy alternative. No random error law or phase sampling enters this calculation.

## AL4 · Closed short-spacing result

For $0\le c,d<1$, $|s|\ge1-c$. A unit error pair satisfies $|a_j|+|b_j|\le1$. The outer pair contributes at most one to $|E|+|O|$, the inner pair at most $2(1+d)$, and the center at most $1+2d$. Hence the sum is at most $4(1+d)$, attained entirely in E by $(1,-1,1,-1,1)$. The even direction also has the larger inverse multiplier. Consequently

$$\boxed{\epsilon_*=\frac{V(1-c)|c-d|}{4(1+d)}
=\frac{U|\operatorname{sinc}(\omega\delta)|\sin^2(\omega T)}4\frac{|c-d|}{1+d}}.$$

At small spacing the last factor is asymptotic to $|\omega^2-\nu^2|T^2$ for distinct fixed frequencies. At fixed U the threshold scales as $T^4$ for point readings. Without a positive lower bound on U the uniform tolerance is zero. Equal cosines with both transfers nonzero are exact aliases. A silent true gate, or a repeated or alternating true sequence at a hiding phase, admits a constant competitor. A zero alternative transfer or $d=1$ allows only a constant competitor, and $d=-1$ with nonzero transfer allows any two parity levels. For those reduced alternatives one must use the corresponding range tests of R540, not the invertible-D expression.

## AL5 · Scale comparison

Use the [R513 constants](../R513/check.py) at 1e06094, $2\omega^2 U=N=7.63309\times10^{-23}$ yr$^{-2}$, $T=10$ years, $\omega=m/\hbar$ with proper time converted to years. The true field saturates the illustrative normalization. The alternative has no such constraint. A point reading is the zero-duration limit.

| True mass in eV | Competing mass in eV | R513 three points vs constant | Five points vs oscillator | Five ten-year gates vs oscillator |
|---|---|---:|---:|---:|
| $7.4\times10^{-30}$ | $5.08\times10^{-29}$ | $9.54\times10^{-22}$ | $5.54\times10^{-31}$ | $5.54\times10^{-31}$ |
| $5.08\times10^{-29}$ | $7.4\times10^{-30}$ | $9.54\times10^{-22}$ | $5.54\times10^{-31}$ | $5.54\times10^{-31}$ |

The center spans are respectively 20 and 40 years. For point readings the threshold ratio to R513 is about $5.81\times10^{-10}$. This comparison changes the scientific question as well as the span. It does not imply a penalty from taking more readings. The ten-year gate correction is smaller than the displayed rounding. The [full output](results.txt) retains it. No archive supplies independent errors guaranteed at these scales or the assumed field amplitude.
