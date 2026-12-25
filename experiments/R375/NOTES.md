# R375 · A three-preparation test for a velocity response

[Plan](PLAN.md) · [Exact controls](check.py) · [Journal](../ORR/JOURNAL.md) · E-330 · conditional E1. Source pins in the frozen protocol. [Local counter law](../R369/NOTES.md) and [operational slopes](../R370/NOTES.md) are development inputs. This test assumes timelike kinematics. It cannot derive the signal cone used to select the velocities.

2026-12-25 UTC, 02:40. Started with unknown ray and unknown strictly monotone response. Tested the stronger claim that a finite negative result excludes any velocity dependence.

## F01 · What equality would require

At a single event use flat signature −+++, x⁰=ct, future unit timelike uᵢ=Uᵢ/c and n with n²=−1. Assume several noninteracting prepared probes cross the same sufficiently homogeneous region with negligible backreaction. The ray is common to all these readings. Relative velocities are calibrated in one apparatus frame. Compare identical pairs of co-moving phase counters via Rᵢ=dN_B/dN_A with dN_A>0. Ratios, velocities divided by c and all contractions below are dimensionless. Assume matched preparations and gains and exact instantaneous limits. Neither clock offsets nor a timing link between different events enters this comparison.

Contrast a constant reading with Rᵢ=f(Xᵢ), Xᵢ=−uᵢ·n≥1. Strict monotonicity on [1,∞) implies equality of readings exactly when the arguments agree. Only injectivity is used. [R369](../R369/NOTES.md) has f(X)=1+a(1−X⁻²), strictly increasing if a>0. At a=0 it has no sensitivity to n. A common re-expression of the tetrad keeps Xᵢ fixed. Changing the probe's physical velocity with the same n varies the preparation. A dynamical medium in a prepared state can also supply n. Under [STO's structural restriction](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/docs/theory.md#the-principle-as-a-selection-rule), prescribing a universal nondynamical ray is excluded.

## F02 · Bisectors on the future hyperboloid

Put W=span{uᵢ−u₀}. Equal projections require n∈W^⊥. If such a timelike n exists, W lies in its Euclidean rest space and every nonzero w∈W has w²>0. Conversely if W is positive definite, project u₀ off an orthonormal basis of W. The remainder has square −1 minus the squared projection norm. It is timelike, and orienting and normalizing it gives n. The zero subspace is allowed. A nonzero null vector in W already precludes equality. For independent difference columns this is a positive-definite Gram test. Redundant columns must be removed before testing.

When W has dimension k and is spacelike, the normalized solutions form a future hyperboloid with 3−k free dimensions in 3+1 spacetime. A single bisector generally leaves more than one direction. For two distinct velocities,

    (u₁−u₀)²=2(−u₁·u₀−1)>0,
    n=(u₁+u₀)/√[2(1−u₁·u₀)]

is a witness. Repeated velocities constrain nothing. Even many different directions at one speed in the lab admit the laboratory time axis as common n. The number of readings alone is an insufficient criterion.

## F03 · Minimum with a designed geometry

Take u₀=(1,0,0,0), u₊=(Γ,Γβ,0,0), u₋=(Γ,−Γβ,0,0) with 0<β<1. The sum of the two differences equals 2(Γ−1)u₀, a nonzero timelike vector. Equivalently

    (X₊+X₋)/2 = Γ X₀ > X₀.

At least one argument exceeds X₀. Equality of all three readings rules out every common ray with an injective response. One or two cannot do this for unrestricted n by F02. Three is the minimum over designed tests. At β=0 the sum vanishes. At β=1 a massive counter has no normalized velocity. For β=3/5 and n=u₀ the projections are 1,5/4,5/4. The a=1/2 law gives 1,59/50,59/50. Just the two moving probes would miss the effect.

An exact inequality supplies a precision control. For the a>0 law at least one moving probe has X≥ΓX₀ and therefore R−R₀≥aβ²/X₀². If a≥a_min>0 and X₀≤L are known, the guaranteed contrast is a_min β²/L². For readings sharing one displayed value with absolute error at most ε per channel, exclusion by this bound requires 2ε<a_min β²/L². Dropping the bound on X₀ removes that guarantee even for fixed positive a. Take n=(cosh t,0,sinh t,0) with t→∞. Both moving projections equal Γ cosh t and the contrast tends to zero. This demonstrates a real precision obstruction independent of algebraic identifiability.

## F04 · An unknown response can pass every finite test

Fix any finite set of sampled velocities and pick one allowed n. Form the distinct projected values z₁,…,z_m. For x≥1 define

    p(x)=∏ⱼ(x−zⱼ)²,    f(x)=1+δ p(x)/(1+p(x)),    0<δ≤1.

The law is analytic on the real axis, bounded between 1 and 1+δ and positive. It returns 1 at every measured velocity. At a ray projection larger than every sampled one it exceeds 1. Such a velocity exists by taking rapidity arcosh x relative to n. The squared zeros hide the first derivative at every fitted value too. This post-data construction establishes a logical ambiguity. It supplies no predicted signal. For the preceding three preparations take n=u₀ and p=(x−1)²(x−5/4)². A new probe at x=2 gives 1+9δ/25.

Even weak monotonicity allows a plateau. Setting f=1 through the largest sampled projection M and f=1+(x−M)²/[1+(x−M)²] above M passes every sample. Requiring strict monotonicity rules out both examples. Dense coverage with a continuous law could test constancy on the covered interval under exact ideal readings.

## F05 · What the velocity input costs

[R370](../R370/NOTES.md) supplies a way to establish b=(XY−1)/(XY+1) independently of a constant receiver gain in its collinear pulse model. Use two opposite branches with known physical orientation. A positive receding configuration at each end of a marked line and a stationary reference allow speed magnitudes to be compared. At |b|=3/5 the required pulse interval product is 4 on each outward arm. A lab geometry that actually verifies opposite propagation directions is also needed. The sign of velocity does not follow from a scalar receding product. A common gain on the two velocity classes does not establish gain matching to the reference probe.

Import the shared isotropic signal chart, free uniform motion over the measured windows, time-independent pulse reading slopes, negligible delays and the additional identification of its speed s with the c of the chosen metric. The two outward pulses may be measured following the crossing if the trajectories remain inertial. The local ratios refer to the crossing or to a verified common stationary state. The echo alone cannot establish the phase calibration or a Lorentz rate law. If F03 is tested with a moving physical medium, maintaining a common n is a separate preparation requirement. A failure of the constant reading may reveal coupling to this medium. It cannot identify whether n is imposed or dynamical.

2026-12-25 UTC, 02:41. Retained the failed two-velocity test, the unbounded-rapidity loss of precision and the post-data interpolation witness. The exact result is limited to the response class and calibrated velocities.

**Next branch.** Under known a>0 and bounded ray rapidity, how many noncoplanar probes reconstruct n with a bounded error when gain ratios have a common unknown scale? Remove the shared scale next and check whether independent gain shifts can reproduce every proposed reading. A separate preparation test should vary the physical background with fixed probe velocities.

2026-12-25 UTC, 02:41:10. The exact check passed for the bisector witness, opposed probes, precision bound, interpolation example and pulse product. The minimum over all designs uses the separate hand proof in F02–F03.
