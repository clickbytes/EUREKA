# R527 · An almost straight line need not imply an almost quadratic coupling

E-484 · 2026-12-26 · [plan](PLAN.md) · [checks](check.py) · [output](results.txt) · [review](review.md)

**A small uniform residual controls the coupling values on a branch bounded away from zero response. It need not control the curvature, and even the value guarantee can fail near zero.** These are deterministic mathematical examples. Finite, noisy records would first need an independent argument for a uniform bound between samples.

## Y1–Y2 · A regular branch

Use one dimensionless canonical coordinate x and a continuously differentiable coupling u as in [R525](../R525/NOTES.md) at EUREKA 7a23386. On a connected interval assume

$$|u'^2-(au+b)|\le\delta,\qquad s=au+b\ge m^2>\delta\ge0.$$

Then $u'$ has fixed sign σ, with magnitude at least $\sqrt{m^2-\delta}$. Rationalizing the square root gives

$$\left|\frac{u'}{\sqrt s}-\sigma\right|\le R=\frac{\delta/m^2}{1+\sqrt{1-\delta/m^2}}.$$

For nonzero a, at an anchor $x_0$ let $v_0=\sqrt{s(x_0)}$, $v_*(x)=v_0+\sigma a(x-x_0)/2$ and $u_*=(v_*^2-b)/a$. This is an exact quadratic solution. For L = absolute distance from the anchor, integrate the derivative of $\sqrt s$ and then factor the difference of squares,

$$|\sqrt s-v_*|\le |a|RL/2,\qquad |u-u_*|\le\frac{RL}{2}\left(2v_0+|a|L+|a|RL/2\right).$$

No division by a measured velocity enters. For a = 0 and b positive above the margin, integrate directly to bound $|u-u(x_0)-\sigma\sqrt b(x-x_0)|$ by $R\sqrt b L$. At δ = 0 the bounds collapse to zero.

## Y3 · A turning point

If $u'=0$, then $|au+b|\le\delta$. For nonzero a this places the value within $\delta/|a|$ of $-b/a$. It does not locate the field coordinate or guarantee a turn. In Y5 the derivative is strictly positive even where the response becomes arbitrarily small. For a = 0 a turn requires $|b|\le\delta$. The condition refers to a field derivative, distinct from zero drift in time.

## Y4 · Curvature is unstable even on a regular branch

Take $a=4,b=0$ on [1,2] and $u_n=x^2+n^{-3}\sin(n^2 x)$ for integers n at least 4. Its derivative is positive. Its residual is bounded by $8/n+1/n^2+4/n^3$ while $4u_n\ge4(1-1/n^3)$, so a fixed positive margin works. Yet $u_n''=2-n\sin(n^2x)$ has unbounded deviation from 2. First-order accuracy cannot simply be differentiated.

## Y5 · A smooth near-plateau with a fixed approximation gap

On [−1,1] put $h=(x+\sqrt{x^2+\varepsilon^2})/2$, $w_\varepsilon=h^2$ for ε positive. Then $0<h'=h/\sqrt{x^2+\varepsilon^2}<1$ and $h(h-x)=\varepsilon^2/4$. Consequently

$$0\le4w_\varepsilon-(w_\varepsilon')^2=\varepsilon^2 h'(1+h')\le2\varepsilon^2.$$

The smooth functions converge uniformly to $w_0=(\max(0,x))^2$. For x nonnegative the difference is $(h-x)(h+x)\le2h(h-x)$. For negative x use $h\le\varepsilon/2$. Thus the uniform error is at most $\varepsilon^2/2$.

At nodes −1, −1/2, 0, 1/2 take weights −1, 3, −3, 1. This third difference kills every polynomial of degree at most two and evaluates to 1/4 on the limiting function. The absolute weights sum to eight. For **every** quadratic p,

$$\|w_\varepsilon-p\|_\infty\ge\frac1{32}-\frac{\varepsilon^2}{2}.$$

The gap persists as the squared-gradient residual tends to zero. A near-zero region is therefore a real obstruction to the inverse inference, even under smooth monotone coupling. The witnesses do not assert a physical mechanism or a measured departure from STO.

Reproduce with `python -B experiments/R527/check.py`.
