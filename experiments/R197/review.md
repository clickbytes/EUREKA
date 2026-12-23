# R197 · Independent hand review

2026-12-23 · [Plan](PLAN.md) 5dbc0f3 · [Run record](RUN-001.md). I derived the tests before reading the draft. The [source audit](sources.md) keeps the assumed clock coupling separate from the mass model. The analysis uses positive rates and separable gains on common proper-time windows.

**F01 · Pass.** L and V have units J s. Multiplication by κ in Hz/J gives cycles, already including window duration. For equal dwells at ratios 1/2 and 3/2, equal Λ gives s = 1. Doubling Λ and v in only the second dwell instead gives s = 7/6. A constant gain on the completed column cannot make that change.

**F02 · Pass.** The oriented cross product equals the positive scale factor times (aᵢbₖ−aₖbᵢ)(sₕ−sⱼ). The pure rows in increasing order and ratios 1,2 give positive sign and W = 2. Interchanging either index pair reciprocates W. If any two coefficient rows are independent, vanishing of every minor forces all s equal. Otherwise all rows are proportional. A two-column factorization forces every third-order minor to vanish.

**F03 · Pass.** With relative effective row factors known, the [inverse](construction.md) recovers both scaled actions. For rows (1,1),(1,2) and calibrated column (1,t) the actions are 2−t and t−1. Thus only 1 < t < 2 fits. Nonnegativity alone would incorrectly admit t = 1 or 2. Check all remaining rows and handle proportional rows separately. Positive per-column solutions suffice for independent windows. Two identical windows must share the same integrated ratio even with different column gains.

**F04 · Pass.** For the rejected table, the mixed row is minus the first plus three times the second. Independence fixes these coefficients uniquely and a negative coefficient contradicts positive gains. The third column in the extended control is the sum of the first two, so the determinant vanishes despite incompatibility.

**F05 · Pass.** The response v²/Λ remains an energy. Three constant-window ratios 1,2,3 produce determinant 2 after removing the positive factors. For a varying ratio, the integrated nonlinear term exceeds V²/L by L times its Λ-weighted variance. A rank-three table therefore challenges the specified linear response and sampling assumptions without requiring a third physical scale.

The chapter draft agrees with these hand controls. Exact replay `.venv/bin/python -B experiments/R197/check.py` passed. No material corrections required.
