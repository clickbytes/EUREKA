# R213 independent solver challenge · `common.py` and `share.py`

## Scope and method

Reviewed `experiments/R213/common.py` against [P104, hidden common part](../../papers/P104/paper.tex) and
`experiments/R213/share.py` against [P104, measured common part](../../papers/P104/paper.tex). These are proposed
F04/F05 mathematical scopes. The solvers assume positive finite closed ratio
boxes after calibration projection; the common-calibration line feasibility
itself is upstream of these two functions. No source was changed.

For `common.interval_fit`, the central box argument is sound under that
precondition: the vertex is increasing in every constituent ratio and
decreasing in `h`, so the global hull infimum is the minimum of the smallest
constituent lower endpoint and the vertex at all lower endpoints / largest
`h`; the supremum is the maximum of the largest constituent upper endpoint
and the vertex at all upper endpoints / smallest `h`. The product box is
connected and the vertex continuous, so its attainable union set has the
corresponding open extrema unless a common-ratio tie is possible. The fast
path checks precisely that tie by intersecting all constituent, union and
intersection ratio intervals. `vertex`'s alternate formulas
`D=1+sum max(0,h/x_i-1)` and
`N=h+sum max(0,x_i-h)` preserve the signed `-(n-1)h` term. I found no sign
or endpoint defect in this scope.

For `share.share_interval`, I checked the linear row signs against the
proposed fixed-`r` extrema. `caps(high)` enumerates the active-set affine
pieces of `C_H`; strict rows against each piece preserve the min in `C_H`.
The no-intersection upper condition is
`U > r*sum(H_i)+(1-r)*max(H_i)`, correctly a strict supremum because `h>0`.
With measured `[d,e]`, `c=rd` is the minimum possible common B amount;
`C_H>rd` is needed for positive local excess, and the per-cap rows enforce
it for every active branch. The strictness exceptions on lower/upper union
contacts occur only when the relevant constituent endpoints all tie, as
specified by the scope. `share_interval` starts from the open physical
domain `0<r<1`, combines affine half-lines without reversing strictness,
and rejects an empty or excluded singleton via `Interval.contains`.

## Exact comparison with R212

I compared `share_interval` to R212's independent five-variable exact
projection `overlap.projected_share` on all 1,512 products with two
constituent boxes, union box, and optional intersection box, with each
endpoint chosen from `{1/2,1,2}` and each box ordered. Every returned
`Interval` (including endpoint-closed flags) matched exactly. This includes
equal endpoint boxes, duplicated caps, empty feasibility cases, and contacts
at the open `r=0,1` boundaries.

Additional exact cases, all matching R212:

| Constituent boxes | Union box | Intersection box | Returned interval for `r` |
|---|---|---|---|
| `(2,2),(3,3)` | `(11/5,11/5)` | unmeasured | `(0,11/15)` |
| `(2,2),(3,3)` | `(11/5,11/5)` | `(1,1)` | `(0,1/10)` |
| `(2,2),(3,3)` | `(11/5,11/5)` | `(1/4,2)` | `(0,1/5)` |
| `(1,2),(2,4)` | `(3/2,5)` | `(1/4,2)` | `(0,1)` |

These are corrected first-channel common fractions. For example in the first
row, R212's unmeasured-intersection exact equations produce the same strict
upper endpoint `11/15`; the candidate solver neither closes it nor loses
the limiting `r=0` exclusion.

## Degeneracy review and limits

Repeated high or low ratio endpoints cause several cap lines to coincide,
but taking all of them as strict constraints is equivalent to the required
minimum-cap condition. Equal low endpoints correctly allow a lower contact
only under the stated all-tied exception; analogous treatment holds for
equal high endpoints. Zero slopes are checked separately, including strict
zero intercept rows, so impossible endpoint-only cases are rejected.
`common.vertex` accepts exact rational ties through `max`, and both solvers
reject nonpositive or reversed boxes through `positive_boxes` (or their
local validation).

No mathematical bug was found in the stated box-projection scope. The
comparison does not certify the proposed general-n proofs, the upstream
calibration-line projection, or physical truth. R212 supplies the exact
independent comparison only for n=2; the n>2 result still relies on the
active-set / common-share proof in the proposed scope.

Reproduce the exhaustive n=2 differential check from the repository root:

```sh
PYTHONPATH=experiments/R213:experiments/R212 .venv/bin/python - <<'PY'
from fractions import Fraction as Q
from itertools import product
from share import share_interval
from overlap import projected_share
vals = [Q(1,2), Q(1), Q(2)]
boxes = [(lo, hi) for lo in vals for hi in vals if lo <= hi]
count = 0
for pair in product(boxes, repeat=2):
    for union in boxes:
        for intersection in [None, *boxes]:
            data = (*pair, union) if intersection is None else (*pair, union, intersection)
            assert share_interval(pair, union, intersection) == projected_share(data)
            count += 1
print('matched', count)
PY
```

Full result: `matched 1512`, exit status 0, no failures.
