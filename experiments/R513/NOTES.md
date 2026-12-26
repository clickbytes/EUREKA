# R513 · The price of unknown clock drift

E-470 · 2026-12-26 · [plan](PLAN.md) · [checks](check.py) · [output](results.txt) · [review](review.md) · [run](RUN-001.md)

**At short spacings an unknown linear trend changes the required precision from quadratic to cubic in the spacing.** This is a worst-phase result for equally spaced instantaneous readings with bounded errors. It concerns a fixed, nonzero amplitude in the harmonic limit of [R511](../R511/NOTES.md) and [R512](../R512/NOTES.md) at EUREKA 81a66e6. It is not a forecast for any instrument.

## K1–K3 · Three readings with a free constant

Take the dimensionless signal $U\cos^2(\omega t+\psi/2)$ with known U > 0 and ω > 0, arbitrary phase ψ, spacing T in proper time and $z=\omega T$. Each hypothesis allows its own constant and errors bounded by ε at each reading. The competing hypothesis has no oscillation. The distance in maximum norm to a constant is half the range, attained at the midrange. The two closed error sets intersect exactly when the distance is at most 2ε, by taking the midpoint. This factor of two matters.

After subtracting U/2 the samples are U/2 times projections of three unit-circle points at angles −2z, 0, 2z. Minimizing the projected range gives the shortest altitude of their triangle. Indeed, while the extreme pair is fixed the positive width is a sinusoid with negative second derivative, so the minimum occurs where two projections tie. Twice the area is $4\sin^2 z\,|\sin 2z|$ and the longest side is $2\max(|\sin z|,|\sin 2z|)$. Repeated points give zero minimum width directly.

Uniform separation for every phase is equivalent to

$$\epsilon < \epsilon_3=\frac U4\sin^2 z\min(1,2|\cos z|).$$

Equality allows overlap. With $x=|\cos z|$, maximize $(1-x^2)\min(1,2x)$ at x = 1/2 by differentiation. The largest threshold is 3U/16. Zero amplitude or any multiple of π/2 for z gives no guarantee.

## K5 · A free linear trend on both sides

Three readings can now be hidden by choosing a phase with zero central second difference. For four readings at times −3T/2, −T/2, T/2, 3T/2 let the adjacent second differences be $q_1=s+t$ and $q_2=s-t$. Angle addition gives

$$|s|=a|\cos\psi|,\quad |t|=b|\sin\psi|,\quad a=2U\sin^2 z|\cos z|,\quad b=2U|\sin z|^3.$$

Any residual after subtracting a line has the same second differences. Its maximum magnitude L therefore obeys

$$L\ge\max\left(\frac{|s|+|t|}{4},\frac{|s|}{2}+\frac{|t|}{6}\right).$$

The first bound uses $q_1,q_2$ with absolute coefficient sum 4. The second uses $2q_1+q_2,q_1+2q_2$ with absolute coefficient sum 6. Set $m=\min(a/2,b/4)$, $c=|\cos\psi|$ and $d=|\sin\psi|$. The bound is at least $m\max(c/2+d,c+2d/3)\ge m$. Square the first expression for $d\ge3c/2$ and the second otherwise, using $c^2+d^2=1$.

The lower bound is attained. For t = 0 choose residuals $(s,-s,-s,s)/2$. For s = 0 choose $(t,-t,t,-t)/4$. Subtracting these residuals leaves zero second differences, hence a line. The better of the two phases gives m, including the alias cases. Dividing by two for the two error budgets gives the exact threshold

$$\epsilon < \epsilon_4=\frac U4\sin^2 z\min(2|\cos z|,|\sin z|).$$

It peaks at $|\tan z|=2$ with value $2U/(5\sqrt5)$ by maximizing each branch. The hypotheses permit different trend estimates. A known trend that can be removed leads to a different question.

## K4 · Reference scales and limits

Use the illustrative energy normalization $2\omega^2 U=N$ of R511, with T = 10 years. The time spans differ. Every number is a dimensionless absolute error per calibrated reading.

| Mass in eV | Three readings, unknown offset, 20 yr | Four readings, unknown offset and slope, 30 yr |
|---|---:|---:|
| 7.4 × 10⁻³⁰ | 9.54 × 10⁻²² | 3.39 × 10⁻²⁷ |
| 5.08 × 10⁻²⁹ | 9.54 × 10⁻²² | 2.32 × 10⁻²⁶ |

For small z the thresholds approach $NT^2/8$ and $N\omega T^3/8$ to leading order. The ratio is $|\sin z|$ on the small-spacing branches. An upper bound on the share supplies no positive minimum amplitude. If arbitrarily small amplitudes are allowed, no positive error tolerance suffices uniformly. Cosmic damping, changing frequency, finite exposures and measured noise require separate analysis. No novelty or observation claim.

Reproduce with `python -B experiments/R513/check.py`.
