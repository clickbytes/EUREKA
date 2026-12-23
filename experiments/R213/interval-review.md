# Independent review · variable ratio boxes and measured intersection

## Scope and conclusion

I checked both [P104, hidden common part](../../papers/P104/paper.tex) and [P104, measured common part](../../papers/P104/paper.tex), against `experiments/R213/share.py`. The model domain is fixed `0 < r < 1`, at least two constituents, closed finite positive ratio boxes, positive exclusive A and B actions, and linear inclusion–exclusion. The intersection ratio is free in the first case and constrained to a closed interval in the second. Under these assumptions I found no counterexample. Both formulations preserve strict endpoints correctly in the rational controls below.

## Variable constituent boxes, unmeasured intersection

Normalize union A-action to one. The intersection has A-action `r`; constituent A-actions `w_i` satisfy `sum(w_i)=W=1+(n-1)r` and `w_i>r`. Let `c>0` be intersection B-action and `z_i>c` constituent B-actions. Ratio boxes impose `l_i*w_i <= z_i <= H_i*w_i`, and the union ratio is `u=sum(z_i)-(n-1)c`.

For fixed `c`, the least weights compatible with the upper ratios are `max(r,c/H_i)`. Their sum must be strictly below `W`, so the limiting common-B capacity `C_H` solves `sum max(r,C_H/H_i)=W`; feasible c has `0<c<C_H`. Sorting `X` increasingly, its active-set roots are

```text
C_X = min_k (1+(k-1)r) / sum_{i=1}^k 1/X_(i).
```

At ties adjacent active-set formulas agree. For equal X and `r<1`, the minimum is uniquely at `k=n`.

The upper union value is a supremum: `z_i <= H_i*w_i`, `c>0`, and the free excess `1-r` in the weight sum is optimally assigned to a largest `H_i`. Hence `high=r*sum(H_i)+(1-r)*max(H_i)`. Positive c excludes equality, including when all upper ratios tie.

For the lower value, the closure problem is piecewise linear in `c,w_i`. Its active faces are `c=l_i*w_i`; eliminating those weights gives `C_l`, `r*max(l_i)`, and `r*S_p(l)-(p-1)*C_H` for `2<=p<=n`, where `S_p` is the sum of the p largest lower ratios. Taking their maximum gives the claimed sharp infimum. The p-term is forced by the `p` exclusive actions with largest lower ratios: their mandatory weights exceed r, while inclusion–exclusion subtracts the common c only `p-1` times. Since feasible c is strictly below `C_H`, these are limiting, not attained, constraints.

The strict feasible action region is convex, and u is linear on it, so its image is an interval. The infimum and supremum are excluded by positive exclusivity and/or `c>0`; every interior value is attained. Therefore its intersection with a closed union box `[l_u,H_u]` is nonempty exactly when `low < H_u` and `high > l_u`.

Rational controls in `interval-review.py` include:

- n=2, exact ratios 2 and 3, r=1/2: `C_l=C_H=9/5`, lower infimum `9/5`, upper supremum `4`. Interior witness `w=(9/10,3/5)`, `c=7/5`, `z=(9/5,9/5)` gives `u=11/5`; all `w_i>r` and `z_i>c`.
- n=3, all constituent ratios exactly 1, r=1/2: `C_l=C_H=2/3`, interval `(2/3,2)`. Witness `w_i=z_i=2/3`, `c=1/2` gives `u=1`. This checks the all-tied degeneracy.
- Capacity active-set tie, constituent permutation invariance, and exact open union-box contacts.

## Measured intersection interval

When the measured intersection ratio is in `[d,e]`, its common B-action satisfies `r*d <= c <= r*e`. Feasibility first requires `r*d < C_H`; equality would leave no positive slack for the strict exclusive B-actions. For fixed feasible c, the lower and upper closure envelopes given in [P104, measured common part](../../papers/P104/paper.tex) follow by allocating weights from their respective minimum profiles `max(r,c/H_i)` and `max(r,c/l_i)`; any remaining weight is assigned to the ratio extreme that minimizes or maximizes u. Taking extrema over `c` in `[r*d,r*e]` yields the stated candidates: the lower envelope includes `r*d`, `C_l`, `r*max(l)`, the p-largest-l terms using `min(C_H,r*e)`, and `F_l(r*e,min(l))`; the upper envelope is `F_H(r*d,max(H))` because it decreases with c.

The endpoint flags in `share.py` match the equality cases. `r*d < C_H` is strict. The high-side equality at `c=r*d` is admitted only if all `H_i` tie, since then the maximal upper ratio can be realized without pushing any constituent weight onto an excluded `w_i=r` face. The low-side `F_l(r*e,min(l))` equality is admitted only if all `l_i` tie; if `r*e >= C_l`, the separate strict `C_l` comparison governs the minimum instead. All remaining lower candidates are strict. The interval clipping logic ANDs these affine comparisons and leaves r=0 and r=1 open.

Exact check 1 uses n=2 exact ratios `(2,3)`, union ratio `9/2`, and intersection ratio `1/4`. It recovers `(6/7,10/11)` with both endpoints open, matching the independent mixture construction: lower and upper endpoint would require a zero mixture weight. `r=8/9` is a strict feasible witness.

Exact check 2 uses two exact constituent ratios equal to 1, union box `[2/3,1]`, and exact measured intersection ratio 2. Additivity forces `u=1-r`. Strict exclusivity requires `w_i>2r` while `w_1+w_2=1+r`, so feasibility requires `r<1/3`; the routine returns `(0,1/3)`, open at both ends. At `r=1/3` the required exclusive B-actions reach equality and are forbidden. This checks a degenerate equal-ratio case where the upper endpoint is set by measured intersection positivity.

## Reproduction

Run from the repository root:

```sh
python experiments/R213/interval-review.py
```

Output:

```text
PASS R213 exact interval controls: degenerate n=2 and n=3 boxes
PASS R213 capacity ties and constituent permutation
PASS R213 open union-interval endpoint tests
PASS R213 measured-h exact reduction and open endpoints
```

The checks use Python's standard-library `Fraction`; no simulation or additional dependency is involved. They verify exact controls and endpoint flags, not physical validity of the model premises.
