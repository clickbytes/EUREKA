# R377 · A clock contrast immune to affine log-gain drift

[Plan](PLAN.md) · [Check](check.py) · [R370](../R370/NOTES.md) · [R374](../R374/NOTES.md) · E-332. Development base 01bd56b. SI. Conditional comparison of one moving instrument B against a stable A. No stochastic model or empirical drift bound assumed.

## F01 · What time does each gain refer to?

Take two neighboring tags reflected immediately at B. A has a stable time coordinate t, in seconds, and a symmetric radar speed s. For x(t)>0 in the one-dimensional chart, a tag meeting B at t has A emission and reception stamps t−x(t)/s and t+x(t)/s. Both local derivatives use the **same B event**. Let b=x′/s with |b|<1. Hence

    X = h′(t)/(1−b),   Y=(1+b)/h′(t),   z=(ln X−ln Y)/2.

This works locally even on a smooth noninertial track. What a clock does under acceleration is a separate premise. Define the positive instantaneous readout by h′=exp(g(t))√(1−b²) exp(F(b)). Thus z=g(t)+F(b). The reference √(1−b²) is a known divisor of the data. A universal residual F independent of position, past and acceleration is a **model restriction**. Compare three coasting segments with recorded speeds b₀,b₁,b₀. Allow acceleration outside the samples. A response to acceleration history could imitate a speed effect. A drifting reference at A would insert gains at two different times. This calculation cannot absorb them into a single B gain without another assumption.

## F02 · Recover a difference from three events

Suppose log gain g is affine on the entire radar-time interval across all three measurements, including any intervening accelerations. Take t₋<t₀<t₊. For symmetric spacing h, form

    Z = z₀ − (z₋+z₊)/2 = F(b₁)−F(b₀) = Δ.

One gain offset and one slope disappear. With only two unequal times, arbitrary g slope fits every proposed Δ, including zero. The same three-event design becomes uninformative if the speeds coincide. Opposite speeds alone do not distinguish a response even in b. At b₀=0 a normalization F(0)=0 identifies a single F(b₁). A nonzero Δ would exclude a universal metric rate only under the readout assumptions above.

## F03 · Time need not be regularly spaced

Put L=t₀−t₋>0 and R=t₊−t₀>0 in s. Use w₋=R/(L+R), w₊=L/(L+R). These are the unique coefficients satisfying unit sum and w₋ t₋+w₊ t₊=t₀. Thus Z=z₀−w₋z₋−w₊z₊ is unchanged under a common positive affine change of the t label. In measured variables,

    exp(2Z)=(X₀/Y₀) / [(X₋/Y₋)^w₋ (X₊/Y₊)^w₊].

For t=(0,1,3) s, g(t)=ln 2 + t ln 3/(1 s) and Δ=ln(5/4), choose F(b₀)=0. The d=exp z values are 2,15/2,54. The correct baseline at the middle is 6. The symmetric estimate would use √108 and produce the wrong sign. L or R equal to zero lies outside this design since two different speeds cannot hold at one event on one differentiable trajectory.

## F04 · Sharp uncertainty for an explicit error model

Suppose g is twice continuously differentiable and |g″|≤M in s⁻² over the whole interval. The error of linear interpolation at t₀ has magnitude at most MLR/2. To see it, subtract the endpoint line, then a multiple of (t−t₋)(t−t₊) that makes the remainder zero at t₀. Applying Rolle twice fixes the multiple to g″(ξ)/2. Add independent bounded log errors |δzᵢ|≤εᵢ. Then

    |Z_observed−Δ| ≤ B = MLR/2 + ε₀ + w₋ ε₋ + w₊ ε₊.

The bound is dimensionless. Both ends are attained by g″=±M with suitable opposite-signed endpoint and middle errors. For every intermediate error choose constant curvature and bounded errors filling the interval sum, then choose the affine part of g to fit the two endpoints. This proves sharpness for exact times and known speeds. Bounds on both raw log slopes induce εᵢ≤(ε_X+ε_Y)/2. Shared errors or velocities inferred from those same noisy slopes require the joint constraint and may shrink the interval. This independent-error bound alone is conservative then.

For the exact time example with M=1/10 s⁻², all εᵢ=1/100, B=3/25. The witnessed ln(5/4)>1/5 by integrating 1/x between 1 and 5/4. It exceeds B. This is a dimensioned design example, with no experimental attribution.

## F05 · How a free gain removes every test

For finitely many distinct times and a candidate F, interpolate zᵢ−F(bᵢ) by a polynomial g(t). The exponential gain stays positive and reproduces all samples. Smoothness alone therefore gives no finite exclusion. An unrestricted gain depending on the exact motion history is even less constrained. Constant velocity also permits a constant shift between g and F. A measured null contrast constrains only the sampled difference under a declared stability premise.

**Next step.** Real time tags arrive in finite windows. A ratio of integrated counts need not equal a point rate. Seek a drift cancellation directly on the counts before applying any differential formula.

## Record

2026-12-25 UTC, 02:42. Chose paired echoes after noticing that independently sent intervals sample a drifting clock at different times. Explicit negative control for equal weights on a nonuniform schedule. Wrote the bounded-curvature witness and unrestricted-gain obstruction.
