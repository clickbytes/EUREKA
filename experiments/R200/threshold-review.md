# R200/F04 · Independent challenge to the threshold argument

**Conditional pass.** Reviewed the [threshold implementation](F04.py) against the [plan](PLAN.md), [fixed-calibration construction](construction.md) and [independent-window result](../R199/RUN-001.md). The common log half-width is $\varepsilon$, the count factor is $d=e^\varepsilon$, and the ratio factor is $q=d^2$. The decision concerns three positive columns with arbitrary common column gains. The visible controls and the additional challenge below are exact.

## Separate an admissible fit from a limiting one

For each column let $x=B/A,\ y=C/A,\ z=C/B$ be ratios of the same true counts. Use hats for observations. A physical fit has $y=\alpha+\beta x$ with shared $\alpha,\beta>0$ and either strict order $x_i<x_U<x_j$ for some ordering of the constituents or coincidence of all three $x$ values. This uses the positive-action assumption in [F01](F01-F05.md).

For the limit allow $\alpha,\beta\ge0$ and weak order. Bounded $q$ keeps the true counts in a compact positive box. It also bounds $\alpha$ by $C/A$ and $\beta$ by $C/B$. Thus a sequence approaching the infimum has a subsequence with a fixed orientation and a limiting weak fit. The coefficients cannot both vanish. A finite fit exists at some width since any chosen positive realizable table has finite log distances from the observations.

Conversely, an enlargement of the width puts every cell of a weak fit strictly inside its new interval. Keep the $A$ entries fixed. Perturb the three positive $x$ values slightly into the prescribed strict order, and any zero coefficient into the positive quadrant. Set $B=xA$ and $C=(\alpha+\beta x)A$ anew. Continuity keeps all cells inside the enlarged intervals. The reconstructed action fractions are then positive. Their limits need not remain so. This establishes equality of the weak minimum and the physical infimum without making a zero action or a zero coefficient physical.

## Nominal order and active strips

The [P101](../../papers/P101/README.md) independent tests at positive calibration are
$$
\widehat C_j/q\ \le\ \alpha\widehat A_j+\beta\widehat B_j\ \le\ q\widehat C_j.
$$
Every passing column can preserve $x_j=\widehat x_j$. For $s_j=(\alpha\widehat A_j+\beta\widehat B_j)/\widehat C_j$, multiply both pure counts by $s_j^{-1/2}$ and the mixed count by $s_j^{1/2}$. These factors lie in $[1/d,d]$. Thus strict nominal bracketing and three coincident nominal $x$ values inherit the independent threshold **and** attainment. Merely tying the union to one of two distinct nominal endpoints is different. Preserving those $x$ values yields weak order only.

Suppose now that the nominal triple is neither strictly bracketed nor coincident. A weak minimizer with positive calibration and strictly ordered true $x$ is impossible. At $q=1$ the observed ratios themselves would have to be strictly ordered. At $q>1$ the following argument addresses the possibility of a local minimum created by count constraints.

1. An active strip forces both pure entries to the same relative extreme and the mixed entry to the opposite one. For example, at the upper strip face even the smallest pure prediction equals the largest mixed reading. Strict positivity of both coefficients forces both pure counts to their lower bounds. Thus each active column has $x_j=\widehat x_j$.
2. Three active strips would give strict nominal order. At most two are active. If two are active their nominal ratios are distinct, since their true ratios are distinct. Their normals $(\widehat A_j,\widehat B_j)$ are therefore independent. Choose a simultaneous calibration direction changing each active prediction by $+1$ cycle for a lower face or $-1$ cycle for an upper face per unit step. One face needs just one scalar condition. With no active face no perturbation is needed.
3. For each inactive strip, the square-root construction above gives a lift strictly inside its box at the original calibration. Blend it with the original true triple in an arbitrarily small positive proportion. This preserves the mixture at the original calibration and keeps the strict order by continuity. Now step the calibration slightly inward, keeping the inactive pure counts fixed and recomputing their mixed count. All inactive readings stay interior. For active columns use the square-root construction at the new calibration. It preserves their nominal ratios and now gives interior readings too.
4. There are finitely many readings. All are interior, so the common width can be decreased while retaining the same strict fit. This contradicts minimality.

The distinct-normal check in step 2 and the interior lifts in step 3 are essential. Independent feasibility of the strips alone does not supply a nearby ordered realization.

## Why the four boundaries give a graph

For either order write $u=\ln y$ and $v=\ln z$ here, with $u-v=\ln x$. A weak line makes $u$ nondecreasing and $v$ nonincreasing because $y=\alpha+\beta x$ and $z=\beta+\alpha/x$. Conversely these orders imply weak $x$ order. The preceding argument leaves four boundary choices.

