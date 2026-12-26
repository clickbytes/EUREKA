# R571 · Every positive mixture has a local one-field fit to third order with affine drift

E-528 · [Plan](PLAN.md) · [Run record](RUN-001.md) · [Output](results.txt) · [Proof controls](check.py) · [Independent review](review.md)

For a prescribed matter-era history at late proper time, a free clock slope allows a single bounded regular mode to absorb both curvature and its derivative of a given positive mixture. An amplitude ceiling and an integral remainder give an explicit precision scale below which measurements could still discriminate. The bound controls a whole window of time and every known positive arithmetic exposure in it.

## BP1 · Eliminate calibration slope and level

Use [R566](../R566/NOTES.md) at a62e8aa, with **two** independent additive nuisance parameters in each ideal explanation. Let y be a dimensionless reading and b dimensionless, c an inverse time,

$$
y(t)=b+c(t-t_c)+\sum_i B_i f_{\omega_i}(t),\qquad f_\omega(t)=
(t_c/t)^2\frac{\sin^2(\omega t)}{2\omega^2},\qquad B_i\ge0,\quad\sum_iB_i=N.
$$

Frequencies belong to $[\omega_-,\omega_+]$ with $0<\omega_-\le\omega_+$. Proper time t is positive, expansion prescribed as $H=2/(3t)$ and all modes take the uniquely bounded branch. The coefficients B and N have inverse time squared units. In contrast to fitting an arbitrary comparator phase, the rival is locked to the same matter origin. For the affine nuisance eliminate value and slope by using the vector

