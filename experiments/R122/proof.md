# R122 · Holding the third reading exactly fixed

All averages use the time law of lab speed $u=v/c\in[0,1)$. Write $h=\sqrt{1-u^2}$, $\gamma=1/h$, $Y=E h=\tau/T$. Exact data are $m=Eu$, $q=Eu^2$, $G=E\gamma$. The entire stipulated scan $K(t)=E[(u-t)|u-t|]$, $0\le t\le1$, has ambient additive sup-norm noise at most $\epsilon$. Threshold t is dimensionless. No assumed detector, accelerations, ordering or closure constraints. Atomic laws use ideal speed switches. This is a deterministic inverse problem.

## F01 · Which exact triples exist?

Fix $m^2<q<m$. P074/F04 gives the unique minimum $G_*=1+(m^2/q)(\gamma(q/m)-1)$ by quadratic minorization, with contact set $\{0,q/m\}$. Every larger finite G occurs. Indeed take
$$
q/m\le y<1,\qquad x=(my-q)/(y-m),\qquad p=(m-x)/(y-x).
$$
Here $0\le x<m<y$ and $0<p<1$. Mass p at y and the balance at x give mean m and second moment $m(x+y)-xy=q$. As y tends to one, x tends to $(m-q)/(1-m)<m$ and p has positive limit. Mean gamma therefore diverges continuously from its minimum. Equivalently mix the minimizer and a law with a sufficiently high mean. For $q=m^2$ only speed m is possible and G must equal its gamma. For $q=m>0$ the massive record is impossible.

## F02 · A five-speed difference invisible to all exact readings

Choose $0<d<1/5$, $u_j=1-jd$ for $j=1,\ldots,5$. Evaluate vectors on these speeds. Let
$$
a=(1,-3,3,-1,0),\quad b=(0,1,-3,3,-1),\quad
r=\frac{a\cdot\gamma}{b\cdot\gamma},\qquad w=\frac{a-rb}{4(1+r)}.
$$
Both third differences are positive by $\gamma'''>0$ on this interval (integrate the derivative three times over displacements of length d). Thus w has alternating signs, positive and negative masses one each in magnitude. The corresponding two probability laws have identical mass, first two moments and mean gamma. The old four-speed construction alone fails this last test.

## F03 · The clock contrast survives

As d tends down to zero, $\sqrt d\,\gamma_j\to(2j)^{-1/2}$ and $h_j/\sqrt d\to\sqrt{2j}$. Both limiting third differences of inverse square root are strictly positive by the negative third derivative in j. Hence $r\to r_0\in(0,\infty)$ and $w\to w_0\ne0$. If $w_0\cdot(\sqrt{2j})=0$, the five evaluation vectors of $1,j,j^2,j^{-1/2},j^{1/2}$ would be dependent. Multiply each row by $s=\sqrt j$. A nonzero polynomial with powers $0,1,2,3,5$ would vanish at five distinct positive s. Degree below five is impossible, and in degree five the missing fourth-power coefficient forces the sum of roots to vanish. Consequently $|w\cdot h|\sim k\sqrt d$ with $k>0$.

## F04 · Fix the same triple at every scale

For $G>G_*$ fix $0<C<G-G_*$, $\alpha=C\sqrt d$. Give each arm weight $\alpha$ and add an identical residual law of weight $1-\alpha$. With common arm record $M_d=(m_d,q_d,G_d)$ its required record is
$$
M_R=((m,q,G)-\alpha M_d)/(1-\alpha).
$$
The first two entries approach the prescribed interior pair. Since $G_d\le1/\sqrt d$, the last has lower limit at least $G-C>G_*$. Continuity of the minimum and F01 ensure existence for all sufficiently small d. Each final law has exactly the original triple.

Outside $[1-5d,1-d]$ the kernel is quadratic on the difference support, so the scan difference vanishes. Inside, every absolute kernel value there is at most $16d^2$. At $t=1-2d$ only the first atom lies strictly above threshold. Subtract the negative quadratic using moment matching to get
$$
2\alpha w_1d^2\le\delta=\|K_P-K_Q\|_\infty\le32\alpha d^2,
\qquad |\Delta Y|\sim Ckd.
$$

## F05 · Sharp order

For any small distance allowance D take $d=(D/(32C))^{2/5}$. This gives a target separation of order $D^{2/5}$ inside that allowance. P074/F03 applies to both exact laws and bounds the separation above by $G^{3/5}D^{2/5}$. At zero noise the target is unique. At positive noise the midpoint of two scans separated by at most $2\epsilon$ is admissible for both. Conversely the midpoint of the infimum and supremum of compatible targets incurs at most half their range. Hence the worst absolute minimax error equals half the modulus at $2\epsilon$, of order $\epsilon^{2/5}$. Constants may depend on the exact triple. No uniformity as G approaches its minimum, no optimal coefficient and no empirical claim.

With a separate fixed cap $0<V<1$, P074/F01 still gives a linear upper bound. For triples in the interior of the convex hull of $(u,u^2,\gamma(u))$ on $[0,V]$, this is sharp. The functions $1,u,u^2,\gamma,h$ are linearly independent on every open subinterval by analytic continuation to $(0,1)$, divergence of gamma and the nonquadratic h. Their evaluation vectors therefore span five dimensions. Select five independent ones and take a nonzero signed combination annihilating the first four coordinates. Normalize its parts as before. By interiority, mixing sufficiently small equal fractions into a common compensator restores the triple. Its nonzero target contrast implies nonzero scan distance by the upper bound. Interpolation between these final laws scales both contrasts linearly. This argument makes no assertion for general cap boundary triples.
