# Independent review · R160 timing and speed design

## Result

The exact algebraic timing derivative and nominal-node alias in `timing.py` check out. I independently verified the alias by evaluating the true linear law at the actual third node: for `Y(r)=2+8r`, `r_actual=49/100` gives `148/25`; treating it as `r_nominal=1/2` in the three-node estimator returns `−16/3 J` apparent curvature. This is a valid timing-label counterexample.

There is an arithmetic inconsistency in `timing.md`: its prose labels the witness `Y(r)=10−2+8r`, which is `8+8r`, but then says the third reading is `148/25`. Under the stated actual node that law gives `298/25 J`. The script instead uses `2+8r`, matching `148/25`. Since adding a constant does not affect the curvature estimator, the false curvature remains `−16/3 J`; align the prose with the script or update the reading.

## Timing sensitivity

Holding `Q,E,Δp` fixed while varying `v`, `r(v)=√(1−v²/c²)` and `Z=(Q+vΔp−E)/(1−r)` yield

`dZ/dv = [Δp−Zv/(c²r)]/(1−r)`.

The identity correctly includes both the direct `vΔp` dependence and the change in denominator through `r`; differentiating only one axis would be wrong. The denominator becomes small near rest, so a uniform finite-error bound needs a speed interval separated from zero plus bounds on the numerator/parameters. If timing error also changes the measured `Δp` or `E` themselves, this fixed-record derivative does not cover those channel effects; a measurement-time model is required. The document appropriately does not claim a joint timing bound.

## Exact checks and caveat

`python experiments/R160/timing.py` passes. It prints the exact interpolation error rows, whose L1 gains are `200`, `100`, `400/3`, and `400` for the four leave-one-out triples. The first is consistent with `|δj|≤200η`; with `η=0.01 J`, this is `2 J`, not the separate text claim `250η`. The script's comment says timing contribution is evaluated from the derivative, but the code only checks the derivative identity and computes additive-data rows; it does not calculate a timing-error bound. The prose correctly states that no timing bound is supplied.

I found no further algebraic error in the common momentum-zero cancellation: independent signed readout errors and unmatched signed support terms survive the reversal difference as stated. This review is a symbolic consistency check, not an assessment of an actual instrument or support boundary.
