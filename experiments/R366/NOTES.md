# R366 · Recovering a radiation field from local records

[Plan](PLAN.md) · [Exact checks](check.py) · E-321 · conditional E1. EUREKA cdbc600, STO 27f8d868ed16cc121bd908dd641cb5859611d6a4, time-matters 4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1. [Earlier null probe](../R362/NOTES.md) · [invariant versus separation](../R365/NOTES.md) · [journal](../ORR/JOURNAL.md).

2026-12-25 UTC, 02:37. Chose six directed radiation channels as a finite inverse problem. First test energy and flux, then add stresses without choosing an observer's coordinates as the state.

## F01 · Measurement map

In a small optically thin cell, take six mutually incoherent beams aligned with the signed axes of a marked apparatus tetrad (U/c,e₁,e₂,e₃), signature −+++. U is the apparatus four-velocity. The marks are physical and the two ends of each axis are distinguished. The cell excludes walls and sources. Neglect interactions. The target state is the six bolometric energy densities aᵢ⁺,aᵢ⁻≥0 in J/m³ in this apparatus frame. Frequency, phase and polarization remain unspecified. Each beam contributes aᵢ^±(U/c±eᵢ)⊗(U/c±eᵢ) to T. The factors are dimensionless null vectors.

A calibrated energy and signed flux detector reports

    e = Σᵢ(aᵢ⁺+aᵢ⁻),     jᵢ = Fᵢ/c = aᵢ⁺−aᵢ⁻.

For light traveling at c the energy crossing a normal area per second per m² is c times its energy density, hence Fᵢ in W/m². The same records are contractions T(U,U)/c² and −T(U,eᵢ)/c. Passive coordinate changes transform the tetrad along with T. A different physical receiver must transform its records into this tetrad using additional information. An arbitrary receiver's energy and flux alone need not suffice for that transformation.

## F02 · Kernel

Order channels (+1,−1,+2,−2,+3,−3). Subtract two states yielding the same record. Flux equality makes each difference pair (tᵢ,tᵢ). Energy equality forces t₁+t₂+t₃=0. Thus the real linear kernel has basis

    (1,1,0,0,−1,−1),   (0,0,1,1,−1,−1).

A pair of equal opposing beams of 1 J/m³ each along axis 1 or along axis 2 gives the identical record (2,0,0,0) in J/m³. Rotating radiation relative to the marked apparatus changes the force on its first face. A passive relabelling of both apparatus and beams preserves that force.

## F03 · Quotient and physical boundary

States modulo equality of the four readings correspond exactly to their achievable records. Set sᵢ=aᵢ⁺+aᵢ⁻. Positivity requires sᵢ≥|jᵢ|. Consequently D=e−Σ|jᵢ|≥0. Conversely choose any dᵢ≥0 with Σdᵢ=D and put

    sᵢ=|jᵢ|+dᵢ,     aᵢ^±=(sᵢ±jᵢ)/2.

This realizes every permitted record and every nonnegative solution. Interior ambiguity is a triangle of allocations. D=0 gives a unique solution, including vacuum and a single beam. Negative D is an inconsistent record for this geometry. The quotient describes four measured quantities even where it fails to recover all six. Its definition invokes a physical instrument and no privileged coordinate chart.

## F04 · Positive inversion

Add normal stresses P₁=T(e₁,e₁), P₂=T(e₂,e₂) through calibrated momentum-flux measurements in Pa, equal dimensionally to J/m³. An absorbed photon transfers E/c along its propagation direction. Both directions contribute positively to the normal momentum flux. For ideal absorbing opposite faces sum the magnitudes of their individual pressures, keeping the separate signed energy measurement. This gives s₁=P₁, s₂=P₂, s₃=e−P₁−P₂ from the vanishing trace. Require all sᵢ≥|jᵢ|. Adding and subtracting the two readings on each axis gives the unique inverse (sᵢ±jᵢ)/2. As a positive control (3,1,2,2,0,1) gives e=9, j=(2,0,−1), P₁=P₂=4 and returns the original tuple. The inferred geometrical stress tensor can be expressed in any coordinates by F01.

## F05 · Drop one measurement

Keeping only P₁ beyond e,j, take the two opposing pairs on axis 2 or axis 3 at 1 J/m³ per beam. Both give P₁=0 and the same e,j, with different P₂. The remaining difference (0,0,1,1,−1,−1) survives. More generally one extra linear scalar channel on the two-dimensional kernel always leaves a nonzero direction. Starting at a strictly positive population, a sufficiently small step along it preserves positivity. Two independent stress channels suffice globally in this model.

The completed reconstruction is observer-coordinate independent given the calibration tetrad and the six-ray support. Even a complete bolometric stress tensor cannot distinguish a beam at ν from one at 2ν with half the photon number density. The latter is a physical replacement at fixed detector and units. A spectrometer distinguishes the pair. No statement about ultimate ontology follows.

2026-12-25 UTC, 02:37. Recorded the interior kernel and the unique boundary case. Next branch: with unmarked axes and unknown apparatus motion, do eigenvectors of T pick a unique rest tetrad? Test equal opposing beams and isotropic radiation separately, including the null single-beam case.
