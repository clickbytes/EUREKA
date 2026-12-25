# R418 · An oscillator can recur without storing a turn number

[Plan](PLAN.md) · [Exact controls](check.py) · [Journal](../ORR/JOURNAL.md) · E-373 · conditional mathematical control. Pinned dependencies in the plan. [Dimensionless interval](../R401/NOTES.md) · [source term](../R405/NOTES.md) · [oscillator law](../R416/NOTES.md) · [memory proposal](../R419/NOTES.md). Separate the following three targets: a count on an ideal complete path, its inference from finitely many markings, and the reading actually present inside a clock at a final event.

2026-12-25 UTC, 03:06. Started with the idea of inferring elapsed cycles from the return of Q and Q′. A full-period translation keeps both variables unchanged. A second channel and a restricted run count test which information can restore an inverse.

## F01 · What counts as an event?

In a flat patch with signature −+++, x⁰=t in metres, take a dimensionless φ=At with A>0 in m⁻¹, H=√X, X=−g⁻¹(dφ,dφ)=A². Use a straight receiver co-moving with n=−grad_g φ/H on a marked segment from i to j. Its geometric length ds is in metres and

    dσ=H ds,    Σ=σ_j−σ_i=A(t_j−t_i)=φ_j−φ_i.

Parameter σ, its origin, Q and ω>0 are dimensionless. Metric proper duration in this representative is (t_j−t_i)/c in seconds. No operational value of A in SI is inferred from this phase test. Under g→Ω²g with smooth Ω>0 and transported ideal apparatus, H→H/Ω and ds→Ω ds. The same marked comparison leaves σ increments fixed. A monotone relabelling of history must carry the event order and measured derivatives together. Preparing a distinct oscillator frequency or trajectory alters the history.

Append the line integral ∫[−f+(Q′²−ω²Q²)/2]dσ to C∫H⁴dV_g in S/ℏ with C,f>0 and fixed Q at the varied endpoints. Here prime means d/dσ. The [R416](../R416/NOTES.md) equation Q″+ω²Q=0 gives E=(Q′²+ω²Q²)/2 constant. For E>0 set amplitude B=√(2E)/ω and introduce the increasing phase

    Q=B sin θ,    Q′=ωB cos θ,    θ=θ_i+ω(σ−σ_i).

Use the marked event definition Q=0 and Q′>0. This specifies one directed positive crossing per phase turn. Count events on (i,j], excluding the initial mark and including the last. For a chosen continuous lift of θ,

    N_cross=⌊θ_j/(2π)⌋−⌊θ_i/(2π)⌋.

A common integer shift of the lift cancels. The formula counts the multiples of 2π in (θ_i,θ_j], regardless of the initial lift sign. A detector accepting both zero-crossing directions would use π spacing and include twice as many marks on a complete cycle. At B=0 the motion Q=Q′=0 has no positive crossing and no phase reconstruction. A finite geometric segment alone gives no observable oscillations on that branch.

**Source check.** At fixed worldline label λ set l=dσ/dλ>0. The line integrand in λ is −fl+(dQ/dλ)²/(2l)−lω²Q²/2. Its l derivative is −(f+E) at fixed Q and dQ/dλ. On the oscillator solution E is constant. Scalar variation δφ=ζ at fixed path gives −∫(f+E)n·dζ ds. For an aligned through-going track this is the endpoint change −(f+E)[ζ]_i^j. Use compactly supported variations away from the segment ends, or extend the worldline through the patch boundary. The bulk equation is satisfied by φ=At and aligned straight segments, with constant H removing the projected force. A marked sampling gate is not an insertion or deletion of matter at its endpoints. A physical preparation, mark coupling or clock created at an interior event would require the extra terms of [R405](../R405/NOTES.md). For two independent oscillators their line weights add if both are separate lines. Two internal modes of one line require the common f only once and a sum of the two E. The cycle count does not determine the action by itself.

## F02 · Which endpoint data distinguish elapsed turns?

Assume a reader resolves both Q and Q′/ω in independently matched axes, including derivative sign. This is stronger than a single displacement. An observer determining Q′ through neighboring samples needs an independently calibrated σ conversion or an equivalent state channel. For B>0 the dimensionless circle representative is

    Z=Q′/(ωB)+i Q/B=exp(iθ),
    Z_j/Z_i=exp(iωΣ).

