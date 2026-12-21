# R96/T03 · Feasible first, second and directional moments

## Moment feasibility and half-range split

Let $\mu\in[-1,1]$ have any probability measure, with
\[
m=\mathbb E[\mu],\qquad s=\mathbb E[\mu^2],\qquad h=\mathbb E[\mu|\mu|].
\]
The pair $(m,s)$ is feasible exactly when $-1\le m\le1$ and $m^2\le s\le1$. Necessity follows from variance and $\mu^2\le1$; sufficiency follows, for example, by mixing a point mass at $m$ with an endpoint distribution of mean $m$.

For $M=|m|$, let $a$ be the second moment on the side having the sign of $m$ and $b=s-a$ the other side. Let $u$ be the first moment magnitude on the major side and $w$ the first moment magnitude on the other. Then $u-w=M$, $u\ge a$, $w\ge b$. A subprobability measure on $[0,1]$ with first moment $u$ and second moment $a$ needs mass at least $u^2/a$ by Cauchy; the bound is attained by one atom at $a/u$. Likewise the other side needs mass at least $w^2/b$. Any remaining probability can be placed at zero. Since total mass is minimized by the smallest allowed $u$, choose
\[
u_0=\max(a,M+b),\qquad w_0=u_0-M.
\]
Thus a candidate $a\in[0,s]$ is feasible exactly when the limiting zero cases hold and $u_0^2/a+w_0^2/b\le1$.

For $M<1$, the condition is piecewise algebraic. Put
\[
t=\frac{M+s}{2},\quad a_- =\frac{(M+s)^2}{1+2M+s},\quad
a_1=\frac{s-M^2}{1+s-2M}.
\]
On $a\le t$, the mass condition is $a\ge a_-$; on $a\ge t$, it is $a\le a_1$. Therefore the feasible split interval is $[a_-,a_+]$, where
\[
a_+=\begin{cases}
\min(s,a_1),& a_1\ge t,\\
\min(s,t),& a_1<t.
\end{cases}
\]
The denominator $1+s-2M=(1-M)^2+(s-M^2)$ is positive for $M<1$. At $M=s=1$, the only source is $\mu=\operatorname{sgn}(m)$ and $h=m$.

The directional moment is $h=\operatorname{sgn}(m)(2a-s)$ for $m\ne0$. At $m=0$, take $a$ as the positive-side second moment and use $h=2a-s$. Hence the exact sharp interval is obtained from the two split endpoints: for $m\ge0$, $[2a_--s,2a_+-s]$; for $m<0$, reflect and reverse that interval. Both bounds are attained. Although the feasible distributions form a convex set and $h$ is linear in the measure, the conditional range need not have the same sign as $m$.

## At-most-three-atom extremizers and controls

For an endpoint split with $a,b>0$, set $u=u_0$, $w=u-M$, and choose $e=1$ for $m\ge0$ or $e=-1$ otherwise. Place mass $u^2/a$ at $\mu=e a/u$ and mass $w^2/b$ at $\mu=-e b/w$, and the leftover mass at zero. The first and second moments are exactly $m,s$; the $h$ moment is the selected endpoint. Since $a\le u$ and $b\le w$, both atom locations lie in $[-1,1]$. Degenerate zero-side cases reduce to one nonzero atom plus a possible atom at zero. Thus no more than three atoms are needed.

Special boundaries: $s=m^2$ forces $\mu=m$ almost surely and $h=m|m|$; $s=1$ forces support on $\{-1,1\}$ with endpoint masses fixed by $m$, again $h=m$. For $m=0,s=0$ the only measure is $\delta_0$. For $m=0,s=1/2$, the sharp interval is $h\in[-1/6,1/6]$. An attaining upper witness is mass $1/3$ at $+1$ and $2/3$ at $-1/2$; reflection attains the lower bound. For a nonzero witness $(m,s)=(1/2,1/2)$, the sharp interval is $[3/10,1/2]$: its lower endpoint is masses $9/10$ at $2/3$, $1/10$ at $-1$; its upper endpoint is masses $1/2$ at $+1$, $1/2$ at zero.

## Verification

`feasibility_check.py` verifies the piecewise inequalities, atom reconstructions, rational witnesses, endpoint degeneracies, and numerical feasibility over a dense rational control grid. All results concern nonnegative angular measures and the stated absorber moment $h$; no universal force inference from scalar pressure alone follows.

Correction record: an initial split calculation omitted the zero-atom mass remainder. The exact feasibility condition is total minimal nonzero-side mass $\le1$, with the residual assigned to $\mu=0$. This correction is included in the formula and atom construction above.