$$
v(\omega)=(f_\omega''(t_c),f_\omega'''(t_c)/(2\omega_+)).
$$

With $u=\omega t_c$, $u_+=\omega_+t_c$ it equals

$$\left(
\cos 2u-\frac{2\sin 2u}u+\frac{3\sin^2u}{u^2},
-\frac{u}{u_+}\sin 2u-\frac{3\cos 2u}{u_+}+
\frac{9\sin 2u}{2u_+u}-\frac{6\sin^2 u}{u_+u^2}
\right).$$

Each entry is dimensionless. Scaling the second entry by the **fixed** $\omega_+$ is essential to preserve linearity across the mixture. The pair sits in one common signed calibration.

## BP2–BP3 · A turn near the high edge and a strength bound

Require $u_-=\omega_-t_c\ge3000$ and $u_+-u_-\ge2\pi$. Let $n=\lfloor u_+/\pi\rfloor$. Use $[(n-1)\pi,n\pi]$ in u. There is room for this subinterval because its lower endpoint exceeds $u_+-2\pi$ except that equality would also suffice. Its two endpoint vectors are exactly $(1,-3/u_+)$. The unit comparison $e=(\cos 2u,-\sin 2u)$ winds once clockwise and v has positive inner product with e at every intermediate epoch of the **frequency parameter**. Indeed over the subinterval,

$$
\|v-e\|\le\gamma=\frac{2\pi}{u_-}+
\underbrace{\frac5{u_-}+\frac{15}{2u_-^2}+\frac6{u_-^3}}_{\eta}<1/250 .
$$

The first term absorbs $1-u/u_+$, and $\eta$ is the sum of the remaining entry deviations. The correction angle from e to v is in $(-\pi/2,\pi/2)$ and takes the same value at both ends. The lift of v makes a full turn and reaches every direction. Throughout the whole original band $\|v\|\le1+\eta$ by reducing just the sine component of the leading unit circle and adding the remaining errors. On the chosen turn $\|v\|\ge1-\gamma$.

With $U=\sum_i B_i v(\omega_i)$, choose $\omega_*$ giving the direction of U, then $B_*=\|U\|/\|v(\omega_*)\|$. If U vanishes, choose the zero field. In both cases

$$0\le B_*\le N(1+\eta)/(1-\gamma)<1.006 N\quad(N>0).$$

Match the slope and value by setting $c_*=y'(t_c)-B_* f_{\omega_*}'(t_c)$ and $b_*=y(t_c)-B_* f_{\omega_*}(t_c)$. A zero total N is already an affine signal. This constructs a positive competitor of the same regular family with all four derivatives of order 0 through 3 matched. It uses a continuous band of candidate frequencies and independent free affine terms. Under a hard joint cap $N_{\max}$, apply the comparison to $N\le N_{\max}/1.006$. Using the cap on the true signal alone at full strength leaves open whether the competitor respects the same cap.

## BP4 · A fourth-order conditional upper bound

On $|t-t_c|\le L<t_c$ put $t_-=t_c-L$. The fourth derivative of $f_\omega$ is

$$
(t_c/t)^2\left[-4\omega^2\cos(2\omega t)
 +16\omega\sin(2\omega t)/t+36\cos(2\omega t)/t^2
 -48\sin(2\omega t)/(\omega t^3)+60\sin^2(\omega t)/(\omega^2t^4)\right].
$$

The sum of absolute mode weights in the difference is at most $2.006N$. It follows that one compatible one-field explanation is within the uniform distance

$$
\boxed{\mathcal E_4=
\frac{2.006 N L^4}{24}\left(\frac{t_c}{t_-}\right)^2
 \left[4\omega_+^2+\frac{16\omega_+}{t_-}+\frac{36}{t_-^2}
 +\frac{48}{\omega_-t_-^3}+\frac{60}{\omega_-^2t_-^4}\right].}
$$

The bracket has time$^{-2}$ units. Taylor with matched lower derivatives supplies $L^4/24$ including the negative-time side relative to the center. This is a conservative upper bound on the best possible error. It applies to any shared positive normalized averaging inside the span and to a common postprocessing that is 1-Lipschitz in the sup norm, including the functional of [R573](../R573/NOTES.md) on the stated log signal. At per-side closed deterministic radius $\mathcal E_4/2$ the midpoint of the two ideal measuring vectors belongs to both boxes. A predetermined measurement might be resolvable even with that budget. This is a worst-case overlap statement.

### BP4 sensitivity example under separate strength prior

Use the illustrative frequencies of [R513](../R513/check.py) and the explicitly hypothetical envelope $N=6H_*^2(0.315)(0.0085)$, with $t_c=2/(3H_*)$ as defined in [R567](../R567/NOTES.md). The true mixture is assigned N and the fitted object may use $1.006N$. Over total supports 10 and 40 proper years the respective $\mathcal E_4$ are less than $9.48\times10^{-32}$ and $2.44\times10^{-29}$. Thus $4.74\times10^{-32}$ and $1.22\times10^{-29}$ are conservative **sufficient per-side allowances for some shared observation** in this composite comparison. These durations include the entire support, whereas the [R570](../R570/NOTES.md) illustrative durations measure the span of centers with a factor $41/40$ extending each half-length to the outer support radius.

## BP5 · Why this comparison has an extra power

The broad regular band allows matching curvature and the derivative of curvature. [R566](../R566/NOTES.md) uses slope and curvature with only a constant offset. The two comparison problems permit different nuisance sets. At a fixed mass at a node, $f''=1$, while at the neighboring half-period $f''=-1+3/u^2<0$ for large u. With nonnegative gain the fixed first competitor cannot absorb the curvature of that second field even after a linear recalibration. Near a very narrow band the full-turn premise also requires its own test. If the true epoch is a free parameter, permitting the rival the same epoch only enlarges its options. A varying baseline beyond a line has separate effects on the curvature pair.

The formula here applies directly to the logarithm of the scale with a positive log-square response. The exponential affects the time-average transfer in R573. With a fractional square the **point** form is $\ln(1+\sum B_i f_i)$, so neither the projection identity nor the uniform Taylor constant automatically transfers. The finite-width [R570](../R570/NOTES.md) witness still has an exclusion result for a specifically tuned second readout model. All quantities are calibrated theoretical records. None calibrates an actual instrument, chooses the ground truth of STO or establishes empirical detectability.
