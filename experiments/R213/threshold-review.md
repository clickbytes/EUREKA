# R213/F03 · Independent arbitrary-`n` threshold review

**Conditional pass with an explicit piecewise rule.** This review concerns
the nominal common-calibration family in the frozen [R213 plan](PLAN.md),
not an empirical clock model. The plan was frozen at
`391383180ada744e0d996dc0c4d168468e70014f`. Its input is P103 rev. 1 / R212
execution `4efbc8a3efaac9f40b573b53e7a8f629659a2430` and P102 rev. 1 / R200
`22f17e25b140d646d90509ec70f4bddfad9db207`; the pinned
SPECIAL-THEORY-OF-OBJECTIVITY comparison is
`27f8d868ed16cc121bd908dd641cb5859611d6a4`. I reviewed only F03.

Let nominal constituent ratios be `a_i>0` (`i=1,…,n`), the nominal
intersection ratio be `h>0`, and the nominal union ratio be `u>0`. All are
dimensionless ratios of positive count columns. With count factors
`d=e^ε`, same-column ratio intervals have factor `q=d²=e^(2ε)` and
`K=q²=e^(4ε)`: nominal ratio `r` has interval `[r/q,qr]`. The response
line has positive dimensionless coefficients `α,β`; its existence is an
assumption of this subfamily. Counts are unwrapped, and errors are
independent closed multiplicative boxes.

## The arbitrary-`n` mixed vertex

Normalize gain-corrected intersection actions to `A_I=1`, `B_I=h'`, and
write actual pure ratios `x_i=B_i/A_i`. Strict positivity of every
exclusive action says
`A_i>1` and `x_i A_i>h'`. Put

