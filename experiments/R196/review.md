# R196 · Independent hand review

2026-12-23 · [Plan](PLAN.md) 5c50c88 · [Run record](RUN-001.md). The common multiplier changes local rates at fixed proper-time measure. No material response or clock coupling is inferred from this assumption.

**F01 · Pass.** Ratios of simultaneous normalized rates cancel λ. Integrated B/A equals m = ⟨λx⟩/M for M = ⟨λ⟩ > 0. Subtracting ⟨x⟩ leaves the covariance divided by M. Zero covariance with x alone need not remove bias for x².

**F02 · Pass.** The integral of λ/(TM) gives strictly increasing fractional labels. Replaying in that order with constant multiplier M preserves all totals for responses λ f(x). This changes the dwell lengths, not the order of states. Strictly positive weights give exactly the same null sets as ordinary proper time, so zero variance implies constancy almost everywhere. Isolated jump values remain invisible.

**F03 · Pass.** The difference between the extremal fraction and the chord bound equals (M−√(uℓ))²/[M(u−ℓ)] for ℓ < u. At M = √(uℓ) the chord is strict away from the endpoints. Equality therefore requires edge multipliers almost everywhere, with x at b when λ > M and at a when λ < M for positive bias, and reversed for negative bias. Either collapsed band gives zero shift.

**F04 · Pass.** The displayed high-state count share 4p/(1+3p) gives shift 3p(1−p)/(1+3p), vanishing at p = 0,1 and reaching 1/3 at 20 of 60 seconds. At p = 1/5 swapping the two states preserves all three totals T(8/5,8/5,2), while the two ordinary means differ by 3/5. For u/ℓ = 1+ε the sharp fraction is ε/(√(1+ε)+1)², with initial slope 1/4.

**F05 · Pass with a distinction.** Independent factors (1,1,2) at x = 1 give apparent variance 1. This violates the shared-law variance cap 1/4 on [1/2,3/2]. The stronger example in [check.py](check.py) uses (1,1,5/4), exactly mimicking equal times at the two edges with a shared unit factor. Conversely (1,1/x,1/x²) hides variation on [1/2,1] even with factors restricted to [1,4]. Synchronous corrected increments, rather than total counts and a separate multiplier history, supply the missing association.

Exact replay `.venv/bin/python -B experiments/R196/check.py` passed. The [construction](construction.md) calls the mean multiplier m, corresponding to M in the run record.
