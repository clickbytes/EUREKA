# R193 · Independent hand review

2026-12-23 · [Plan](PLAN.md) 2d3d041 · [Run record](RUN-001.md). I derived the tests and thresholds before reading the draft. The review concerns compatibility of a constant profile under one unrestricted common gain and a Cartesian product of raw-channel uncertainty intervals.

**F01 · Pass.** Intersect the log-temperature band with the exact endpoint requirement first. Unequal prescribed endpoints rule out a constant at every finite tolerance. For a surviving t, the largest lower intercept must not exceed the smallest upper intercept. Equality is feasible. In the exponentiated controls the fitted intercept exp(h) denotes the combined scale gT/(1 s). The physical gain is exp(h)(1 s)/T.

**F02 · Pass.** For kⱼ > kᵢ, comparing opposite interval edges gives (lⱼ−uᵢ)/(kⱼ−kᵢ) ≤ t ≤ (uⱼ−lᵢ)/(kⱼ−kᵢ). This also works for negative exponents. Ties compare intervals directly. With one channel any permitted t fits. With all exponents equal, even a singleton band cannot overcome disjoint raw intervals.

**F03 · Pass.** The minimum tolerance at fixed t is half the residual range. For unknown t, pairwise intersection of the band and all projected intervals suffices in one dimension. Both pair orders in the [independent derivation](tolerance.md) produce exactly the absolute numerator in the run record. For readings 1 and 2 s and powers 0 and 1, clipping z at 3/2 leaves log spread ln(4/3). Repeated powers instead give ln 2. Reciprocal ratios preserve the spread if the shared reference is retained, including its zero residual relative to itself.

**F04 · Pass.** Put H = ln(11/8). For powers 0,1,3 the residuals include 0, −t and H−3t, so their range is at least max(t,H−2t) ≥ H/3. At t = H/3 the fourth residual ln(9/8)−2H/3 lies strictly between −H/3 and 0. Thus ε = H/6 is attained with h = −H/6. With unit endpoints t = 0 and the range is H, so ε = H/2 and h = H/2. For the shared-reference challenge B would need two different values at t = 0. Without those endpoints, setting B = √(9/8) s and z = √(9/8) satisfies both nonconstant-in-exponent ratios with a single constant temperature.

**F05 · Pass.** Independent channel gains can mimic these readings, but that changes the calibration premise. The [source audit](sources.md) also gives the stronger negative control (1,1,1,2) s at zero error. The first three readings force zero variance, so no history in the stated model can generate the fourth. Rejection of the null alone does not establish a varying solution or the order of events.

Exact replay `.venv/bin/python -B experiments/R193/check.py` passed. No material corrections required. The tolerances are absolute log errors on individual readings, without a probability interpretation.
