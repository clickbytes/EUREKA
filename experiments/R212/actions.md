# R212 independent action review · F01, F02, F05

**Scope.** This note checks the action algebra, positivity and selected exact
controls for the frozen R212 question. It treats the three clock responses in
[P102 rev. 1](../../papers/P102/paper.tex) as stipulated model premises. It
does not validate those response laws as physical laws.

## Source and symbol audit

The upstream derivation is EUREKA P102 rev. 1, whose execution is pinned at
`22f17e2`. The named external
comparison input is SPECIAL-THEORY-OF-OBJECTIVITY at
`27f8d868ed16cc121bd908dd641cb5859611d6a4`. The latter is not an input to
these action identities: R212 uses no formula from that repository. Its
working tree was read only. The review baseline was EUREKA
`b781418b03147822b197d7ba7e2c2190d3abc5f5` on `research/R212-overlap`.

For pairwise disjoint nonempty finite proper-time sets `E1`, `E2`, and `I`,
write their integrated positive energy actions as
`(L_E1,V_E1)`, `(L_E2,V_E2)`, and `(L_I,V_I)`. The measured windows are
`W1=E1∪I`, `W2=E2∪I`, `W3=E1∪E2∪I`, and `W4=I`. All `L,V` have units J s;
the model's energy scales `Λ,v` are in J and proper time is in s. The
unwrapped counts `A,B,C` are cycles (dimensionless), because P102 stipulates
stable response factors in Hz/J multiplying actions. The factors
`α=ρ_C/ρ_A`, `β=ρ_C/ρ_B` and each readout gain are positive and dimensionless.
Thus `C=αA+βB` is dimensionally consistent. `x=B/A`, `y=C/A` and all
normalized ratios below are dimensionless.

The system boundary is the four windows and the stipulated readouts. Gains
multiply after action integration. A common frame is assumed for the
proper-time partition and its positive energy scales; no frame conversion,
clock synchronization rule, duration substitution, wrapped-count rule,
correlated-error law or additional response law enters this review. A
positive finite duration and positive energy on each of `E1,E2,I` make each
constituent action component strictly positive. The resulting equations are
conditional on these premises; they alone do not identify nature's response.

## F01 · signed inclusion–exclusion and positivity

Additivity over the disjoint sets gives, separately for both action
components,

```text
L1 = L_E1 + L_I       V1 = V_E1 + V_I
L2 = L_E2 + L_I       V2 = V_E2 + V_I
L3 = L_E1 + L_E2 + L_I   V3 = V_E1 + V_E2 + V_I
L4 = L_I              V4 = V_I
```

Therefore

```text
L3 = L1 + L2 - L4,     V3 = V1 + V2 - V4,
L1-L4 = L_E1 > 0,      L2-L4 = L_E2 > 0,
V1-V4 = V_E1 > 0,      V2-V4 = V_E2 > 0.
```

The signs are fixed by the overlap: subtract the shared intersection once
from the sum of the two measured windows. The union action itself remains
positive because it is the sum of three positive segment actions. This
identity is sufficient to construct the three segments at the action level:
choose any positive finite durations and constant positive energy scales
whose products give the six segment actions. It is not a duration-addition
claim about separate clock calibrations.

Under P102's counts `A_j=ρ_A g_j L_j`, `B_j=ρ_B g_j V_j`, and
`C_j=ρ_C g_j(L_j+V_j)`, define `r_i=g_3/g_i>0`. The action equations imply
`N3=r1*N1+r2*N2-r4*N4`, componentwise, where `r4=g3/g4`. There is generally
no unweighted observed-count inclusion–exclusion under free gains. Dividing
each row by its positive `A_j` removes that row's gain from the within-row
ratios; the union relation must still retain the positive action weights.

## F02 · ratio hull and exact construction

Let `a=x1`, `b=x2`, `u=x3`, `h=x4`, with `x_j=B_j/A_j`. Normalize the
gain-corrected intersection action to `A4=1`, hence `B4=h`. To keep both
exclusive actions positive, write for `i=1,2`

