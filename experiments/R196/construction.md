# R196/F03 · Sharp bias from two bands

Under the [frozen model](PLAN.md) use the proper-time average $\langle f\rangle=T^{-1}\int_0^T f\,d\tau$. Let $m=\langle\lambda\rangle$ and $\Delta=\langle\lambda x\rangle/m-\langle x\rangle$. Pointwise the common multiplier cancels. In the integral it assigns a new weight to each instant.

If $a=b$ or $l=u$, every history has zero bias. Otherwise the centered multiplier has equal positive and negative integrals. Subtracting $a$ from $x$ and bounding $0\le x-a\le b-a$ gives

$$
m|\Delta|=|\langle(\lambda-m)(x-a)\rangle|
\le(b-a)\langle(\lambda-m)_+\rangle .
$$

On $[l,u]$ the positive part lies below the chord joining its endpoint values. Thus

$$
(\lambda-m)_+\le\frac{(u-m)(\lambda-l)}{u-l},
\qquad
\frac{|\Delta|}{b-a}\le\frac{(u-m)(m-l)}{m(u-l)}.
$$

The exact gap between the last expression and its maximum is

$$
\frac{\sqrt u-\sqrt l}{\sqrt u+\sqrt l}
-\frac{(u-m)(m-l)}{m(u-l)}
=\frac{(m-\sqrt{ul})^2}{m(u-l)}.
$$

Hence the sharp absolute bias is $(b-a)(\sqrt u-\sqrt l)/(\sqrt u+\sqrt l)$. Equality forces $m=\sqrt{ul}$ strictly inside the band. The chord then touches only at $l,u$, forcing a two-valued multiplier almost everywhere. Its high fraction is $\sqrt l/(\sqrt l+\sqrt u)$. Positive equality requires $x=b$ on the high part and $x=a$ on the low part. Negative equality exchanges those assignments. The two segments may be placed in either order. Isolated jump values have zero weight.

## Controls and what extra records distinguish

For $[a,b]=[1/2,3/2]$ and $[l,u]=[1,4]$, the high fraction $1/3$ gives biases $\pm1/3$. For a different test, use $\lambda=4$ on the first fifth and $1$ afterward. Assign $x=3/2$ then $1/2$, or interchange the two values. Both intervals have the same integrated multiplier. Thus even the full three normalized counts are identical, equal to $T(8/5,8/5,2)$. The ordinary means are $7/10$ and $13/10$, giving biases $3/10$ and $-3/10$. Knowing the multiplier history and duration alone cannot distinguish the two assignments. Time-resolved synchronized readings would supply the missing association.

If $u/l=1+\epsilon$ the sharp fraction of the state span is $\epsilon/(\sqrt{1+\epsilon}+1)^2$, approaching zero with slope $1/4$. The allowable error therefore depends on the state span as well as a quantitative multiplier bound.
