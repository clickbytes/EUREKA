# Independent projection review · exact inequalities and interval reconstruction

## Scope and model domain

Inspected `experiments/R212/overlap.py`, principally `projected_share`, `reduce_rows`, and `eliminate`. This review treats the two-channel positive additive action model as stipulated: for two windows, their union, and their shared intersection, both action components add by inclusion–exclusion; all four actions are positive; each exclusive action component is strictly positive; and the corrected ratios are measured in closed, finite, positive intervals. The calibration is fixed during projection. This is a feasibility review under those premises, not evidence for the clock response model.

Normalize corrected (A_3=1). Let (r=A_4/A_3), (w_i=A_i/A_3), (z_i=B_i/A_3), and (c=B_4/A_3). Then

\[
w_1+w_2=1+r,\quad 0<r,\quad w_1>r,\quad w_2>r,\quad c>0,\quad z_1>c,\quad z_2>c.
\]

The ratio boxes impose (a w_1\le z_1\le A w_1), (b w_2\le z_2\le B w_2), (u\le z_1+z_2-c\le U), and, when measured, (hr\le c\le Hr). Eliminating (w_2=1+r-w_1) gives exactly the rows in `projected_share`; in particular the two strict exclusive-B constraints and both closed intersection bounds have the expected signs.

## Exact hand witness and strict endpoints

For the degenerate measured boxes

\[
a=2,\quad b=3,\quad u=\frac92,\quad h=\frac14,
\]

the independently derived fixed-ratio result in `share-review.md` gives the open feasible interval

\[
\frac67<r<\frac{10}{11}.
\]

At the lower endpoint, the mixture equation requires the strict constituent mixture (w=b=3); at the upper endpoint it requires (w=a=2). Both are excluded because the mixture weights for the other exclusive portion would be zero, contradicting positive exclusive action. Thus both endpoints must remain open.

An exact interior construction is (A_4=1), (A_1=A_2=17/16), so (A_3=9/8) and (r=8/9). Let (B_4=1/4), (B_1=17/8), and (B_2=51/16). Then (B_1/A_1=2), (B_2/A_2=3), and (B_3=B_1+B_2-B_4=81/16), giving (B_3/A_3=9/2). All four exclusive A/B differences are positive. After normalization by (A_3), this supplies a rational witness for the algorithm’s interior point.

The routine returns `(6/7, 10/11)` with both flags open; `contains(6/7)` and `contains(10/11)` are false and `contains(8/9)` is true. Replacing the measured intersection ratio by (h=1/2) returns `None`, consistent with the strict constraints.

With the intersection unmeasured, the same (a,b,u) gives (3/4<r<1). The three-box branch returns exactly those open endpoints, confirming that omitting the fourth box leaves (c>0) free and does not accidentally admit (r=1).

## Elimination and endpoint audit

`reduce_rows` divides by the positive magnitude of the first nonzero coefficient, so it preserves inequality direction and strictness. Rows with identical normalized left sides retain the tighter right side; at equal bounds a strict row correctly dominates a weak row. Constant rows correctly reject (0<0) and accept (0\le b) for (b\ge0).

In `eliminate`, normalized leading coefficients are (-1) and (+1). Pairing a lower and upper bound adds their remaining coefficients and bounds; the resulting comparison is strict exactly when either source comparison is strict. This is the correct projected condition, including ties. Four eliminations reduce the five-variable system to the final one-variable constraints. Their normalized coefficients are (-1) or (+1), as assumed by the endpoint dictionary. The final midpoint containment check rejects an empty or malformed interval and permits a singleton only if its endpoint flags actually allow it.

I found no counterexample in the inspected strict-boundary logic or interval reconstruction. No simulation or new dependency was used.

## Reproduction

Run from the repository root with the existing Python environment; only the standard library is needed for these exact controls.

```sh
python - <<'PY'
from fractions import Fraction as F
from experiments.R212.overlap import projected_share
boxes=((2,2),(3,3),(F(9,2),F(9,2)),(F(1,4),F(1,4)))
i=projected_share(boxes)
assert (i.low,i.high,i.low_closed,i.high_closed)==(F(6,7),F(10,11),False,False)
assert not i.contains(F(6,7)) and i.contains(F(8,9)) and not i.contains(F(10,11))
assert projected_share(((2,2),(3,3),(F(9,2),F(9,2)),(F(1,2),F(1,2)))) is None
u=projected_share(((2,2),(3,3),(F(9,2),F(9,2))))
assert (u.low,u.high,u.low_closed,u.high_closed)==(F(3,4),F(1),False,False)
print('PASS R212 projection strict measured endpoints and exact witness')
print('PASS R212 projection unmeasured-intersection endpoints')
PY
python experiments/R212/actions.py
python experiments/R212/share-review.py
```

Full output:

```text
PASS R212 projection strict measured endpoints and exact witness
PASS R212 projection unmeasured-intersection endpoints
PASS overlap action inclusion-exclusion and positivity
PASS strict ratio hull construction: a=2, b=3, h=1, u=23/8
PASS both exact inverse-h exterior branches and unmeasured-h interval
PASS normalized-A3 unmeasured r interval and positive reconstruction
PASS measured-intersection r interval, endpoint exclusion, and witness
PASS free positive gains fit; equal-gain affine control rejects
PASS R212 unmeasured-intersection exact controls
```

## Suggestions

Add the exact measured and unmeasured endpoint assertions above to the maintained controls so they exercise `projected_share` itself rather than only the separately derived formulas. A useful additional control would permute the first two boxes and check that the returned interval is unchanged; the mathematical model is symmetric under swapping the exclusive windows. Keep the four-box input validation and strict endpoint flags visible in those tests.