```text
A_i = m_i+t_i,       m_i=max(1,h/x_i),       t_i>0,
B_i = x_i A_i.
```

Then `A_i>1` and `x_i A_i>h` exactly, so both exclusive `A` and `B`
components are positive. Inclusion–exclusion yields

```text
D = m1+m2-1 > 0,
c = (m1*a + m2*b - h)/D,
u = (t1*a + t2*b + D*c)/(t1+t2+D).
```

All three weights are strictly positive. As `t1,t2` range over positive
values, `u` lies in the relative interior of the convex hull of `a,b,c`;
when these are not all equal this is exactly
`min(a,b,c)<u<max(a,b,c)`. Conversely every point strictly between those
endpoints is constructible: choose positive weights on all three vertices
with the desired barycenter, then set `t1,t2` equal to the first two weights
after a common positive rescaling and choose the scale so the third weight
is `D`. Thus the test is strict. The only all-equal case is
`a=b=h=u`; it is constructible, for example with `A1=A2=2` and positive
exclusive parts. Equality at a nontrivial hull endpoint would require a
zero weight and is excluded by a vanishing exclusive action.

The frozen review scope also gives the useful exterior inversion. If
`u>=max(a,b)`, then feasibility is equivalent to `h<a+b-u`; if
`u<=min(a,b)`, it is equivalent to
`1/h < 1/a+1/b-1/u`. These inequalities are strict for the same positivity
reason. If `h` is unmeasured and can be any positive value, feasibility is
equivalent to `ab/(a+b)<u<a+b`, an open interval; its endpoints would need a
zero or infinite limiting constituent contribution and are not attained.
These are action-ratio results, not bounds on proper-time durations.

The local exact witness in [actions.py](actions.py) uses
`a=2,b=3,h=1,m1=m2=1,t1=2,t2=5`, giving `c=4` and `u=23/8`, strictly
inside `(2,4)`. It verifies both inclusion–exclusion identities and all
four strict exclusive-component inequalities with rational arithmetic.

## F05 · equal known gains versus free gains

When all four known column gains are equal, direct count inclusion–exclusion
is valid in each column:

```text
A3=A1+A2-A4,   B3=B1+B2-B4,   C3=C1+C2-C4.
```

For interval observations this must be imposed jointly with positive
`α,β` and `C_j=αA_j+βB_j`, using the same latent counts in all equations.
Separate row-sum feasibility is insufficient. These equations are affine
equalities plus the scaled interval bounds; once `α,β` are fixed, the count
constraints are linear. The scaled variables in P102's equal-gain section
preserve the same joint latent readings.

An exact contrast uses the positive segment pairs
`E1=(1,1)`, `E2=(1,2)`, `I=(1,1)` in J s and `α=β=1`. The four unscaled
action pairs `(L,V)` are `(2,2),(2,3),(3,4),(1,1)`; all four exclusive
components are positive. Choose gains `(1,1,2,1)`. The measured triples
`(A,B,C)` are then `(2,2,4),(2,3,5),(6,8,14),(1,1,2)`. They satisfy each
row's stipulated positive calibration and admit a free-gain action
reconstruction, but `A3=6` differs from the equal-gain requirement
`A1+A2-A4=3` (also `B`: 8 versus 4, and `C`: 14 versus 7). Thus the free
gain fit is rejected by the known-equal-gain submodel exactly at zero error.
The control tests a gain restriction, not a physical theory.

### Stronger inverse comparison: recoverable intersection scale

Normalize corrected `A3=1`, put `r=A4/A3`, `w_i=A_i/A3` for `i=1,2`,
and order `a=x1<=b=x2`. F01 gives `w1+w2=1+r`. Strictly positive
exclusive `A` actions are equivalent to `r<w1<1` and `r<w2<1`; in
particular `w_i` lie in `(0,1)` and their sum exceeds one. Write
`u=x3=a*w1+b*w2-h*r`. Then `h>0` is exactly `a*w1+b*w2>u`, while
strictly positive exclusive `B` actions are exactly `u>a*w1` and
`u>b*w2`. These last inequalities give