\[
m_i=\max(1,h'/x_i),\quad A_i=m_i+t_i,\quad t_i>0,\quad
D=\sum_i m_i-(n-1)>0.
\]

Action additivity gives the mixed-order vertex

\[
v=\frac{\sum_i m_ix_i-(n-1)h'}{D}
 =\frac{\sum_i\max(x_i,h')-(n-1)h'}
        {\sum_i\max(1,h'/x_i)-(n-1)},\qquad
u'=\frac{Dv+\sum_i t_ix_i}{D+\sum_i t_i}.
\]

So the attainable union ratios at fixed pure and intersection ratios are
exactly the open interval between the least and greatest of
`x_1,…,x_n,v`, unless all those values coincide. To realize an interior
target, first choose normalized barycentric weights `λ_v,λ_1,…,λ_n>0`
summing to one and giving the target as their weighted mean. Such weights
exist for every interior point of a one-dimensional convex hull: assign
sufficiently small weights to unused vertices and adjust positive weights
on vertices on either side. Then set `t_i=D λ_i/λ_v`; the normalized
weights of `(v,x_1,…,x_n)` become exactly those selected `λ` values. A
target at an extreme is excluded unless all vertices tie. The formula
reduces at `n=2` to P103's
`(m_1a_1+m_2a_2-h')/(m_1+m_2-1)` and preserves the strict `t_i>0`
conditions for both channels.

## Exact upper envelope and degree

For fixed `h'`, increasing any `x_i` cannot decrease `v`: below `h'` it
decreases the positive denominator `h'/x_i`, and above `h'` it increases
the numerator. Therefore the largest mixed vertex in the product boxes
uses every `x_i=a_iq`. Write `c_i=a_i/h` and parameterize
`h'=hq/t`, where `1≤t≤K`. Then `x_i/h'=c_it` and

\[
\phi(t)=\frac1t\,
\frac{1+\sum_i\max(c_it-1,0)}
     {1+\sum_i\max((c_it)^{-1}-1,0)},\qquad
\sup v=hq\max_{1\le t\le K}\phi(t).
\]

For the mixed union to reach above the union box's lower edge `u/q`, the
necessary and sufficient upper test is

\[
P_+(K):=K\max\{a_{\max},h\phi(K)\}>u,
\qquad a_{\max}=\max_i a_i.
\]

Here it is valid to use `t=K` in place of the maximum over `[1,K]`. On a
stratum with `S={i:c_it≥1}`, `k=|S|`, `B=Σ_S c_i`, and
`R=Σ_{i∉S}1/c_i`,

\[
\phi(t)=\frac{1-k+Bt}{(k-n+1)t+R}.
\]

The denominator is positive because it equals `t` times the positive
denominator in the vertex expression. Its derivative has the sign of
`BR−(1−k)(k−n+1)`. For `k=0` or `k=n` this is `n−1>0`. For
`1≤k≤n−1`, the stratum inequalities imply
`BR≥k(n−k)`, while
`(1−k)(k−n+1)=(k−1)(n−k−1)`. Their difference is at least `n−1>0`.
Thus `φ` increases strictly on each stratum and is continuous at every
breakpoint; it increases on the whole interval. This also covers simultaneous
breakpoints from repeated nominal ratios. The mixed-vertex maximum cannot
hide at an interior breakpoint.

For a fixed branch at `t=K`, define
`S(K)={i:a_iK≥h}`, `k=|S|`, `B=Σ_S(a_i/h)`, `R=Σ_{i∉S}(h/a_i)`,
`A=1−k`, and `C=k−n+1`. The mixed contact equation `Khφ(K)=u` is

\[
hB K^2+(hA-uC)K-uR=0.
\]

The other possible contact is the constituent edge `K a_max=u`, which is
linear. Hence the exact upper threshold is piecewise algebraic of degree at
most two. Branch breakpoints are `K=h/a_i` for those `a_i<h`; ratios tied
at a breakpoint move together from the complement of `S` into `S`. At the
breakpoint both adjacent formulas agree, so a root there is included as a
contact but does not produce a jump. To determine a branch, solve the
linear/quadratic contact equations, retain roots in its closed `K` interval,
and test which term attains the max in `P_+`. A quadratic root outside that
interval or dominated by the constituent term is not a threshold. If
`P_+(1)>u`, the physical upper test already passes at `K=1`; if equality
holds, the strict upper contact is excluded at `K=1`.

## Lower edge, strictness, and ties

Apply the same upper construction to reciprocal ratios
`a_i^{-1},h^{-1},u^{-1}`. This is the lower-hull test because exchanging
the two pure channels sends `x_i→1/x_i` and `h→1/h` while preserving the
positive-additive model; the positive calibration line exchanges its
coefficients. The ratio band factor `q` is unchanged. Let `K_+` be the
upper threshold and `K_-` the reciprocal upper threshold. Both strict
overlap inequalities are required. Evaluate each direction at `K=1` first:
if its capacity is already strictly greater than its nominal edge, that
direction passes for every physical `K≥1`; if equal, it passes for `K>1`
but not at `K=1`; if smaller, the strictly increasing capacity has one
contact root above one and passes exactly above that root. This baseline
branch matters: for example `a_i=2,h=1,u=3` has `P_+(1)>u`, so the physical
zero-error model already fits. The image of the connected product of ratio
intervals and positive `t_i` is an interval; consequently these two
endpoint tests are jointly sufficient, not independent marginal guesses.
A contact at either directional boundary is excluded whenever it is only
an open hull endpoint.

The separate all-ratio tie threshold is

\[
K_{\rm tie}=\frac{\max(a_1,\ldots,a_n,u,h)}
                  {\min(a_1,\ldots,a_n,u,h)}.
\]

At and above it the ratio boxes share a common positive ratio. Since
`y=α+βx` with `α,β>0`, the nominal `y` values have no greater multiplicative
spread than the nominal `x` values; the `C/A` bands can share the
corresponding common line point as well. A common ratio gives positive
exclusive pieces and a positive calibration realization. Thus the physical
fit condition is exactly `P_+(K)>u` and `P_-(K)>1/u`, or `K≥K_tie`. A
direction already strict at `K=1` imposes no extra width. If the tie
threshold is below the first strict directional root, the tie already
admits a fit; if it lands at a strict contact it closes that contact;
otherwise the strict contact itself remains excluded. This distinction
prevents a limiting zero-exclusive history from being called a fit.

## Development control `x=(1,4,4), u=6, h=2`

For `1≤K≤2`, `c=(1/2,2,2)` and `S(K)` contains the last two entries.
Here `φ(K)=2K−1/2`; the mixed contact is

\[
2K(2K-1/2)=6\quad\Longleftrightarrow\quad
4K^2-K-6=0,\qquad K_*=(1+\sqrt{97})/8.
\]

The other root is negative. The constituent contact is `K=6/4=3/2`, so
the mixed contact is the controlling upper one. Reciprocal upper contact is
already passed at `K_*`, and `K_tie=6`. At `K_*`, the union box's lower
edge equals the mixed-hull supremum; strict positive exclusive actions
exclude equality. For every `K>K_*` sufficiently near the root the upper
condition is strict, and the reciprocal condition remains strict, so a
physical fit exists. The exact script also constructs one at `K=3/2`:
`q=√(3/2)`, `x=(q,4q,4q)`, `h'=2/q`, and positive action excesses
`t_i=s` selected so that `u'=5`. This is strictly inside the union box
`[6/q,6q]`. All exclusive `A` and `B` actions are positive.

An all-equal constituent control confirms that equal `x_i` do not imply a
singleton union when the intersection differs: at `n=3`, `x_i=2`, `h=1`,
the vertex is `4`, and `A_i=4/3`, `A_I=1` gives union ratio `3`.

## Reproduction and limits

The independent exact controls use Python fractions and SymPy, not a
simulation. On the frozen checkout:

```sh
.venv/bin/python -VV
.venv/bin/python -c 'import sympy; print(sympy.__version__)'
.venv/bin/python experiments/R213/threshold-review.py
.venv/bin/python experiments/B02/check.py
.venv/bin/python tools/check.py --analytical --pins
```

Environment: Python 3.12.16 and SymPy 1.14.0. All four PASS lines cover
the mixed vertex, exact positive action construction, a tied-ratio case,
breakpoint and reciprocal/permutation controls, the quadratic root, its
excluded contact and an above-root fit. B02 passed its ancestry, dimensions,
validation, advisory-packet and pinned-anchor checks. The analytical/pin
suite completed with exit 0; all reported analytical, historical, findings
index and gitlink checks passed, with no failures. The frozen plan's
`experiments/R213/check.py` was absent when reviewed, so its execution
command could not be run. There are no empirical-fit, source-validation, or
novelty claims here. The equations retain the stipulated energy response
model and do not infer a proper duration.
