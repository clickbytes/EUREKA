# R199 · Independent analytical review

Reviewed the [plan](PLAN.md), [run](RUN-001.md), [construction](construction.md), [source audit](sources.md) and [controls](check.py). The first derivation and the three-window challenge preceded review of the draft. The triple was supplied during execution. All five targets pass within the stated model.

## F01 · Units and freedom

Hz/J times J s gives cycles. Absorbing the dimensionless common gain into each integral in the construction changes neither weight. Starting with any positive pair, choose the mixed calibration freely, recover the other two by division and realize both actions with positive constant energies in each independent window. This uses unconstrained energies and no extra duration, trajectory or calibration information. For B = kA, C/A must have a single value h. Every split α = h−kβ with 0 < β < h/k works, including one window. Distinct B/A values determine both coefficients but do not guarantee either sign.

## F02 · Closed boxes

The line segment joining the two opposite pure corners sweeps the entire interval of weighted sums. A common point with the mixed interval suffices because every simultaneous choice in the box is allowed. At zero sum width positive coefficients force both pure widths to vanish. In the nonuniform control, summing the two upper constraints gives 3s ≤ 6 and the first lower bound gives s ≥ 2. Thus α = β = 1. In the last window the fraction (5−2)/(8−2) = 1/2 produces (2,3,5). This construction would need revision for correlated measurement errors.

## F03 · Joint feasibility and threshold

All scale denominators remain positive on [0,1]. Comparing each lower scale bound with each upper one gives precisely the affine cuts in the run. A zero slope either rejects outright or adds no restriction. After rejecting an empty intersection, its midpoint works unless the intersection is a singleton at 0 or 1. The endpoint cases lose β or α respectively.

For uniform errors, at fixed t the smallest q balances s max d and 1/(s min d). Hence q² = max d/min d. Between affine crossings the derivative of this ratio has constant numerator over a positive square. Identical functions, parallel lines and flat optima are safe because the final feasibility test intersects all cuts again at the minimum. For columns (1,2,1), (2,4,4) the two functions are proportional with ratio 2 throughout. Checking only the listed minimizing points for interior membership would wrongly reject equality.

A minimal rejecting family of four or more windows would supply one positive witness per omitted window. A linear dependence of their augmented vectors gives two disjoint convex combinations with the same value. Every window contains one entire combination and strict positivity survives averaging. This proves the three-window bound without closure. The triple's pairs fit with (1,1), (5/4,3/4), (2,1/2) in order 12,13,23. Writing Hⱼ = α + jβ, the identity 2H₂ = H₁ + H₃ imposes 6/q ≤ (11/2)q. Equality at q² = 12/11 gives α = 5q/4 and β = 3q/4, both positive. Pairwise testing alone therefore fails.

## F04 · Excluded contact

The nominal ratio H₂/H₁ = 1+t is strictly between 1 and 2. Its lower allowed value 5/(2q²) reaches 2 when q² = 5/4. The only relaxed contact then has α = 0. Above contact the proposed s = 2q, t = 5/(4q²) gives lower and upper slacks (4q²−5)/(2q) and (6q²−5)/(2q) in the second window. The alternative row (2,3) fits unit coefficients exactly. Equal ranks and identical pure-row rectangle contrasts fail to separate the two cases.

## F05 · Calibration and exposure

Known unit weights need q ≥ 5/3, attained by scaling both second-window pure counts up by √(5/3) and its mixed count down by that factor. An unrestricted mixed multiplier per independent window instead fits at zero error. For a union, positive underlying action weights force the pure ratio strictly between 1 and 2 in the example, ruling out 3 regardless of mixed gain. Neither an arbitrary overlap test nor kinematic identification follows.

## Replay

From the repository root, `.venv/bin/python -B experiments/R199/check.py` exited 0 with `R199 F01–F05: count boxes, strict and attained thresholds, triple and union PASS`. These are exact checks of selected controls. The general claims rely on the arguments above. No unresolved mathematical issue found.

## F02 follow-up · Corner correction

The earlier control admits (1,5,6) at the upper end of [5,6]. My initial review checked the diagonal witness and missed the script comment overstating its necessity. The revised run, exact test and P101 page 2 agree. Under the forced unit weights the four pure corner sums 2, 4, 6, 8 all miss [5,11/2], while λ = 1/2 still yields (2,3,5). The edge choice (1,4,5) also fits. This excludes a test restricted to pure corners and leaves the interval proof unchanged. The revised `.venv/bin/python -B experiments/R199/check.py` passed again.