```text
0 < w_i < min(1,u/x_i),     w1+w2>1,     a*w1+b*w2>u,
r=w1+w2-1.
```

The proposed unmeasured-intersection range follows from this open rectangle:

```text
max(0,(u-b)/a) < r < min(1,u/a)+min(1,u/b)-1.
```

An empty interval means no positive reconstruction. For the lower edge,
`r>0` is required by `A4>0`; if `u>b`, the largest possible weighted sum
at fixed `r` approaches `b+a*r` as `w2` approaches 1, so strict
`a*w1+b*w2>u` requires `r>(u-b)/a`. If `u<=b`, that condition is already
attainable for every positive `r` below the upper edge by taking `w2` close
to its cap and `w1>0`. The upper edge is the sum of the two strict caps
minus one. Conversely these inequalities let one choose an interior pair
with the required sum and weighted sum; then `h=(a*w1+b*w2-u)/r>0`, and the
two exclusive `B` actions are positive by the strict caps. This establishes
the proposed interval, including its endpoint exclusions.

For `(a,b,u)=(2,3,9/2)`, this gives `3/4<r<1`. One exact interior
reconstruction is `w1=9/10`, `w2=39/40`, `r=7/8`, `h=9/35`. It has
`w1+w2=1+r`, `2*w1+3*w2=189/40>9/2`, and both `w_i<1`; also
`u>2*w1` and `u>3*w2`. Thus the intersection is positive and all four
exclusive action components are strict.

With a measured `h`, let `m1=max(1,h/a)`, `m2=max(1,h/b)`,
`D=m1+m2-1`, and `v=(m1*a+m2*b-h)/D` as in F02. Normalizing `A3=1`
gives `lambda=D*r` and

```text
u=lambda*v+(1-lambda)*w,    0<lambda<1,
```

where `w` is a strict mixture of `a,b` (`a<w<b` if `a<b`), or `w=a=b`.
This checks both the sign and scale of the `lambda` relation. In the example
`(a,b,u,h)=(2,3,9/2,1/4)`, `D=1` and `v=19/4`. Solving for `lambda` at
the two excluded mixture contacts gives `6/7` for `w=b` and `10/11` for
`w=a`; hence the exact allowed interval is `6/7<r<10/11`. The rational
witness `r=8/9`, `w=5/2` gives
`u=(8/9)(19/4)+(1/9)(5/2)=9/2`. It is realized with `A4=1`,
`A1=A2=17/16`, so `A3=9/8` and `r=8/9`; `B4=1/4` and the constituent
ratios are 2 and 3. Both `A_i>A4` and `B_i>B4` hold. The endpoint contacts
would make one of the positive mixture weights zero, so neither equality is
admissible.

The measured interval `(6/7,10/11)` is narrower than the unmeasured
`(3/4,1)`. It reflects the additional fixed intersection ratio and its
positive action contribution; the comparison does not imply a measured
intersection always narrows every possible instance by these numerical
amounts.

## Reproduction

Environment: Python 3.12.16; SymPy 1.14.0. SymPy is not used by the exact
control. Run from the repository root:

```sh
.venv/bin/python -V
.venv/bin/python -c 'import sympy; print(sympy.__version__)'
.venv/bin/python experiments/R212/actions.py
```

Full result (exit status 0):

```text
Python 3.12.16
1.14.0
PASS overlap action inclusion-exclusion and positivity
PASS strict ratio hull construction: a=2, b=3, h=1, u=23/8
PASS both exact inverse-h exterior branches and unmeasured-h interval
PASS normalized-A3 unmeasured r interval and positive reconstruction
PASS measured-intersection r interval, endpoint exclusion, and witness
PASS free positive gains fit; equal-gain affine control rejects
```

No failures. These checks cover only the stated rational identities and
witnesses, not arbitrary inputs, TeX, source validity or empirical truth.
