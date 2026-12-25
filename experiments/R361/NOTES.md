# R361 · Does a complete scalar clock distribution determine entropy?

[Plan](PLAN.md) · [Exact checks](check.py) · [Earlier state selection](../R318/NOTES.md). STO input 27f8d868ed16cc121bd908dd641cb5859611d6a4. E1 conditional, with the claim of general sufficiency refuted in the stated class. Consider a classical dilute gas of identical particles, m>0, with fixed number N and proper accessible volume V. All readings use an equal-time census in the box frame. No stationarity is needed for the counterexamples. A scalar reading excludes the direction, position and identifier of the particle. Use k_B in J/K and a fixed one-particle phase cell h³ in (J s)³.

## F01 · What survives projection?

Set r=dτ/dt₀ in (0,1]. For momentum magnitude q and energy ε,

$$ε=mc²/r,\quad q=mc\sqrt{1-r²}/r,\quad |dq/dr|=mc/(r²\sqrt{1-r²}).$$

A normalized radial probability density g(r) therefore fixes the energy density of probability g(mc²/ε)mc²/ε² for ε>mc². It fixes Nmc²⟨1/r⟩ if finite. A cold atom of probability at r=1 maps to ε=mc² separately. Photons have no massive clock inverse. The histogram need not contain any information on angles.

## F02 · Which states are counted?

On that slice the classical state count is d³x d³q/h³. For homogeneous, isotropic sampling the radial density of states per unit r is

$$D(r)=4πV(mc/h)³\sqrt{1-r²}/r⁴.$$

This follows by multiplying q² by the absolute Jacobian, the solid angle and V/h³. It is dimensionless and vanishes at the cold endpoint. The invariant momentum element d³q/ε alone would change this density. Counting worldline crossings adds the compensating energy factor in the rest frame.

With independent particles and homogeneous isotropic conditional states, the one-particle Gibbs entropy divided by k_B is −∫g ln(g/D)dr. The corresponding ideal N-particle expression multiplies by N and subtracts ln N! for classical indistinguishability. Require finite integrals and continuous densities. The arbitrary cell cancels from entropy differences at fixed N. A discrete cold atom cannot be inserted into the differential formula. A change of variable preserves g/D because both densities acquire the same Jacobian. Using only −∫g ln g fails this control.

## F03 · Same stresses, different angular information

Choose any smooth g supported strictly inside (0,1) with finite entropy. Compare uniform directions to the angular density (1+α cos 4φ)/(4π), 0<|α|<1, with φ the azimuth about a marked axis. Pole values have zero measure. Orthogonality to all azimuthal modes through order two preserves normalization, zero mean momentum and every kinetic stress component. The fourth harmonic has mean α/2 instead of zero. The one-particle entropy loss relative to uniform directions is

$$k_B\int (1+α\cos 4φ)\ln(1+α\cos 4φ)\,dΩ/(4π)>0$$

by strict convexity of x ln x and mean one. Equality holds for α=0. Thus even a measured isotropic pressure tensor and the full scalar law leave angular entropy unresolved. This witness describes an ensemble on a slice, without requiring each finite random draw to have zero net momentum.

## F04 · Even identical one-particle data can fail

Take two massive particles with opposite momenta of fixed magnitude. Draw their common unoriented axis uniformly from x,y,z and assign signs at random. Each realization has zero total momentum. Put each particle in one of two equal spatial cells. In model I use two independent fair cell choices. In model II choose one fair cell for both. Positions inside the chosen cells can be independent and uniform for point particles. The particles have the same single-particle observables in both models. Every realized pair has the same two scalar readings. Cell probabilities change from four weights 1/4 to two weights 1/2 for the ordered pair. The cell entropy falls by k_B ln 2. Ordering by momentum sign makes the two particles distinguishable in the record without tagging them. The identical-particle counting constant cancels. Arbitrarily weak correlations are possible by mixing the two cell laws. The scalar projection misses this mutual information. No use of singular momentum densities in a continuous entropy formula is required.

## F05 · When is an equilibrium inference valid?

For fixed V,N, fixed mean energy per particle and zero mean momentum, take the normalized reference count measure weighted by exp(−aε), a=1/(k_B T₀)>0, i.e. dμ_eq=exp(−aε)d³x d³q/(h³ Z) with Z the integral of the numerator. The unweighted count measure has infinite total volume. For any one-particle law μ of equal energy with density relative to this reference, expanding the logarithm gives

$$S_{eq}-S_μ=k_B\int \ln(dμ/dμ_{eq})\,dμ\ge 0.$$

The constant and linear energy terms cancel by the constraints. Convexity yields equality only for the same law almost everywhere. The product reference gives the corresponding bound for joint laws at fixed expected additive energy. This is a canonical ensemble statement. Exact fixed total energy and momentum instead require a measure on the constrained shell. For the canonical case the predicted radial law is g_eq=D exp(−amc²/r)/Z. Its logarithmic slope in 1/r after division by D is −amc². A measured straight line tests that radial law with a specified census. The angular and cell witnesses can preserve the entire radial measurement, so the slope alone cannot certify equilibration.

The imported ingredients are phase-space measure, entropy functional, constraints and equilibrium selection. The STO proper-time ratio fixes the radial coordinate. It leaves the joint state and thus entropy undetermined even if every scalar reading is available.
