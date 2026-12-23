# R200/F04 · Independent calibration and threshold review

**Conditional pass.** [Frozen plan](PLAN.md) 5b0cd97, [source meanings](sources.md), [fixed-calibration construction](construction.md), [joint implementation](joint.py), [run](RUN-001.md). This review concerns the three-column product of closed positive count intervals. The response factors are stable. Each column has a common free gain. The two constituent windows have positive finite actions and the third covers precisely their union. The three observations have separate errors. All ratios and graph weights below are dimensionless.

## Projection and an independent elimination

Write $x=B/A$, $y=C/A$, $z=C/B=y/x$ and the three ratio bands as $[R,S],[r,s],[Q,P]$. Each lower endpoint divides a lower numerator by an upper denominator, with the reverse for each upper endpoint. For given $x,y>0$ the same $A$ must lie in the three intervals for $A,B/x,C/y$. The six band inequalities exactly express pairwise intersection of those three intervals, hence simultaneous intersection. This justifies using the bands together including $z$.

The line $y=\alpha+\beta x$ needs $\alpha,\beta>0$. The union point is the weighted mean of the constituent points with weights proportional to their $A_i/g_i$. Thus both weights are strictly positive. Conversely choose these two gain-adjusted contributions to sum to $A_3/g_3$ in the required proportions. This gives finite positive gains and additive actions as in F01. A line with positive intercept and slope requires either strictly bracketed $x_3$ or all three points equal. Matching one endpoint of two distinct constituent points would require zero contribution from the other.

For $\beta<P_i$ the lower candidates of $x_i$ are $R_i,(r_i-\alpha)/\beta,\alpha/(P_i-\beta)$. Compare them with all upper candidates of $x_j$. Write $\prec$ for a weak comparison within each interval or on the common-point branch, and a strict comparison from each earlier to each later column of an ordered branch.

$$
\begin{array}{c|ccc}
 & S_j &(s_j-\alpha)/\beta &\alpha/(Q_j-\beta)\\ \hline
R_i & R_i\prec S_j & \alpha+R_i\beta\prec s_j & R_iQ_j\prec\alpha+R_i\beta\\
(r_i-\alpha)/\beta & r_i\prec\alpha+S_j\beta &r_i\prec s_j & 1\prec\alpha/r_i+\beta/Q_j\\
\alpha/(P_i-\beta)&\alpha+S_j\beta\prec S_jP_i&\alpha/s_j+\beta/P_i\prec1&Q_j\prec P_i
\end{array}
$$

The products $\alpha\beta$ cancel. If $\beta\ge Q_j$ the last upper candidate is absent, but its three table entries hold strictly anyway. The first entry of the last row with $i=j$ forces $\beta<P_i$ by $\alpha>0$. For a strict order take the earliest lower endpoint and latest upper endpoint. Their open interval meets the middle closed interval by the three cross comparisons, including the first versus last. For a common point compare all ordered pairs weakly.

Direct Fourier–Motzkin elimination gives a check independent of the normalized fraction used by [joint.py](joint.py). Each nonscalar test bounds $\alpha$ above or below by an affine function of $\beta$. Add the strict lower bound zero. Compare every lower and upper, using strictness if either is strict. Intersect the resulting half-lines with $\beta>0$, checking zero slopes directly and retaining only closed singletons. Then lift $\alpha$ from its interval. This also supplies a fallback for common width: with $q=e^{2\epsilon}\ge1$, the coefficients are Laurent polynomials in $q$. Clear positive powers of $q$ and partition by signs of scalar tests, affine constants and slopes, and cross differences $a_i b_j-a_j b_i$ of rows $a_i+b_i\beta$. The signs determine feasibility. Ignore identically zero polynomials as cut generators, retaining their identically zero comparisons. Test roots separately. The following cycle formula avoids this root partition.

## Which contacts can be attained?