Let δ be the representative of the phase difference divided by 2π in [0,1). Then all compatible elapsed durations satisfy

    Σ=(2π/ω)(m+δ),    m∈ℤ,    m+δ≥0.

Demand m+δ>0 for two distinct ordered sampling events. For δ=0, m=1,2,… all give the same endpoints. With θ_i=0 the first two alternatives give one and two directed crossings. If equal-time sampling is permitted, m=0 is another control. The integer ambiguity is physical under the stipulated endpoint record: the same tags mark a start and a stop but **no** independent event separation, external pulse sequence, count register or field-value difference is provided. If the event labels encode independently known t or φ at both ends, F01 gives Σ directly in that larger observation model.

Suppose only Q is known. With phase starting at zero the final values θ=π/6 and 5π/6 both give Q=B/2 and **opposite** signs of the endpoint velocity. Even modulo one turn the event is ambiguous. With directed derivative information and the extra premise 0≤Σ<2π/ω the principal difference does select Σ uniquely. A closed interval containing both 0 and exactly one period loses that uniqueness. With a known continuous nonzero phase track and a starting mark, subdivide into short enough intervals that each positive phase increment is below 2π. Summing the successive principal positive increments recovers the lifted change. A finite sampler needs a separately justified gap bound to ensure this. At weak response B→0 the normalized phasor divides by B. The formal frequency law does not rescue displacement resolution when the signal vanishes.

## F03 · Exactly two independent rates

Put two noninteracting ideal oscillators on the same marked path with ω₁,ω₂>0 and nonzero amplitudes. Both use the same σ. They have separate constant energies. In the homogeneous co-moving test their aligned through-going line sources vanish under compact interior variations as in F01. A state-dependent extra phase interaction would be a different model. Measure both full initial and final phasors and assume their frequency ratio α=ω₂/ω₁ is known exactly. Let T₁=2π/ω₁ in σ units. To reproduce the same paired record, two elapsed values must differ by ΔΣ satisfying

    ΔΣ/T₁=k∈ℤ,        αk∈ℤ.

If α=p/q is positive rational in lowest terms, the repeat period is qT₁. For α=3/2, two turns of the first produce three of the second, and the full pair repeats. The admissible solutions for a consistent joint record are a residue class modulo qT₁ intersected with the chosen positive domain. If α is irrational, k≠0 would make α rational. Thus exact consistent endpoint data then select at most one elapsed value. Inconsistent readings may have no solution. For instance a unit first phase ratio and a second phase ratio of −1 would require a positive integer k with αk a half-integer. This fails for irrational α as well.

This inversion uses exact real numbers. At known irrational ratio the joint record is a nonperiodic trajectory on a compact two-phase torus. Its injectivity on elapsed values supplies no integer register. If the frequency ratio itself is unmeasured, one can replace the second frequency by a value bringing an arbitrarily distant first-channel alias into agreement. A nonzero tolerance interval on α can contain rational values. Exact number-theoretic independence is then another preparation premise.

## F04 · Finite resolution and a bounded alternative

Measure phase differences in turns modulo one with circular distance ‖r‖_circ=min_{k∈ℤ}|r−k|. A quoted tolerance ε_i below refers to the **difference** between end and start on channel i. If the two single-event phase errors are each bounded by e_i, the difference error is at most 2e_i with consistent wrap handling. These are deterministic bounds and include no independence assumption.

For any integer N≥2 put the N+1 fractional parts of jα, j=0,…,N into N equal half-open bins. Either one repeats exactly, or two lie in the same bin, giving 1≤k≤N with ‖kα‖_circ≤1/N. Adding kT₁ leaves the first phasor exactly unchanged and moves the second by at most 1/N turns. Irrational α forces these k to become unbounded along a subsequence as N→∞ because each finite nonzero k has positive mismatch. Rational α already has exact arbitrarily large repeats. For any positive ε₂ choose a sufficiently large alias and the midpoint on the shorter circular arc between its second reading and the original. The reported difference lies within ε₂ of both. The first reading can have zero error. Thus no uniform finite duration error in σ or unbounded exact crossing count can be guaranteed from these finite-resolution endpoints. If ε₂=0 but ε₁>0, exchange the channels for the same elapsed-duration obstruction. Both errors zero return the ideal F03 distinction.

