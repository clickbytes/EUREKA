# R179/F03 · Maximum mean speed at fixed first and second moments

[Plan](PLAN.md) · [R178](../R178/RUN-001.md). Write brackets for averaging with the positive probability measure $dt/T$. Put $h(X)=\sqrt{1-X^2}$. The speed is $ch(X)$, so we seek the greatest $\langle h(X)\rangle$ at fixed $r=\langle X\rangle$ and $q=\langle X^2\rangle$. Directions play no role in this scalar maximum.

## Support and degenerate cases

Here $u$ denotes the second support point labelled $t$ in the [run record](RUN-001.md). For $a=b$ or $r=a$, $X=a$ almost everywhere. Otherwise define

$$
u=\frac{q-ar}{r-a},\qquad p=\frac{r-a}{u-a}.
$$

Since $q\ge r^2$ and $q\le(a+b)r-ab$, we have $a<r\le u\le b$ and $0<p\le1$. The distribution with weights $1-p,p$ at $a,u$ has first moment $a+p(u-a)=r$ and second moment $a^2+p(u^2-a^2)=q$. When $u=1$, necessarily $b=1$ and $\langle(X-a)(1-X)\rangle=0$. Nonnegativity forces support on $\{a,1\}$, so the atom at rest is handled without differentiating at 1.

## Bound for an arbitrary profile

For $u<1$ let $P$ be the quadratic through $h(a)$ and tangent to $h$ at $u$,

$$
P(X)=h(u)+h'(u)(X-u)+
\frac{h(a)-h(u)-h'(u)(a-u)}{(a-u)^2}(X-u)^2.
$$

At any other $X\in[a,1)$, subtract $K(t-a)(t-u)^2$ from $h(t)-P(t)$, choosing $K$ so the difference also vanishes at $t=X$. The three distinct zeros include a double zero at $u$. Applying Rolle's theorem three times gives

$$
K=\frac{h'''(\xi)}{6},\qquad
h'''(\xi)=-\frac{3\xi}{(1-\xi^2)^{5/2}}<0.
$$

Thus $h(X)\le P(X)$ everywhere on the band, including $X=1$ by continuity. The inequality is strict off the contacts, even at 1 since $h'''(\xi)\le -3a$ uniformly. The same proof works for $u=b<1$. The average of $P$ depends only on the two prescribed moments and normalization, so the two-atom distribution saturates the bound against every allowed profile.

## Sharp value

Write $A=h(a)$ and $B=h(u)$. In the nonconstant lower-endpoint case $r>a$ we have $A+B>0$. Using $A^2-B^2=u^2-a^2$ gives

$$
W(q,r)=\max\langle h(X)\rangle=(1-p)A+pB
=A-\frac{q-a^2}{A+B}.
$$

The physical maximum mean speed is $cW$. With only $q$ fixed, concavity of $s\mapsto\sqrt{1-s}$ gives $\langle h\rangle\le\sqrt{1-q}$, with equality only at constant $X=\sqrt q$ because $X>0$. Thus the bound using $q$ alone is strictly too high whenever $r<\sqrt q$. At $r=a$ the maximum is simply $h(a)$, including the all-rest case $a=1$.
