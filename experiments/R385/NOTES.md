# R385 · What clock ratios and light records can identify

[Plan](PLAN.md) · [Exact controls](check.py) · [Journal](../ORR/JOURNAL.md) · E-340 · conditional E1. Pinned dependencies in the plan. [Common spectral scale](../R365/NOTES.md) · [directed slopes](../R370/NOTES.md) · [station gains](../R374/NOTES.md) · [diamond content](../R383/NOTES.md). Compare observables before assigning an origin to a change in clock rate.

2026-12-25 UTC, 02:46. Chose matched trajectories and pulse records in a fixed unit convention. The first challenge is whether a null path record also supplies a frequency reading. The next is whether a second oscillator adds an independent sensitivity.

## F01 · What changes with the conformal representative?

Take a smooth time-oriented Lorentzian patch, signature −+++, x⁰=ct in metres, timelike detector histories and null links with unique propagation branches. Compare g and ĝ=Ω²g, Ω smooth, finite and strictly positive on the measured domain. The correspondence fixes the same marked events and the same paths in the two candidate models. These may be maintained by supports. No assumption says the accelerometer records or timelike free trajectories are the same. In fixed SI units

    dτ=√[−g(dx,dx)]/c,    dτ̂=Ω dτ,    U=dx/dτ,    Û=U/Ω.

All signs of causal intervals survive pointwise. With ℓ=ln Ω the connection difference acting twice on a vector K is

    ∇̂_K K−∇_K K = 2K(ℓ)K−g(K,K) grad_g ℓ.

An affine null generator K for g obeys ∇̂_K K=2K(ℓ)K. Taking K̂=Ω⁻²K cancels the parameter term because K(Ω⁻²)=−2Ω⁻² K(ℓ). Null geodesics therefore agree as unparametrized curves on the patch. The second term generally has a transverse part for a timelike tangent. Assuming the same freely moving massive apparatus after an arbitrary scale change could violate this condition. The constant Ω case preserves the connection. Vanishing Ω would destroy the inverse metric and is excluded.

## F02 · The count and the rate

Let a material oscillator j on a specified worldline accumulate phase in cycles

    dNⱼ=νⱼ(x) dτ,     νⱼ>0 in cycles per proper second.

An instrument can report dCⱼ=κⱼ dNⱼ in scaled counts with a dimensionless gain κⱼ>0 and an arbitrary offset in Cⱼ. Distinguish the material frequency from the gain and the common unit convention. If candidate physics or recalibration allows ν̂ⱼ=νⱼ/Ω at each event with κⱼ held fixed, the accumulated counts agree over every marked interval. Equality for every subinterval with continuous positive rates implies κ̂ⱼν̂ⱼΩ=κⱼνⱼ by differentiation. No single endpoint reading forces this local relation.

A constant unknown κⱼ can absorb an unknown *constant* rescaling on its history. If ν̂ⱼ=νⱼ is independently fixed, equality for all subintervals requires κ̂ⱼ/κⱼ=1/Ω(x) throughout the sampled history. One constant gain cannot hide a varying Ω there. Independent unknown rate functions have a larger ambiguity. Different materials at the same event can compare ratios. A common time-unit change rescales the numerical frequencies inversely to intervals, preserving every count. Interpreting a position-dependent replacement as a pure change of units requires consistent transformation rules for the other fields, sources and apparatus.

## F03 · Light paths, phase and reception

Arrival order uses only the chosen null trajectories, emission events and branch identification. A frequency calculation additionally assumes differentiable families of neighboring rays, source phase locking, transparent nondispersive propagation in the geometric-optics limit, no phase reset en route, and a specified detector. Write S in cycles and k=dS in cycles/m. Let g⁻¹(k,k)=0, k future as a raised vector, and S decrease along a future source trajectory so ν=−k(U)>0. Then K=g⁻¹k transports constant phase since K(S)=0. Symmetry of second derivatives gives Kᵇ∇ᵦkₐ=∂ₐ(g⁻¹(k,k))/2=0. Thus the same S satisfies the rescaled eikonal equation, with raised generator Ω⁻²K. Keeping S fixed requires the same emission phase at corresponding tagged events.

At emission e and reception r, equal neighboring phase gaps give

    ν_r/ν_e = dτ_e/dτ_r = [−k_r(U_r)]/[−k_e(U_e)].
    ν̂_r/ν̂_e = (Ω_e/Ω_r) ν_r/ν_e.

Here U has components in m/s and k(U) gives cycles/s. The same-path phase under the rescaling gives ν̂_e=ν_e/Ω_e and ν̂_r=ν_r/Ω_r. In a direct experiment the source may instead impose a fixed proper frequency. Its boundary phase then changes. For a known source and receiver rate law and the same smooth arrival map the formula for the interval ratio still holds, with the appropriate emitted phase assigned anew. Null incidence alone does not determine the normalization, the number of cycles emitted, or even whether a dispersive detector reads that phase. A pulsed label protocol need not measure a carrier frequency at all.

Suppose the light source is locked to oscillator A and the receiver compares it to its local oscillator B. Ignoring electronics, the observed dimensionless count ratio is

    Z = (ν_A,e/ν_B,r) (dτ_e/dτ_r).

