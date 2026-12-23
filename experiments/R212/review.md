# R212 independent mathematical review

**Scope.** I reviewed the frozen [R212 plan](PLAN.md) and the R212 candidate
statements against the overlapping-window model. The upstream comparison is
P102 rev. 1 at EUREKA baseline
`18bbf7c5da0abae38ad538a722e7d72a1445703e`; the plan records
SPECIAL-THEORY-OF-OBJECTIVITY at `27f8d868ed16cc121bd908dd641cb5859611d6a4`.
The session checkout was `b781418b03147822b197d7ba7e2c2190d3abc5f5`.
For window `j`, P102 defines actions `L_j=∫Λdτ` and `V_j=∫v dτ`, each in
J s, with `Λ,v,Λ+v` positive energy scales in J. Counts in cycles are
`A_j=ρ_A g_j L_j`, `B_j=ρ_B g_j V_j`, and
`C_j=ρ_C g_j(L_j+V_j)`, where stable `ρ` factors are in Hz/J and each
column has its own positive dimensionless gain `g_j`. Thus `A,B,C` are
dimensionless counts, `x=B/A` and `y=C/A` are dimensionless, and
`α=ρ_C/ρ_A`, `β=ρ_C/ρ_B` are dimensionless positive calibration factors.
Exclusive action pieces in both pure channels are strictly positive. I make
no claim about nature, empirical calibration, novelty, or the general unknown
calibration threshold beyond the exact existential certificate described
below.

## Finding F03 · Fixed calibration

**Conditional pass.** Given a fixed positive calibration, project the
four count boxes to the closed nonempty intervals `[L_i,H_i]` of admissible
`x_i=B_i/A_i`. The candidate criterion is necessary and sufficient:

1. all four intervals are positive and nonempty; and
2. either their common intersection is nonempty, or
   `L3 < max(H1,H2,H1+H2−L4)` and
   `1/H3 < max(1/L1,1/L2,1/L1+1/L2−1/H4)`.

To check the action boundary independently, normalize `A4=1`, `B4=h=x4`.
For `i=1,2`, positive exclusive actions require
`A_i>1` and `x_i A_i>h`, hence
`A_i=m_i+t_i`, `m_i=max(1,h/x_i)`, `t_i>0`. Additivity gives

\[
x_3=\frac{x_1A_1+x_2A_2-h}{A_1+A_2-1}
 =\frac{(m_1+m_2-1)c+t_1x_1+t_2x_2}
 {m_1+m_2-1+t_1+t_2},\qquad
c=\frac{m_1x_1+m_2x_2-h}{m_1+m_2-1}.
\]

All three weights are positive. Thus at fixed pure and intersection ratios,
the attainable union ratios are precisely the open interval between the
least and greatest of `x1,x2,c`, unless all three are equal, when that one
value is attained. The same derivation in reciprocal ratios gives the lower
endpoint test. Optimizing over independent closed ratio intervals gives the
two displayed maxima: `sup x3=max(H1,H2,H1+H2−L4)` and
`sup 1/x3=max(1/L1,1/L2,1/L1+1/L2−1/H4)`. The endpoint contact is excluded
by `t1,t2>0`; it cannot be restored by a zero action limit. The exception is
the separately admitted common tie. The product of intervals and positive
`t_i` is connected and the ratio map is continuous, so the two strict
overlap inequalities also suffice jointly; they are not merely separate
marginal tests.

The exact controls in [review.py](review.py) check a positive construction
with `(x1,x2,x3,x4)=(2,3,7/2,1)`, a forbidden endpoint `(2,3,4,1)`, and an
allowed all-equal case. In the first construction `A1=A2=5/4`, `A4=1`,
`B_i=x_i A_i`; both pure exclusive pieces are positive and the union ratio
is exactly `7/2`. The endpoint control is the unattained limit as
`A1,A2` decrease to `1`, and fails the strict test as required.

## Finding F04 · Unknown calibration and nominal family

**General unknown calibration: conditional formulation, not an explicit
threshold review.** For arbitrary product boxes, the fixed-calibration
criterion above gives a finite existential semialgebraic test: quantify
`α,β>0`, use the P102 projected interval endpoints for each column, and
apply the common-tie or strict two-inequality test. The endpoint formulas
are rational on finitely many branches; clearing denominators that are
declared positive gives a finite semialgebraic formula. This is an exact
decision statement in principle, although it is not itself a compact
quantifier-free certificate or a general closed threshold. The supplied
candidate scope did not provide a separate executable proof of such a
quantifier elimination.

**Nominal common-calibration family: corrected reciprocal branch.** Let
`a,b,u,h>0` be the nominal `x` ratios for windows `1,2,3,4`, on a common
line with positive intercept and slope. Let each count have multiplicative
error `d=e^ε` and put `q=d²`, `K=q²=e^{4ε}`. Each same-column ratio can range
over `[r/q,qr]`. The strict attainable-hull upper condition can be reached
when either

