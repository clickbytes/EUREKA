# R410 · Which readout sees the density defect?

E-365 · Conditional · [plan](PLAN.md) · [checks](check.py) · [journal](../ORR/JOURNAL.md). Inherited source pins in plan. Coordinator, 2026-12-25 UTC, 02:59–03:01. A first proposal used a point density and called it an instrument reading. That inference was withdrawn. The spatial acceptance, temporal gates and reference for density must be specified.

## F01 · Prescribed phase channel

Use [R406](../R406/NOTES.md) and [R407](../R407/NOTES.md) with one stream, constant f>0 and small dimensionless parameter ε. Put φ=A(t+εψ), q=∇ψ, p=ψ_t, particle speed εv in units c, ρ=ρ₀(1+εr). Use a fixed flat representative and its chart t in metres. Compare the same two chart slices t=0,T, T>0, as set by an independent ideal reference. At first order ds/dt=1+O(ε²), H=√X=A(1+εp)+O(ε²). The perturbed trajectory differs by O(ε) from the baseline spatial label x₀. Its displacement multiplies the gradient of an already first-order perturbation. For each fixed smooth mode the prescribed phase gate in cycles gives

    N₀=fAT/(2π),   δN/N₀ = (1/T)∫₀ᵀ p(t,x₀) dt = [ψ(T,x₀)−ψ(0,x₀)]/T.

δ denotes the coefficient of ε. No uniform nonlinear remainder in the frequency is assumed. The independent reference and prescribed gates are additional inputs. Comparing two copies of the same ideal clock at the same events cancels their common rate change.

## F02 · Density needs a volume

In flat chart volume the number density is ρu⁰, with u⁰=1+O(ε²), so the fractional first-order perturbation is r. Under positive Weyl rescaling the proper density has weight −3 for a fixed number current through corresponding volumes. A local dimensionless alternative is D=ρ/H³, the number per unit volume defined by h=Xg in the matter frame. At rest its value D₀=ρ₀/A³ has no units. Then

    δD/D₀ = r−3p = R,    R_t=(α−1)div w,    w=v+q.

This matches the stationary block in R407. It supplies a way to define the density comparison without choosing a permanent external metre. It assumes that number and local h-volume can be read independently. Using a conserved number in a moving material cell instead could hide the compression if the changing volume is discarded.

## F03 · Fixed aperture

For a uniform chart window [x₀−ℓ/2,x₀+ℓ/2] of length ℓ>0 in a planar disturbance on the periodic cell, let bars denote normalized spatial means. If only R is measured, variations of the normalized volume weight or endpoints cancel against the constant background ratio at first order. This defines an ideal simultaneous spatial measurement on chosen slices, requiring corrections for signal travel in any real apparatus. In one spatial dimension,

    ΔR̄=(α−1)(T/ℓ)[w(x₀+ℓ/2)−w(x₀−ℓ/2)].

Thus |ΔR̄|≤2|α−1|(T/ℓ)‖w‖∞. This bound uses an amplitude norm. It need not follow from a mere L² bound on w. For a smooth normalized response K on the periodic domain, integration by parts instead gives |ΔR̄|≤|α−1|T‖K′‖₂‖w‖₂. No uniform estimate as the aperture shrinks is implied.

## F04 · Two controls with different visibility

1. Use w=W sin(kx), q=αw, p=0, r(0)=0 with allowed k>0 in m⁻¹. Then δN=0 for every T while R=(α−1)Wkt cos(kx). At x₀=0 the endpoint mean is 2(α−1)WT sin(kℓ/2)/ℓ. Every window spanning an integer number of wavelengths returns zero. This statement concerns the mean, even though its pointwise amplitude grows with k.
2. Use ψ=P sin(ωt) cos(kx)/ω, ω=k/√3, w=0 and r=3p, with P dimensionless. Then R=0 everywhere, v=−q and 3p_t=div q. At x₀=0 one gets δN/N₀=P sin(ωT)/(ωT). The gate T=π/(2ω) gives 2P/π. A full period hides the phase perturbation. The result requires the independently held gate of F01.

## F05 · Limits

Neither channel is a universal detector. The equal-regularity loss of R407 concerns arbitrarily fine density variations. It does not imply a diverging count at fixed spatial acceptance. At α=1 the density drift vanishes identically in this linear model. An unknown reference, unknown aperture, phase drift or additional coupling prevents direct experimental inference. Which physical instrument could supply the separate volume and number standards remains open.

**Obstruction.** δN/N₀ and δD/D₀ probe different perturbations. At fixed nonzero α≠1 each can vanish with the other nonzero. No microscopic clock has been derived.