If both oscillator rates transform inversely with the local Ω, the two factors compensate. If calibrated material rates stay fixed at both ends, Z instead changes by Ω_e/Ω_r. A single link is insensitive to an identical endpoint factor. Common motion of all apparatus labels has not been used to assign a universal frequency law.

## F04 · An exact ambiguity and a failed extension

Use ds²=−c²dt²+dx²+dy²+dz² with t in seconds, two stationary receivers at x=0 and x=L>0 m, T>0 s and Ω=1+(t/T)². The null link has t_r=t_e+L/c in both models. In the first take each oscillator at constant ν₀. In the second set ν̂=ν₀/[1+(t/T)²]. On these tracks dτ̂=Ω dt, so each count difference equals ν₀ Δt and all matched pulse and frequency comparisons above agree. A phase S=−ν₀(t−x/c) realizes the same emitted increments and positive frequency convention. In both cases Z=1. The positive time-varying factor is common to all channels at a given event, and all matched records in this protocol agree.

The preparation uses comoving worldlines. A time-only Ω leaves a stationary trajectory geodesic up to parametrization since its gradient is parallel to that tangent. This removes the need to match arbitrary support forces in this example. The example does not model matter production, a field equation determining Ω, amplitude transport, detector sizes or forces. It tests a restricted observation map.

Now keep fixed measured proper oscillator frequencies ν₀ in both models with stable gains. At t_e=0 and L=cT the arrival is at t_r=T. The new emitted phase need not be the old S. On the link Z changes from 1 to 1/2 by the endpoint ratio. Also the first clock accumulates ν₀∫₀ᵀ[1+(t/T)²]dt=4ν₀T/3 on the designated interval instead of ν₀T. On [T,2T] the result is 10ν₀T/3. A constant gain adjustment cannot turn both into ν₀T. Physically identifying the designated endpoints requires the marked event map or an external protocol. The single link ratio with known source and receiver calibration is a separate direct discriminator.

The [station-loop control](../R374/NOTES.md) also distinguishes two gain models. If every local rate perturbation is a station-wise constant multiplier in its sampling windows, a product of consistent oriented pair quotients cancels that multiplier. Event-dependent factors at different sampling times need not telescope, even at the same station. This loss of cancellation does not identify a unique cause of drift. In the exact inverse-rate example *every* sampled phase agrees already at each event. No loop can recover a difference there.

## F05 · When a second species supplies rank

Use two nearby histories or two co-located species with the same marked infinitesimal baseline and repeated preparation against a reference. Let σ=ln Ω be the unknown change in local proper duration for the same displacement and χ=ln(Q/Q_ref) a single dimensionless material change. Suppose independent calibration establishes νⱼ/νⱼ,ref=exp(kⱼχ) with known constant sensitivities kⱼ. For finite changes this is a stipulated power law. In a local linear analysis kⱼ would be the logarithmic derivative. With gains stable in each species across reference and test, define yⱼ=ln(dCⱼ/dCⱼ,ref). Then

    y_A=σ+k_Aχ,    y_B=σ+k_Bχ.
    χ=(y_A−y_B)/(k_A−k_B),    σ=(k_A y_B−k_B y_A)/(k_A−k_B).

This is a rank-two construction exactly when k_A≠k_B. It requires the same baseline comparison and access to both normalized increments. At k_A=k_B=k, data with y_A=y_B admit (σ−kδ,χ+δ) for every δ. If k=0, σ is still fixed while χ is invisible. Inconsistent equal-sensitivity readings reject the shared model. Near-equal sensitivities amplify differential calibration errors as 1/|k_A−k_B|. If only a co-located ratio change is available, the difference equation alone fixes χ for distinct sensitivities and leaves σ free. A ratio cannot manufacture the absent marked baseline.

As an exact signed example let k_A=1, k_B=−1, Ω=2 and Q/Q_ref=3. Then the count factors are 6 and 2/3. Their product recovers Ω²=4 and their quotient recovers (Q/Q_ref)²=9. Alternatively, if each material rate has a mandatory common inverse factor Ω⁻¹ times exp(kⱼχ), the σ column vanishes from all measured yⱼ. Even infinitely many species of that form cannot detect σ with these records. An independent geometric density observation as in [R383](../R383/NOTES.md) could change that conclusion only if its scale response is separately fixed. Arbitrary gain drifts add one free offset to each log change and can absorb either column.

2026-12-25 UTC, 02:47. The failed inference that matching null paths fixes frequency collapsed at the emission calibration step. Retained the tied-sensitivity and common inverse-factor controls.

**Disposition.** A passive Weyl rewriting of a theory with all response laws transported gives identical dimensionless records by construction. A physical comparison of different metrics and material states in fixed units needs actual dynamics for those states. This calculation establishes degeneracy for the stated data and adjustable rates. It does not derive a universal physical gauge symmetry from the [STO description principle](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/docs/theory.md#the-principle).

**Next branch.** Import measured sensitivities with uncertainty and independent gain controls. Ask which same-event ratios distinguish a material response from a pure common scale, then remove the reference displacement and test the actual rank of the operational records.
