# Independent review · R523

## Mandatory

1. **Fix the dimensional form of the U5 cubic witness.** `Y=t³` is not dimensionless when `t` is proper time, while the model defines `Y` as a dimensionless log reading. Write `Y=Y₀+A t³` with `A` in time⁻³; then `S_sec=A T²` and `S_OLS=(9/10)A T²`, both inverse-time rates. Equivalently use `Y=Y₀+(t/T)³`, giving `1/T` and `0.9/T`. The kernel identities themselves are correct; the present witness omits the dimensional coefficient.

2. **Strengthen the U3 checker’s support-hole control.** The notes’ claim is correct, but the checker’s final `require(0 * 1 == 0 and 2 != 0, ...)` is not an analytical witness. With the checker’s own normalized gates (`w=0` and `v=2` on `[0,1/2]`, `h=1` there), set `g=L` and `dotφ=1` on `[0,1/2]`, zero elsewhere. Then `∫w g²=0`, `∫h dotφ²=1`, but `|∫v g dotφ|=L`, unbounded. Encode this explicit construction or label the existing line as a placeholder rather than a checked failure witness.

## Optional

- U1–U2 are dimensionally consistent: normalized gates have units time⁻¹; `g` and `Y` are dimensionless; `dotφ/M` and each clock slope have units time⁻¹; the matched weighted kinetic mean has mass⁴ units. The same source gate cancels arbitrary common `μ(t)` pointwise under the stated instantaneous force law.
- U3's essential-supremum constant is the correct bilinear operator norm on the stated arbitrary measurable response/velocity class. It is not necessarily physically attainable by a smooth `g(φ(t))` and a dynamically allowed field history. The notes' “arbitrary measurable” qualification and measure-zero equality caveat are important.
- U4's different-gate counterexample is exact under unrestricted time-dependent `μ`. Its piecewise `μ` has a jump at the touching gate boundary; if a continuous/smooth charge law is intended, use disjoint gate supports with a gap and interpolate smoothly there. Do not silently add such regularity to the present unrestricted model.
- U5's endpoint and OLS kernels are nonnegative, normalized, and distinct; their transfer factors are `1` and `3/2` for uniform source and kinetic gates. The latter sharp constant is approached by concentration near the midpoint, not attained by ordinary nonzero L² functions. The R523 checker verifies these identities, but its original cubic test should include the dimensional normalization above.

Coordinator disposition. The reviewed pointwise check was insufficient to demonstrate unboundedness. The corrected test integrates all three functions. With speed one on the first half, its kinetic integral is **1/2**, correcting the review example's 1. The source integral is zero and the clock integral is L. U5 now uses the dimensionless cubic and absolutely continuous records.
