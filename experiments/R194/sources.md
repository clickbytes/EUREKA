# R194 · Window conventions and F05 comparison

[Plan](PLAN.md) 80afc4a7885d4a52020638499f2248ceb99d9be1. EUREKA base 7dff74b18c8817a887e89880aa6c6c80f2716f52. [STO E3](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/27f8d868ed16cc121bd908dd641cb5859611d6a4/proofs/correspondence.py#L25-L27) supplies the full-cycle convention. No mass or fixed-momentum law supplies a thermometer.

## F01–F03 · The clock and the bin

For a calibrated rate ν₀ f(x) in Hz, x = θ/θ₀ is dimensionless and τ is proper time in seconds. As in [R190/F02–03](../R190/RUN-001.md), the real count on [a,b] is ν₀ times the integral of f(x) against dτ. When s = τ/T the measure becomes T ds. Unwrapped phase advance in radians is 2π times the count.

[R191](../R191/RUN-001.md) and [R192](../R192/RUN-001.md) constrain moments over a common interval. Here the windows themselves are specified. Reordering temperature values while preserving time spent at each value inside every cell of a finite partition preserves every corresponding memoryless response integral. This does not cover derivative, lag or explicit time dependence. Oscillations of the temperature profile and accumulated transition cycles are separate quantities.

For b > a, dividing a count by ν₀(b−a) gives the mean of f(x). This is the mean of x only for the identity response or a separately justified conversion. A bound on the slope of x in proper time has units s⁻¹. For a bound L in proper time, the bound in the dimensionless coordinate s is LT. Multiply a dimensionless temperature error by θ₀ to obtain kelvin. A zero-width interval has zero count and no defined bin mean.

## F04–F05 · Recovering a response versus recovering temperature

For paired cumulative records from the same origin, A has unit response and B has response f. Exact dense values determine the continuous cumulative curves and their derivatives, one-sided at the endpoints. With known relative calibration,

$$
\frac{\nu_{A0}}{\nu_{B0}}\frac{dN_B}{dN_A}=f(x).
$$

A labels elapsed proper time by N_A/ν_A₀ even when timestamps are omitted. An unknown fixed common gain, as in [R193](../R193/RUN-001.md), cancels in the slope. With known T, normalized time is N_A divided by its full-window value, obtainable as a supremum on dense records. Without both absolute scale and known duration, the normalized position alone cannot specify seconds. Unpaired samples lack the required event association. An inertial laboratory time in flat spacetime needs the additional conversion dt = γ dτ along the path.

**F05 control.** Replace the identity with the normalized reciprocal response f(x) = (x + 1/x)/2, inspired by [R171/F05](../R171/RUN-001.md). Write x₊ and x₋ for exp(±δ sin²(πτ/T)), δ > 0. Both stay positive, start and end at one and differ at every interior time. Yet both responses equal cosh(δ sin²(πτ/T)), so even exact counts on every window agree. Their proper-time slopes have magnitude at most πδ exp(δ)/T. Any positive slope cap admits a sufficiently small excursion. A zero cap with the stated endpoints forces constancy. If a separate band restriction selects one monotone branch, the inverse is x = f ± √(f²−1) with the appropriate sign. Dense sampling alone supplies no such restriction.
