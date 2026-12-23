# R192/F03 · Exact cubic histories

Use the [frozen domain](PLAN.md) and proper-time fraction $s=\tau/T$. Write $y=x-\mu$, $L=\mu-\ell$, $R=u-\mu$ and assume $0<V<LR$. All expectations use $ds$.

## Mixture with room for smooth joins

A two-node law on $(-d,e)$ with masses $(e,d)/(d+e)$ has mean zero, variance $de$ and third moment $de(e-d)$. Choose the two supports

$$
(-L,V/L),\qquad (-V/R,R).
$$

They give the same variance $V$ and third moments $K_-=V(V/L-L)$ and $K_+=V(R-V/R)$. For $K_-<K<K_+$ mix the first law with proportion $(K_+-K)/(K_+-K_-)$ and the second with the remaining proportion. The four ordered nodes $z_j$ satisfy

$$
-L<-V/R<V/L<R.
$$

All four mixed masses $w_j$ are strictly positive. This mixture alone does not give a continuous history.

Use five ramps of equal duration from $x_i-\mu$ through the ordered nodes to $x_f-\mu$. The [flat step](../R190/smooth.md) keeps each ramp inside the band and permits smooth joins. Their combined duration is $\varepsilon T$. Let $c_j$ be the average over the ramps alone of the cardinal polynomial

$$
h_j(y)=\prod_{i\ne j}\frac{y-z_i}{z_j-z_i}.
$$

The $c_j$ sum to one and do not depend on $\varepsilon$ by rescaling. They can be signed. Insert waits of length $T(w_j-\varepsilon c_j)$ at the respective nodes, choosing

$$
0<\varepsilon<\frac{\min_j w_j}{1+\max_j|c_j|}.
$$

All waits are positive and total $(1-\varepsilon)T$. As in [R191](../R191/construction.md), each $h_j$ now has mean $w_j$. Interpolation reproduces every polynomial of degree at most three, giving exactly the required moments and endpoints. Approaching either bound through interior values keeps the first two moments exact. At the bound only a two-node distribution works, which cannot describe a continuous nonconstant path. If $V=0$ only the compatible constant works, with $K=0$.

## Exact mirrored controls

Set $\mu=1$, $V=1/8$ and let $y$ start and finish at zero. Travel from zero to $-1/2$, then to $1/2$, then to zero at absolute slope 8 in $s$. Pause on the ascending pass, including the two turning points, with the following time fractions.

| $y$ | $-1/2$ | $-1/4$ | $1/4$ | $1/2$ |
|---|---|---|---|---|
| Dwell fraction | 7/72 | 24/72 | 8/72 | 15/72 |

The ramps traverse each half of the unit band twice, contributing one quarter of its uniform moments. Their first three contributions are $0,1/48,0$. The dwells contribute $0,5/48,1/96$. The complete continuous profile therefore has $K=1/96$. Reflection $x\mapsto2-x$ gives $K=-1/96$ without changing the mean, variance or endpoints. The calibrated cubic ratios are $Z=11/8\pm1/96$. Time reversal preserves all integrated moments and cannot interchange these two values.