Take α=√2 and k=70 first periods. The nearest integer is 99 because 99²−2·70²=1 and

    0<99−70√2=1/(99+70√2)<1/197.

More tightly 99+70√2>197 by √2>7/5, so the gap is less than 1/197 of one turn. At a tolerance ε₂=1/384 turn per difference the two closed intervals overlap since 1/197<2/384. Choose a first run with Σ=T₁ and a second with Σ=71T₁. The first phasor endpoints are identical, the second is within the stated overlap and 70 directed first-channel marks are missing from the second description if only the first interpretation is chosen. These are deterministic preparations in the ideal local model, with the homogeneous solution available on a sufficiently large patch. In a predetermined finite patch the available run length is a duration prior and limits the aliases.

A useful **finite rescue** follows when the first difference is exact, α=√2 is exact, and an independent bound 0≤Σ≤M T₁ is supplied for integer M≥1. Distinct first-channel aliases differ by k=1,…,M turns. Let j be the nearest integer to k√2. The nonzero integer |2k²−j²|≥1 gives

    ‖k√2‖_circ ≥ 1/(k√2+j) ≥ 1/(2M√2+1/2).

Hence 2ε₂<1/(2M√2+1/2) is sufficient for at most one admissible lift. The condition is conservative since the extremizing integer j may not be reached. For exact gains and finite M, intersection with the measured tolerance intervals may still be empty. A certified upper record length is additional input. A stationary counter, unknown phase resets, a drifting frequency ratio or an unknown end-tag assignment invalidates the inversion. If a hard integer mark declaration is made near a crossing, arbitrarily small phase uncertainty at an endpoint can add or remove a mark. Resolving a lift is separate from knowing whether the endpoint was on the counted side of a detector threshold.

## F05 · How a record can store information

An external observer that records every directed crossing and maintains a persistent ordered log can sum the marks. In an ideal protocol introduce an integer register M_read initialized at zero. Update M_read→M_read+1 at every Q=0,Q′>0 event in the half-open interval. Without missed events, unknown initial offsets, dead time, aliasing or wrap, the final integer equals N_cross by induction on the ordered events. A common relabelling of event names preserving the actual order and tags preserves that total. The integers specify an extra record. No part of the unaugmented oscillator action gives such a persistent state variable. At fixed energy the oscillator phase circle revisits the very same internal state. A physical detector that changes its memory state belongs in the coupled action or has to be declared a negligible external tagger.

A modulo-M register, M≥1, exactly preserves a known initial integer count in the range 0,…,M−1 and identifies counts separated by M. An initial count known only modulo M cannot recover earlier accumulated turns. Resetting the detector, transferring the log and the energetic cost of writing require a physical channel. [R419](../R419/NOTES.md) explores an added reversible degree of freedom. A reversible distinction retained over a bounded interval alone proves no irreversible time arrow. If the field endpoints φ_i,φ_j are externally calibrated on the co-moving trajectory, the bound in [R401](../R401/NOTES.md) is saturated and Σ=Δφ. Then a duration is already imported through this independent field record. Away from the congruence Δφ merely bounds the integral. The [O2 source statement](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/docs/theory.md#the-postulates) and [operational scope audit](../R420/PLAN.md) ask a separate question about trace and duration. A complete-history phase integral and the final memory of the phase instrument are different measurement problems.

2026-12-25 UTC, 03:07. Retained the failed recovery of full elapsed crossing counts from one returned state. Two exactly irrational frequencies remove exact repeats, but the paired detector loses uniform inversion at finite tolerance on an unrestricted run. A bounded period budget restores a conditional separation estimate.

**Next branch.** Under an independently checked upper run length, two calibrated internal frequency ratios and finite temporal acceptance, bound how many missed phase events could be excluded by a closed apparatus. Require a physical mechanism that preserves a register and an independent budget for disturbing the scalar state. Determine where local shot noise and readout backreaction invalidate the ideal comparisons before interpreting any record as an external second.

2026-12-25 UTC, 03:07:44. The oscillator, variation, repeated-state, retained-sign and finite-precision arithmetic passed. The integer witness uses 99²−2·70²=1 without a rounded frequency or simulated time history. The finite-budget proof and pigeonhole obstruction are separate analytical steps.
