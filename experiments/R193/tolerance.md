# R193/F03 · Least common log tolerance

Use the [frozen model](PLAN.md) and a nonempty finite list. Write $[\alpha,\beta]$ for the band of allowed $t=\ln z$. If prescribed endpoints agree, intersect with their common log value. An empty intersection or unequal known endpoints rules out a constant for every tolerance.

At fixed $t$, put $v_j=y_j-k_jt$. The unknown common gain permits any intercept $h$. A fit exists exactly when all $[v_j-\varepsilon,v_j+\varepsilon]$ intersect. The least tolerance and an optimal intercept are

$$
\varepsilon(t)=\tfrac12(\max_j v_j-\min_j v_j),\qquad
h(t)=\tfrac12(\max_j v_j+\min_j v_j).
$$

All logs are dimensionless. Taking a reference subtracts the same residual from each $v_j$, preserving its spread. Reciprocating all those ratios negates their logs, also preserving the spread. Treating only the separate reference differences as independent intervals can lose constraints between two other channels.

## Closed finite formula

Set $\delta=2\varepsilon$. For every unequal-exponent pair order its indices so that $d_p=k_j-k_i>0$, and put $q_p=y_j-y_i$. The pair requires

$$
(q_p-\delta)/d_p\le t\le(q_p+\delta)/d_p.
$$

Equal exponents instead require $|y_j-y_i|\le\delta$. All closed intervals, including the band, intersect exactly when every lower endpoint is at most every upper endpoint. Rearrangement gives

$$
2\varepsilon_*=
\max\left\{
0,\;
\max_{k_i=k_j}|y_j-y_i|,\;
\max_p(q_p-d_p\beta),\;
\max_p(d_p\alpha-q_p),\;
\max_{p,s}\frac{d_s q_p-d_p q_s}{d_p+d_s}
\right\}.
$$

Omit empty groups. The last maximum includes both orders. At equality choose any $t$ in the intersection and use the midpoint intercept. This also covers a singleton band or a single exponent. Equivalently evaluate the residual spread at the band edges and at all pair crossings $q_p/d_p$ inside the band. Between crossings the ordering is fixed and the spread is affine.

## Exact controls

For exponents $0,1,2,3$ and readings $(1,1,9/8,11/8)$ seconds, write $J=\ln(9/8)$ and $H=\ln(11/8)$. Cubing gives $11/8<(9/8)^3<(11/8)^2$, hence $H/3<J<2H/3$. The pairs of exponents $(1,3)$ and $(0,1)$ force $\delta\ge H/3$. At $t=H/3$ the residuals are $(0,-H/3,J-2H/3,0)$ and the bound is sharp. The fitted temperature ratio lies in $[1/2,3/2]$ since $11/8<(3/2)^3$. Thus $\varepsilon_*=H/6$ and $h=-H/6$. Known unit endpoints fix $t=0$, giving $\varepsilon_*=H/2$ and $h=H/2$.

For a separate clipped-band control take exponents $0,1$ and readings $(1,2)$ seconds. Without clipping $t=\ln 2$ is exact. On $z\in[1/2,3/2]$ the edge $z=3/2$ gives the optimum $\varepsilon_*=\ln(4/3)/2$. If both exponents are zero, the same readings require $\ln 2/2$ regardless of the band.