* Constant $u$ gives a horizontal line with $\beta=0$. Constant $v$ gives a line through the origin with $\alpha=0$.
* A tie of the first two or the last two ordered $x$ values forces both corresponding $u$ and $v$ equal. There are then at most two points. For distinct $x_a<x_b$, the slope is $(y_b-y_a)/(x_b-x_a)\ge0$ and the intercept is $x_a x_b(z_a-z_b)/(x_b-x_a)\ge0$. If all coincide one can instead take $\alpha=y/2,\ \beta=z/2$.

For each column, bounding the three ratios within a factor $q$ of their observations is exact **when $u-v=\ln x$ is enforced**. In fact the log scale $\ln(A/(1\ \mathrm{cycle}))$ must simultaneously lie within $\varepsilon$ of three centers, the observed log counts of A, B and C respectively shifted by $0,-(u-v),-u$. Pairwise distances at most $2\varepsilon$ are necessary and sufficient for these intervals to meet. This gives the three two-sided bands in the graph.

There are six log variables plus an origin. Write $w_b-w_a\le c$ as an arc $a\to b$ of weight $c$. Bounds around a positive nominal ratio $r$ contribute opposite arcs of weights $\ln r+\ln q$ and $-\ln r+\ln q$. Order and equality arcs have weight zero. A negative cycle is impossible by summing its inequalities. Conversely, if no negative cycle exists, shortest path distances from the origin satisfy the constraints. All nodes are reachable, and deleting nonnegative cycles leaves a finite simple path. Thus each simple cycle with $k>0$ band arcs contributes $q^k\prod r_e\ge1$, where $r_e$ means the appropriate ratio or reciprocal. Parallel arcs must be retained. Cycles without band arcs impose no constraint.

Take the largest of 1 and the cycle thresholds for each branch, then the least of the eight branches. In this nominal-order case equality is attained precisely if the **all-coincident** graph passes at that value. A positive strictly ordered minimizer was excluded above, and all coincidence permits a positive split. This is the branch logic in [F04.py](F04.py).

## Two exact challenges

**Planned failure.** For $(1,1,2),(1,2,3),(1,3,4)$ the union has $x_U\ge3/q$ and the larger possible constituent ratio is at most $2q$. Thus $q^2\ge3/2$. In order $1,U,2$ the cycle $u_U\to v_U\to v_2\to u_2\to u_U$ has weight $\ln(2q^2/3)$. At $d=(3/2)^{1/4}$ the true columns
$$
(1,1,2),\quad (1/d,2d,3d),\quad (d,3/d,3d^3)
$$
lie in their closed boxes. In particular $4/d\le3d^3\le4d$. The last two ratios coincide at $x=2q,y=3q$, joined to $(1,2)$ by a positive line. This weak minimum is not attained physically. The first column cannot coincide with the union until $q^2\ge3$.

**Additional challenge with an essential three-band cycle.** Take $(1,1,1),(1,1,4),(1,4,4)$. Here $4/q\le q$ is necessary for weak order. At $q=2$ choose $(x,y,z)$ triples $(1,2,2),(2,4,2),(2,4,2)$. These satisfy all ratio bands and $y=2x$, giving a weak minimum. Strict bracketing is impossible because $x_U\ge2$ and both constituents have $x\le2$. Each of $x,y,z$ separately admits the common value 2. They cannot all equal 2 because $y=xz$. For full coincidence one needs
$$
q\ge y=xz\ge(4/q)^2,\qquad q^3\ge16.
$$
At $q^3=16$ choose $y=q$, $x=z=4/q$ in every column. All bands hold, proving the exact coincidence threshold and ruling out physical attainment at $q=2$.

### Exact replay

On EUREKA 5b0cd9712051de03a7d83067d850e2f39c451477 with the R200 working files, Python 3.12.16 and SymPy 1.14.0, the following check passed.

~~~sh
PYTHONPATH=experiments/R200 .venv/bin/python -B - <<'PY'
from fractions import Fraction as Q
from F04 import boundary_limit, compare, orders, threshold
from joint import solve, uniform_boxes
X = ((1,1,1),(1,1,4),(1,4,4))
ratios = [(Q(b,a),Q(c,a),Q(c,b)) for a,b,c in X]
root, attained = threshold(X)
assert compare(root, (2,1)) == 0 and not attained
common = boundary_limit(ratios,orders[0],"common")
assert compare(common,(16,3)) == 0
for q,weak,strict in [(Q(3,2),False,False),(Q(2),True,False),(Q(9,4),True,True)]:
    boxes=uniform_boxes(X,q)
    assert (solve(boxes,True) is not None)==weak
    assert (solve(boxes) is not None)==strict
print("PASS infimum q=2, equality excluded, common point q^3=16")
PY
~~~

~~~text
PASS infimum q=2, equality excluded, common point q^3=16
~~~