Let $(X,Y,Z)$ denote nominal $(x,y,z)$. Each band has factors $1/q,q$ because the count factors are $1/\sqrt q,\sqrt q$. At a given calibration write $H_i=\alpha+\beta X_i$. The individual strips are $Y_i/q\le H_i\le qY_i$. Scaling nominal $A,B$ by $\sqrt{Y_i/H_i}$ and nominal $C$ by its reciprocal realizes that column and preserves $X_i$. Thus if the union already lies strictly between the nominal pure ratios, or all nominal $X_i$ agree, the [R199 independent threshold](../R199/direct-review.md) and its equality rule suffice at every width.

Otherwise, suppose a minimum with positive calibration and strict order is attained. At $q=1$ the nominal ratios themselves preclude this. For $q>1$ a column has at most one active strip edge. At the lower edge the only way to meet its mixed lower count is to maximize both pure counts. At the upper edge the opposite corners are forced. Both give $x_i=X_i$. If all three are active, nominal order would be strict. For at most two active columns their $X_i$ are distinct because their fitted ratios are. Choose an affine perturbation $\delta\alpha+\delta\beta X$ with value $+1$ at each active lower edge and $-1$ at each active upper edge. Interpolation suffices. With no active edges take zero. A sufficiently small positive multiple puts every strip in its interior while preserving coefficient positivity. All cross comparisons were strict and stay strict by continuity. Now reduce $q$ slightly while preserving the strict comparisons and interior strips. This contradicts minimality. Hence in this class attainment requires the common-point branch.

## Closed minimum by seven-node graphs

Relax the two orders to $x_i\le x_3\le x_j$ and allow $\alpha,\beta\ge0$. At bounded $q$ the count boxes stay compact and bounded away from zero. The line gives $\alpha\le y$ and $\beta\le z$. A sequence down to the infimum therefore has a convergent subsequence in one order. The mixing fraction may reach an endpoint. Conversely any such weak fit lifts to true counts at its width. In any strictly wider boxes keep each $A$ fixed, move the outer $x$ values outward slightly, keep the middle fixed and perturb any zero coefficient into the positive quadrant. Set $B=Ax$ and $C=A(\alpha+\beta x)$. Continuity keeps all nine readings strictly inside the wider boxes. This gives actual positive exposures by F01. The closed minimum therefore equals the infimum. Some finite width always suffices by fitting three identical positive count columns.

In the incompatible nominal class a closed minimizer must have a zero coefficient or a tied adjacent pair by the preceding argument. For each of the two orders $(i,3,j)$ use nodes $O=0$, $U_k=\ln y_k$, $V_k=\ln z_k$ for $k=1,2,3$. Impose

$$
U_i\le U_3\le U_j,\qquad V_i\ge V_3\ge V_j.
$$

These imply the order of $\ln x_k=U_k-V_k$. For each order take one of four additional constraints.

1. All $U$ equal, corresponding to $\beta=0$.
2. All $V$ equal, corresponding to $\alpha=0$.
3. Equal $(U,V)$ at $i,3$.
4. Equal $(U,V)$ at $3,j$.

In the last two branches there are at most two distinct points. For $x_L<x_H$ the line has slope $(y_H-y_L)/(x_H-x_L)\ge0$ and intercept $x_Lx_H(z_L-z_H)/(x_H-x_L)\ge0$. If $x_L=x_H$ the two weak log orders force both other coordinates equal. A common point admits a positive line. This proves sufficiency as well as necessity for these eight boundary programs.

For each column the differences $U_k-O,V_k-O,U_k-V_k$ have respective centers $\ln Y_k,\ln Z_k,\ln X_k$ and half-width $\ln q$. Encode $b-a\le\ln d+k\ln q$ by an arc from $a$ to $b$. Each band contributes both directions with its center factor and reciprocal, $k=1$. Order and equality arcs have $d=1,k=0$. Preserve parallel arcs. Summing along a cycle gives a necessary nonnegative cost. Conversely if no cycle is negative the shortest distances from $O$ are finite, since all nodes are reachable, and satisfy every arc. Simple cycles suffice by decomposition. For each graph the least admissible $q$ is

