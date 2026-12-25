# R371 · Does a radiation field define a rest direction?

[Plan](PLAN.md) · [Exact controls](check.py) · [Journal](../ORR/JOURNAL.md) · E-326 · conditional E1. Inputs and pins in the frozen plan. [Six-channel detector](../R366/NOTES.md) · [photon and gravity controls](../R363/NOTES.md). This is a local flat-space calculation. No claim follows about an absolute structure in [STO](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/docs/theory.md#the-principle-as-a-selection-rule).

2026-12-25 UTC, 02:39. Selected finite positive ray sums. A vanishing flux supplies a local candidate for a clock frame. Recovery of a clock rate would need further physics.

## F01 · What the marked measurement supplies

At one event use a tetrad with signature −+++ and coordinates x⁰=ct. The measured field consists of finitely many incoherent pencil beams with densities Aᵢ>0 in J/m³, measured in that tetrad, and propagation directions dᵢ of unit length. Normalize kᵢ=(1,dᵢ). Take the radiation stress alone, excluding emitters, absorbers and walls,

    T = Σ Aᵢ kᵢ ⊗ kᵢ,      kᵢ·kᵢ=0.

For future unit timelike u=U/c define e(u)=T(u,u), j(u)=−T·u−e(u)u, where one index is lowered for the linear action. Then u·j=0. In axes with u=(1,0,0,0) these are e=ΣAᵢ and j=(0,ΣAᵢdᵢ). Measured energy flux is c times the spatial j, in W/m². A calibrated angular census or full stress measurement suffices. For arbitrary directions the four readings of energy and flux in one frame do not yet provide the spatial stresses for boosting. [R366](../R366/NOTES.md) restores them for its six-axis support.

The target after discarding all apparatus labels is a geometric timelike ray extracted from the measured tensor. Carrying detector axes and tensor together preserves the contractions. Replacing the receiver changes u and generally changes each observed beam energy density to Aᵢ(−kᵢ·u)². A change of common energy unit rescales all densities together and leaves the time eigenvectors fixed.

## F02 · Flux and time eigenvectors

Zero flux is equivalent to T·u=−e(u)u. For any spacelike h orthogonal to u, the derivative of e along the unit shell is 2T(u,h)=−2j·h. Thus stationarity in every direction is equivalent to vanishing flux. The eigenvalue has units of energy density and is negative when the radiation is nonempty. This sign follows from the metric. A mixed matrix, rather than a Euclidean diagonalization of the contravariant array, is required.

## F03 · Why any two distinct directions suffice for existence

Write u=(cosh t,sinh t w), |w|=1, t≥0. Then

    e(u) = Σ Aᵢ [exp(t)(1−dᵢ·w)/2 + exp(−t)(1+dᵢ·w)/2]²
         ≥ exp(2t) Σ Aᵢ(1−dᵢ·w)²/4.

The angular sum is continuous on the compact unit sphere. A zero would force every dᵢ=w by positivity. With at least two distinct directions its minimum is strictly positive. Energy therefore diverges uniformly as t tends to infinity. Minimizing on a sufficiently large closed rapidity ball yields an interior minimum and F02 gives the desired zero flux. Antiparallel beams are included even though their spatial vectors are linearly dependent.

For uniqueness, work at any candidate u and take any unit spacelike h orthogonal to it. Every other future unit vector has form u′=cosh t u+sinh t h with t>0. The mixed term vanishes by F02 and T(h,h)≥0 by the sum of squares. Hence

    e(u′)−e(u)=sinh²t [e(u)+T(h,h)]>0.

Two distinct candidates would each have to be lower than the other. The unique future unit eigenvector needs no preselected preferred observer once T is available. The normalized direction is local and can vary between events.

For opposing x beams with A,B>0 the zero-flux condition is A exp(−2t)=B exp(2t) for signed rapidity t along x. Thus t=ln(A/B)/4 and e_min=2√(AB). At A=4 and B=1 J/m³ the frame moves at c/3 to the right, and each transformed beam contributes 2 J/m³. At A=B the marked receiver was already at rest relative to the radiation.

## F04 · Losing the second direction

With just one ray A>0 the energy is A exp(−2t) for a receiver chasing it. The infimum zero lies at unbounded rapidity. Equivalently T·u=A(k·u)k is nonzero and null and cannot be proportional to a timelike u. Several codirected beams combine to this same case. The opposing pair at B→0⁺ shows loss of a finite rest solution while the tensor entries stay finite. For T=0 every future observer has zero flux. The proof fails for a signed subtraction of beam contributions because the angular lower bound used positivity.

## F05 · How many axes remain free?

In the recovered rest space the symmetric pressure tensor has nonnegative eigenvalues pᵢ summing to e by the null trace. The future time direction is fixed by uniqueness. An isometry preserving T must act within each spatial eigenspace. Conversely orthogonal changes within those spaces preserve T. In an oriented tetrad restrict their combined determinant to +1.

- The opposing pair gives pressures (e,0,0). The ray axis is undirected. Transverse rotations and a combined axis reversal with transverse reflection preserve T.
- Three equal opposing pairs give (e/3,e/3,e/3) and allow every proper spatial rotation. The six discrete beams themselves have fewer symmetries than their second moment.
- Three unequal opposing pairs with distinct sums give three axis lines ordered by their pressures. Four even sign choices remain in oriented axes. An external direction or a higher moment may resolve them.

Thus a radiation energy frame can exist without spatial orientation or a prescription for the period of a clock. A detector at rest relative to a radiation bath characterizes that prepared state. It supplies no preferred ray in the equations of motion.

**Next branch.** Remove full stress data. In the two-ray class at arbitrary opening angle with known e and j in one frame, can a single additional stress projection fix the energy frame? Compare different decompositions of the same flux with their rest directions. A separate branch can test whether independently recovered rest directions integrate to common simultaneity surfaces.

2026-12-25 UTC, 02:40:14. The exact check passed for opposing and orthogonal beams, the single-ray obstruction and pressure multiplicities. Existence for an arbitrary finite sum uses the compactness argument in F03. Numerical conditioning near codirection remains open.
