# R201 · Independent review of F04 and F05

Reviewed the [rest anchor](F04.md) against [R160](../R160/stationary.md) and [R165](../R165/aperture.md), and the [continuity claims](F05.md) against the original [R195](../R195/RUN-001.md) and [R196](../R196/RUN-001.md) protocols. These are mathematical checks of the stipulated preparations.

## F04 · E-117 · Conditional pass

Subtracting β times the boosted longitudinal momentum in energy units from the boosted energy cancels the stress. The result divided by r is U+βF, so opposite velocities give U for one stationary preparation. For a common baseline H the candidate discrepancy multiplied by r is the quadratic

    J r²/2 + (H−U)r + B−J/2.

The rest anchor gives a zero at r = 1. Two distinct nonzero magnitudes add two distinct zeros in (0,1), forcing every coefficient to vanish. The free-baseline counterexample gives 65r²−64r+15 in joules, with zeros 3/5 and 5/13 and value 16 at rest. This directly refutes the unanchored two-speed implication for independently adjustable B and J. It does not fit the full pair of channels or the restricted B = J law. Under B = J and J ≠ 0 two interior roots would have product 1, impossible. The finite-speed example does not address an open interval of speeds.

## F05 · E-152 · Conditional pass

At fixed laboratory energy the conversion is dt = dτ/z. Proper fractions must match the reciprocal moment H, and mixing the two extremizers is linear in H. At the lower contact pair the residual 1/z−Q is nonpositive, maximizing H and minimizing the duration ratio. The upper pair reverses the sign. In the example the nodes in increasing order are 1/4, 11/24, 19/24, 1. Weights (4,9)/13 on nodes 1 and 3 give H = 40/19, and (9,4)/13 on nodes 2 and 4 give H = 20/11. Continuity precludes two-point support for positive variance. The same argument excludes maximal positive variance itself. Zero variance is attained by the allowed constant.

At each strict interior value of H the mixed waits are positive. Multiplication by the four positive nodes turns the moment rows into powers 1, 2, 3, 0. Distinct nodes make the matrix invertible. Subtracting the ramps' four moment contributions preserves exact normalization and positivity for sufficiently small ramp duration. Choosing τ_f = T/H restores lab time. This establishes every interior duration, with no speed-of-transition bound or displacement constraint. It does not assert that fixed-variance endpoint laws remain feasible when ramps replace jumps.

## F05 · E-153 · Conditional pass

At the nondegenerate optimum M = √(uℓ), the broken line (λ−M)₊ lies strictly below its endpoint chord at every interior λ. Equality forces endpoint multipliers almost everywhere, and the signed covariance bound forces opposite state extremes on the two sets. Both sets have positive measure. Continuity of either profile alone therefore excludes equality. A centered linear ramp preserves the two separate means. In the numerical control the ramp replaces a mean product of (1/2+6)/2 = 13/4 by the integral of (1+3s)(1/2+s) over 0 ≤ s ≤ 1, namely 11/4. The lost product mean δ/2 divided by M = 2 gives the stated δ/4 reduction. Reflection of the state changes the sign. Either singleton band still gives zero shift.

## Exact replay

From the repository root, both commands exited zero.

~~~text
.venv/bin/python -B experiments/R201/F04.py
R201 F04: stationary cancellation, rest anchor and free-baseline witness PASS
.venv/bin/python -B experiments/R201/F05.py
R201 F05: duration contacts, continuous moment correction and bias limits PASS
~~~

The scripts verify algebra and selected witnesses. The continuity, attainment and sharpness arguments require the reasoning above. No unresolved issue identified.
