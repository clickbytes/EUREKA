# R520 · Three raw samples can outperform drift cancellation

E-477 · 2026-12-26 · [plan](PLAN.md) · [check](check.py) · [output](results.txt) · [run](RUN-001.md) · [second review](review-2.md)

**When the common disturbance is an unknown line, projecting it away can discard measurable curvature.** At short spacing the sharp error threshold scales with the strongest response, even if the two known channel directions are nearly parallel. This limit is nonuniform as the directions approach exact parallelism. When the disturbance is unrestricted at each epoch, the [R514](../R514/NOTES.md) projection is sharp.

## R1 · Remove offsets without anchoring the center

Use [R513](../R513/NOTES.md) at EUREKA 1e06094 and the R514 draft at fea6156. Two co-located dimensionless log readings have per-channel offsets, signal response k and a common linear drift with direction b. The two hypotheses can have different offsets and slopes. At proper times −T, 0, T the signal is $U\cos^2(\omega t+\psi/2)$, with known positive U, ω and arbitrary phase. Errors are bounded by ε independently per reading under each hypothesis. Set $z=\omega T$.

Subtracting the central signal defines even and odd differences

$$e=-U\sin^2 z\cos\psi,\qquad o=-U\sin z\cos z\sin\psi.$$

For slope difference times T equal to τ, the three values before choosing the offset are $k_i e-r_i,0,k_i e+r_i$ with $r_i=k_i o-b_i\tau$. The best constant is their midrange. Twice the maximum absolute residual after this fit is the range

$$W_i=\max(2|r_i|,|k_i e|+|r_i|).$$

A common record exists iff some slope gives both ranges ≤ $W=4\epsilon$. The first factor of two is from centering, the second from allowing errors on both sides. A midpoint of the two predicted records attains the latter. The [withdrawn review](review.md) set the central residual to zero, which can double the inferred separation.

## R2–R3 · Exact interval test

Write $K=\max_i |k_i|$, $x=|b_1|$, $y=|b_2|$ and $D=|b_2 k_1-b_1 k_2|$. Require $W\ge K|e|$ and define $h_i=\min(W/2,W-|k_i e|)$. For nonzero $b_i$ the allowed slope interval has center $k_i o/b_i$ and radius $h_i/|b_i|$. Thus for $x+y>0$ the exact remaining condition is

$$D|o|\le y h_1+x h_2.$$

If one drift component vanishes, this is precisely the unadjustable channel's constraint, and the other channel can center its odd part. If both vanish the minimum W is $K\max(2|o|,|e|+|o|)$, recovering the scalar R513 result. The first review's example k = (1,1), b = (1,0) also reduces to that scalar result because the unaffected second channel already carries the full signal.

For a given phase, the minimum W is the largest of $K|e|$ and these four values for $i,j\in\{0,1\}$,

$$\frac{2[D|o|+(yi|k_1|+xj|k_2|)|e|]}{y(1+i)+x(1+j)}.$$

This follows by taking both alternatives in each minimum for h. Each candidate is a nonnegative linear combination of cos and sin on the first quadrant of phase. The maximum is continuous and each active piece is concave. Its minimum is attained at an axis or at a crossing of two nonidentical pieces. Strict separation requires ε below one quarter of this minimum. Exact parallelism with nonzero b allows the phase $\cos\psi=0$ to hide in a line. Zero k, zero U, or spacing at a multiple of π/2 also defeats uniform separation.

## R4 · A strict gap

Take $k=(1,0)$, $b=(1,1)$, $z=\pi/4$. For $c=|\cos\psi|$ and $d=|\sin\psi|$, the optimal range is

$$W_{min}(\psi)=\frac U2\max(c,d,2(c+d)/3).$$

The minimum of the maximum is $2/\sqrt5$ at the ratios 2:1 and 1:2. The outer pieces are monotone towards the crossings and the middle piece is concave. Thus the raw threshold is $U/(4\sqrt5)$ and the R514 difference-only threshold is $U/16$ because its gain is 1/2. For example ε = U/12 is below the raw threshold and above the projected one. The second sensor measures only the common drift. Its record restricts the allowed slope while leaving the first channel's curvature available.

## R5 · Short-spacing cost

For fixed $G=D/(x+y)>0$, define $A=KU\sin^2 z$ and $B=2GU|\sin z\cos z|$. Then $W_{min}\ge\max(Ac,Bd)$, hence the all-phase minimum lies between $AB/\sqrt{A^2+B^2}$ and A for nonzero A,B. The upper bound uses d = 0. As z tends to zero at fixed k,b the ratio of these bounds tends to one. Thus the threshold is asymptotic to $KU z^2/4$, with the pure even phase asymptotically attaining it. This argument requires $K|\tan z|/(2G)$ small. It cannot be extrapolated to G = 0. Reversing all signs of either vector preserves the test, and scaling b by any nonzero factor only changes the fitted slope.

This is an exact deterministic statement under specified response and drift assumptions, not an instrument forecast. Reproduce with `python -B experiments/R520/check.py`.
