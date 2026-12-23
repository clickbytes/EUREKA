# R200 · Cross-check of the joint certificate

**Conditional pass after an exact tie correction.** Reviewed [joint.py](joint.py) against the [plan](PLAN.md) and the [independent construction](construction.md). The decision concerns exactly three columns with a common gain per column, one calibration shared across columns and strictly positive actions. The relaxed mode tests a limiting width only.

## Nine comparisons, with signs

Write $x=B/A$, $y=C/A$, $z=C/B$. For one comparison from column $i$ to $j$ abbreviate the lower bounds of $x_i,y_i$ by $\ell,m$ and the upper bound of $z_i$ by $T$. Write $u,n$ for the upper bounds of $x_j,y_j$ and $S$ for the lower bound of $z_j$. Each is obtained by dividing the corresponding opposite count endpoints. These six quantities are positive. Take $\prec$ as $<$ for earlier-to-later comparisons in a strict order and $\le$ otherwise.

For $\alpha,\beta>0$ the lower candidates of $x_i$ are $\ell,(m-\alpha)/\beta,\alpha/(T-\beta)$. The upper candidates of $x_j$ are $u,(n-\alpha)/\beta,\alpha/(S-\beta)$, the last only when $S>\beta$. Own-column comparison $\alpha+u\beta\le uT$ forces $\beta<T$, so the lower denominator is safe. Comparing every lower to every upper gives the following table in that order.

$$
\begin{array}{ccc}
\ell\prec u & \alpha+\ell\beta\prec n & \ell S\prec\alpha+\ell\beta\\
m\prec\alpha+u\beta & m\prec n & mS\prec S\alpha+m\beta\\
\alpha+u\beta\prec uT & T\alpha+n\beta\prec nT & S\prec T
\end{array}
$$

The products $\alpha\beta$ cancel in the off-diagonal comparisons of the two sloped bounds. If $S\le\beta$, all three tests in the last column hold strictly because $\alpha>0$ and $\beta<T$. Retaining them therefore has no cost in feasibility.

Substitute $\alpha=(1-t)/h$, $\beta=t/h$ with $0<t<1$, $h>0$. Entries $(1,2),(3,1),(3,2)$ give lower bounds on $h$, entries $(1,3),(2,1),(2,3)$ give upper bounds. The diagonal tests contain no calibration parameters. All six affine bounds have strictly positive values at $t=0,1$. This verifies the table, signs and parameter order in the implementation.

Each lower–upper pair for $h$ must be strictly ordered if **either** side is strict. A surviving singleton for $t$ or $h$ requires both boundaries closed. Otherwise the midpoint lies inside the nonempty interval. A strict order must include the first-to-last comparison too. A common point requires all nine ordered pairs of projected intervals compared weakly.

## Recovery and relaxed endpoints

For each retained order the two constituent outer endpoints bracket the union selection after clamping. The fraction $(x_3-x_1)/(x_2-x_1)$ belongs to window 2 in either orientation, including when both numerator and denominator are negative. On the common-point branch any fraction in $(0,1)$ works. The chosen first count is a common scale for all three count rows. With $r_i=g_3/g_i$, direct substitution reproduces $X_3=r_1X_1+r_2X_2$ in every component.

On the closed relaxation, $t=0$ gives constant $y=\alpha$ and the projected interval $[\max(\ell,\alpha/T),\min(u,\alpha/S)]$ with $m\le\alpha\le n$ using **one column's** six bounds. At $t=1$ the constant ratio is $z=\beta$, with interval $[\max(\ell,m/\beta),\min(u,n/\beta)]$ and $S\le\beta\le T$. Substituting these endpoints in the weak table gives those same tests. Thus no division by a vanishing calibration coefficient is needed. A weakly ordered triple can be approached by strictly ordered triples by perturbing the two outer ratios apart, and a zero coefficient by a positive one. Keep each chosen $A$ fixed, set $B=xA$ and $C=(\alpha+\beta x)A$. By continuity of the positive counts and their logs any strictly enlarged common log width permits sufficiently small perturbations. At the original width, the ordinary test must still decide attainment.

## Exact checks

The direct Python replay on the R200 execution checkout used the [rational witnesses](F02-F03.py) and the following additional branch tests. No scan or fitted tolerance was used.

* The planned compatible triple and its reversal select opposite orders with unit coefficients and unit gain ratios. Columns $(2,6,22),(1,1,5),(3,6,24)$ give $(\alpha,\beta)=(2,3)$ and $(r_1,r_2)=(3/4,3/2)$. All nine returned counts lie in their input boxes and satisfy the two shared equations.
* With $A=1$, $B\in[l,u]$, $C\in[1+l,1+u]$ per column, intervals $[1,2],[2,2],[2,2]$ force the common point. Intervals $[1,1],[3,3]$ with union $[5/2,3]$ or $[1,3/2]$ force opposite clamping directions and return $5/2$ or $3/2$ respectively.
* The uncertain union from the independent construction at $C_3=3$ admits only a weak contact. Widening to $[3,4]$ returns $(4/3,2,10/3)$ and $r_1=r_2=2/3$. A union equal to just one distinct constituent fails strictly. A negative slope fails even weakly. A zero slope or zero intercept can pass only the relaxation when forced by distinct constituent ratios.
* With $q=e^{2\varepsilon}$, the planned obstruction fails weakly at $6/5$, passes only weakly at $\sqrt6/2$ and passes strictly at $5/4$. The contact comes from $x_3\ge3/q=2q\ge x_2$ at the middle value. Columns $(1,1,1),(1,1,1),(1,1,4)$ attain a common point at $q=2$. Columns $(1,1,2),(1,2,5),(2,3,7)$ at $q=\sqrt5/2$ give only the relaxed $t=1$.

### Failed comparison and replay

The first clipping implementation compared roots by structural equality. The same algebraic point can have different expression trees. In the first replay below the previous implementation returned a nonempty interval with an open endpoint at a singleton. A repeated bound also lost its stricter label. The corrected version compares by order, including at zero slope. All these cases passed after correction.

~~~sh
PYTHONPATH=experiments/R200 .venv/bin/python -B - <<'PY'
from joint import clip_parameter, solve, uniform_boxes
from sympy import Rational as Q, sqrt
x, y = sqrt(3+2*sqrt(2))/4, (1+sqrt(2))/4
assert x.equals(y)
for rows in ([(-x,1-x,True),(y,y-1,False)],
             [(-x,1-x,False),(-y,1-y,True),(x,x-1,False)],
             [(-x,1-x,False),(x,x-1,False),(y,y-1,True)]):
    assert clip_parameter(rows) is None
    assert clip_parameter(rows, True) is not None
assert clip_parameter([(x-y,0,True)]) is None
assert clip_parameter([(x-y,0,True)], True) == (0,1,True,True)
bad = [(1,1,2),(1,2,3),(1,3,4)]
for q, strict, weak in [(Q(6,5),False,False),(sqrt(6)/2,False,True),(Q(5,4),True,True)]:
    boxes = uniform_boxes(bad,q)
    assert (solve(boxes) is not None) == strict
    assert (solve(boxes, True) is not None) == weak
print("PASS algebraic ties, strictness and relaxed threshold")
PY
~~~
