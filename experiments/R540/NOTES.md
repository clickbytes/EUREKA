# R540 · Exact frequency acceptance with shared reading errors

E-497 · [plan](PLAN.md) · [run](RUN-001.md) · [checker](check.py) · [review](review.md)

The [R539](../R539/NOTES.md) interval test safely encloses all compatible frequencies. The following construction removes the extra width from treating shared errors as independent. It applies to the reported readings directly, without dividing by any measured difference.

## AK1 · Candidate model

Use the undamped clock of R511–513 at EUREKA 1e06094, the R539 development equations under 8a9276f and common rectangular gates of proper duration $\delta$ separated by $T>0$. At a candidate angular frequency $\omega>0$ put $\theta=2\omega T$, $d=\cos\theta$ and $a=1+2d$. If $\sin\theta\ne0$ and $\operatorname{sinc}(\omega\delta)\ne0$, arbitrary phase, nonnegative unrestricted amplitude and free offset give the entire subspace

$$y_j=A+B\cos(j\theta)+D\sin(j\theta).$$

Every real pair B,D can be realized by adjusting the phase and the ungated amplitude. A bounded amplitude or fixed zero would change this test. All data and errors are dimensionless calibrated log ratios, sampled from the same background without extra drivers.

Write $m=(-1,a,-a,1)$ and let M put this row on each successive block of four readings. The characteristic polynomial is $(r-1)(r^2-2dr+1)$, with three distinct roots. Thus exact data are precisely $\ker M$, by dimension or the order-three recurrence.

## AK2 · Four readings

Under a closed per-reading error budget $\epsilon$, a measured vector Y is compatible exactly when

$$|mY|\le(2+2|1+2d|)\epsilon.$$

The right side is the full range radius of a scalar linear form on the error cube, attained by signed errors. Convexity fills the interval. At $d=-1/2$ only the endpoints matter. With $Y=(0,0,0,4)$ and $\epsilon=1$ the left side is four and the radius two. R539's interval construction permits six because it forgets shared errors. All numbers may be scaled down together.

## AK3 · Five readings

Let $v_j$ be the five columns of M in the residual plane. The exact minimum allowed error is

$$e_*=\max_{i:v_i\ne0}\frac{|\det(v_i,MY)|}{\sum_j|\det(v_i,v_j)|}.$$

Indeed $MY$ must lie in the sum of segments $\sum_j[-\epsilon v_j,\epsilon v_j]$. The first and last columns already span the plane. Every nonzero direction of support fixes the sign at each segment whose projection is nonzero. A supporting edge therefore occurs only perpendicular to a column in the sense that its outward normal is perpendicular to that column. The displayed strips are exactly the corresponding pairs of half-planes. Their intersection is the polygon. At zero error the two independent normals likewise force a zero residual. Zero columns add no constraint.

For $d=0$ and $Y=(0,2,4,6,8)$, the two residuals are both four. Each row alone admits radius one. Their sum is the last reading minus the first, which needs radius four. The constant record at four attains it. This gap comes solely from reusing three measurements.

## AK4–AK5 · Repeated roots and zero transfer

At $d=1$ or zero gate transfer only constants are available. Require the total range to be at most $2\epsilon$. At $d=-1$ with nonzero transfer use that range condition separately on even and odd indices, since any two parity levels are attainable. The recurrence alone admits the additional sequence $j$ at $d=1$ and $j(-1)^j$ at $d=-1$. Neither belongs to the respective physical model. Unknown frequency is handled by retaining every candidate passing its own branch. Aliases remain. This is a deterministic fit criterion without a statistical interpretation or a clock data fit.
