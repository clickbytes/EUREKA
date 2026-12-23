# R192 · Independent hand review

2026-12-23 · [Plan](PLAN.md) 2507dc0 · [Run record](RUN-001.md). I reconstructed the strict bounds and existence proof before reading the draft. The controls were visible. These conclusions assume one continuous positive profile, fixed compatible endpoints, exact normalized counts on a common proper-time window and no bound on heating speed.

**F01 · Pass.** With normalized reference rate x, the ratios recover M₂ = Y/X and M₃ = Z/X under the cubic law. Subtracting 3μM₂ and adding 2μ³ yields K. Reject nonpositive readings and apply R191 first. At V = 0 a compatible constant forces K = 0 and Z = μ². The [calibration audit](sources.md) keeps the physical law fixed. At λ = 3/2 its example gives 11/18 for the cubic and 51/52 for the rescaled redundant response. The dimensional third central moment θ₀³K is unchanged.

**F02 · Pass.** The two averaged nonnegative polynomials at the minimizing contacts are K−K₋ and K₊−K. Vanishing would confine the continuous image to two isolated points, contradicting positive variance. A sign check on an asymmetric band gives L = 1/4, R = 1 and V = 3/16. Then 3/32 < K < 39/256. Both bounds can be positive. Zero third moment is neither automatic nor a general symmetry test.

**F03 · Pass.** The limiting laws use supports {−L,V/L} and {−V/R,R}. For 0 < V < LR all nodes are distinct and the four-node moment matrix has nonzero Vandermonde determinant. Interior mixtures have strictly positive weights. The [ramp correction](construction.md) works even for negative cardinal averages. Its bound on ε makes every dwell positive and preserves moments of degrees zero through three exactly. It does not purport to realize either atomic bound.

**F04 · Pass.** In the unit control the moving parts contribute 1/48 to the variance and zero to K. The outer dwell imbalance is 8/72 and the inner imbalance is −16/72. They cancel in the mean and give K = 1/96. Reflection about μ gives the opposite K here because the band and endpoint conditions permit it. The two Z values are 133/96 and 131/96 inside (43/32,45/32). Time reversal preserves all counts but exchanges the endpoints.

**F05 · Pass.** The redundant reading Z = (X+Y)/2 contributes no independent moment. For the control it gives 17/16. Under the cubic law the two opposite sine excursions have K = 0 and Z = 11/8 despite differing time order. Nonzero K is not required for variation, and matching it does not determine the path.

Exact replay `.venv/bin/python -B experiments/R192/check.py` passed. No material corrections required. No operational sensitivity or measurement precision follows from this conditional comparison.