\[
K>\frac{u}{\max(a,b)}\quad\hbox{or}\quad
K>\frac{u+h}{a+b}.
\]

The first follows by taking a pure endpoint `aq` or `bq`; the second by
taking the union lower endpoint `u/q` and `a'=aq,b'=bq,h'=h/q` in the
third hull endpoint `a'+b'−h'`. Consequently its infimum is the minimum
of those two thresholds. The reciprocal hull gives

\[
K>\frac{\min(a,b)}u\quad\hbox{or}\quad
K>\frac{1/u+1/h}{1/a+1/b}.
\]

For the second reciprocal option, take `a'=a/q`, `b'=b/q`, `h'=hq` and
compare `1/(uq)` with `1/a'+1/b'−1/h'`; multiplication by `q` yields
`1/u < K(1/a+1/b)−1/h`. Notice that the `1/h` term moves to the numerator
when solved for `K`; it is not subtracted from the denominator. The strict
infimum is therefore

\[
K_* =\max\left\{\min\!\left(\frac{u}{\max(a,b)},\frac{u+h}{a+b}\right),
\min\!\left(\frac{\min(a,b)}u,
                       \frac{1/u+1/h}{1/a+1/b}\right)\right\}.
\]

At `K=K_*`, a strict physical fit is excluded if that contact is the active
open hull endpoint. A full common-ratio tie is separately possible exactly
when `K ≥ max(a,b,u,h)/min(a,b,u,h)`. Under the stipulated positive nominal
calibration, the nominal `C/A=α+βx` ratios have no larger multiplicative
spread than the `x` ratios, so the same spread condition also lets their
closed count bands meet at one common line point. The examples verify
`K_*=17/20` for `(2,3,13/4,1)`, `11/10` for `(2,3,9/2,1)`, and `6/5` for
`(2,3,5,1)`. The first value is below one and thus means the nominal
strict-hull fit already exists at the physical minimum `K=1`; it must not
be reported as a positive required widening. In the second example the
strict contact at `11/10` is excluded, while an all-ratio tie needs
`K=9/2`.

**Review correction.** The frozen candidate already has the correct
reciprocal denominator `1/a+1/b`. My first draft mistakenly inserted
`−1/h`; that draft error is retained as a negative control in the script.
For `(a,b,u,h)=(2,3,1,4)`, the correct reciprocal contact is `3/2`, whereas
the mistaken denominator would give `15/7`. Directly, at `K=3/2` the reciprocal
union edge and the reciprocal hull edge meet:
`1/(u q)=q/a+q/b−1/(h q)`. Strict positive pieces require `K>3/2` for
this branch; `K=2` lies strictly inside. Exact exclusive-action control
values for the latter are `q=√2`, `x1=2/q`, `x2=3/q`, `x4=4q`,
`A1=41/10`, `A2=14/5`, `A4=1`. They give `B1=x1A1>B4=x4A4` and
`B2=x2A2>B4`; additivity gives
`x3=(x1A1+x2A2−x4)/(A1+A2−1)=86/(59q)`, strictly inside the permitted
union band `[1/q,q]`. The reciprocal transformation
`(a,b,u,h)→(1/a,1/b,1/u,1/h)` and exchange `a↔b` leave the corrected
threshold invariant; the script checks both exactly.

## Limits, checks, and reproduction

All signs above use positive ratios and positive calibration coefficients.
The strict inequalities encode nonzero exclusive action in both `A` and
`B`; equality-only hull contacts are limits, not histories. Ratios, `α`,
`β`, `q`, and `K` are dimensionless. Independent positive column gains
cancel from ratios and cannot alter these conditions. The system boundary
includes the measured intersection and union, so omitting the intersection
or equating gains changes the problem. Count errors are independent closed
multiplicative boxes; correlated or wrapped errors are outside scope.

Exact independent controls:

```sh
.venv/bin/python -VV
.venv/bin/python -c 'import sympy; print(sympy.__version__)'
.venv/bin/python experiments/R212/review.py
.venv/bin/python tools/check.py --analytical --pins
```

Environment: Python 3.12.16; SymPy 1.14.0. The review script prints PASS
for the fixed-calibration strict construction, excluded endpoint, common
tie, three nominal controls, reciprocal contact, rejection of the first-draft
sign error, reciprocal invariance, and exclusive-piece exchange. The
full analytical/pin check completed with exit 0: all reported analytical,
historical, findings-index, and gitlink checks passed; no failures. It
reported `PASS analytical workflow (legacy scripts skipped)`, consistent
with analytical mode. No source lab was modified or initialized by this
review.

**Assessment.** F03 passes under the exact domain above. The nominal F04
family passes as stated in the frozen candidate; the independent reciprocal
control caught and corrected my first-draft denominator sign error. The
general F04 semialgebraic formulation is valid as an existential
criterion but remains without an independently checked quantifier-free
threshold. Other R212 targets, including F01/F02/F05, were not reviewed in
this bounded task.