$$
q_G=\max\left(1,\ \max_{C:\,k_C>0}(\prod_{e\in C}d_e)^{-1/k_C}\right),
\qquad k_C=\sum_{e\in C} k_e .
$$

Cycles with zero box arcs have zero cost. The global $q_*$ in this class is the minimum over the eight graphs. A ninth graph tying both coordinates across all three columns gives $q_{\rm tie}$. The least log half-width is $\ln(q_*)/2$, attained exactly when $q_{\rm tie}=q_*$. Independently, the tie test intersects the three common bands and then checks that the common $y$ band meets the product of the common $x,z$ bands. This yields the three square roots and two cube roots displayed in [the run](RUN-001.md).

## Exact challenges

- For columns $(1,1,2),(1,2,3),(1,3,4)$ the first possible contact is $3/q=2q$ and $x_1\le q<3/q$ there. A single tied outer point is forbidden. For any larger $q$ use $p=\min(q,2)$, leave the first column nominal, take $A_2=1/\sqrt p,B_2=2\sqrt p,A_3=\sqrt p,B_3=3/\sqrt p$ and $C=A+B$. The mixed bounds reduce to $3\le1+2p\le3p$ and $4\le p+3\le4p$. Now $1<3/p<2p$. Thus $K=q^2>3/2$ is exact.
- With $(1,1,2),(1,3,7/2),(1,2,3)$, interpolating the outer nominal heights at the nominal union ratio $X_3=2$ gives $11/4$. Thus $K\ge12/11$. At equality $(\alpha,\beta)=(5q/4,3q/4)$ gives the two outer upper strip contacts and the middle lower contact. The ratio-preserving lift above gives union weight $1/2$.
- With $(1,1,2),(1,1,2),(1,4,5)$ the bands require $4/q\le q$. At $q=2$ choose both constituents $(1/\sqrt2,\sqrt2,3/\sqrt2)$ and union $(\sqrt2,2\sqrt2,3\sqrt2)$. These lie in all nine boxes and the union equals the sum. All three normalized points equal $(2,3)$, so unit coefficients and unit gains work.
- A pairwise shortcut fails for $(1,1,3),(1,2,1),(1,8,1)$. Below $\sqrt8$ the only possible weak order is $1,3,2$. It requires $3/q\le y_1\le y_3=x_3 z_3\le x_2 z_3\le(2q)(q/8)$, a cycle with three box arcs. At $q^3=12$ take $x=(1,2q,2q)$ and all $y=3/q$. Every band holds, $\beta=0$ and the last two points coincide. All three cannot coincide there. Thus $q_*=\sqrt[3]{12}$ is excluded. At $q=9/4$ the independent strips admit $(3/2,1/16)$ and the three scalar order tests per cross pair all pass strictly, yet the cycle still rejects the record.

Run `.venv/bin/python -B experiments/R200/F04.py`. The [control](F04.py) uses rational cross powers to compare positive roots, checks the cases above and repeats with reversed windows, exchanged pure channels and independent rescaling of each column. No calibration search, numerical log or physical inference is needed.

**Additional exact replay.** On 5b0cd97 with the R200 working files, the direct linear solver agreed with the graph threshold below, at and above the cubic contact. The two flags denote the physical fit and weak fit, respectively.

~~~sh
PYTHONPATH=experiments/R200 .venv/bin/python -B - <<'PY'
from joint import solve, uniform_boxes
from sympy import Rational as Q, real_root
hard = ((1,1,3), (1,2,1), (1,8,1))
for q, expected in ((Q(9,4), (False,False)), (real_root(12,3), (False,True)),
                    (Q(23,10), (True,True))):
    boxes = uniform_boxes(hard, q)
    actual = tuple(solve(boxes, mode) is not None for mode in (False,True))
    print(q, actual)
    assert actual == expected
PY
~~~

~~~text
9/4 (False, False)
12**(1/3) (False, True)
23/10 (True, True)
~~~
