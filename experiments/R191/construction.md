# R191/F03 · Exact moments after smooth joins

Use the [frozen domain](PLAN.md) and dimensionless proper time $s=\tau/T$. Averages below use $ds$. Fix $[m,M]\subseteq[\ell,u]$ containing the two endpoints. Write $y=x-\mu$, $L=\mu-m$, $R=M-\mu$. We require mean zero and second moment $V$ for $y$.

Suppose $L,R>0$ and $0<V<LR$. Use the three interpolation polynomials at $-L,0,R$,

$$
h_- = \frac{y(y-R)}{L(L+R)},\qquad
h_0 = \frac{(y+L)(R-y)}{LR},\qquad
h_+ = \frac{y(y+L)}{R(L+R)}.
$$

Each takes value one at its own node and zero at the other two. They reproduce $1,y,y^2$ by interpolation. Their required averages are

$$
(w_-,w_0,w_+)=
\left(\frac{V}{L(L+R)},1-\frac{V}{LR},\frac{V}{R(L+R)}\right).
$$

All three are positive. Choose four ramps of equal duration in the order $x_i\to m\to\mu\to M\to x_f$, using the [smooth step from R190](../R190/smooth.md). Give them a total fraction $\varepsilon$ of the window. Let $c_j$ be the average of $h_j$ over the ramps alone, normalized by their combined length. These finite numbers are independent of $\varepsilon$ by rescaling each ramp. A ramp can be constant. Although some $c_j$ can be negative, their sum is one.

Insert a dwell at each node, of duration $T(w_j-\varepsilon c_j)$ seconds. For example, take

$$
0<\varepsilon<\frac{\min_j w_j}{1+\max_j |c_j|}.
$$

The waits are positive and total $T(1-\varepsilon)$. The complete average of each $h_j$ is exactly $\varepsilon c_j+w_j-\varepsilon c_j=w_j$. Hence the two moments are exact. Both extrema are visited, and the prescribed endpoints and duration are preserved. No limit in the moments is needed.

At $V=0$ only $x\equiv\mu$ works, requiring both endpoints there. A larger containing interval is allowed. At $V=LR>0$, any continuous path visiting both edges spends positive time strictly between them, contradicting a zero average of $(y+L)(R-y)$. A zero width permits only its constant value.

## Affine comparison for F05

For a mean alone with $L,R>0$, use $(R-y)/(L+R)$ and $(y+L)/(L+R)$ with target averages $R/(L+R)$ and $L/(L+R)$. Three ramps $x_i\to m\to M\to x_f$ and the same dwell correction suffice. An edge mean forces the constant path by continuity. No variance constraint is used in this arm.
