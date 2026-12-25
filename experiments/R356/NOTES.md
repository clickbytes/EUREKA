# R356 · One reading, two preparations

[Plan](PLAN.md) · [Exact controls](check.py) · E-311 · conditional E1. Use [R355](../R355/NOTES.md) census conventions and STO 27f8d868ed16cc121bd908dd641cb5859611d6a4, [R308](../R308/NOTES.md). Consider identical massive particles in an ideal stationary compartment with reflecting walls. Compare local gas observations, excluding supports. Here “hot” describes random kinetic energy. Equilibrium is an extra restriction.

## F01 · Rest mean

For a target 0<r≤1, write A=⟨1/g⟩*. Since g≥1, A=1 forces g=1 almost surely. A=0 is inaccessible for any normalized distribution on finite massive momenta. The measured R=A/Γ is dimensionless.

## F02 · Cold moving gas

Take all particles at rest in the compartment. Boost at β=√(1−r²), so Γ=1/r. All particles have ε=mc²/r, p_x=mc√(r⁻²−1), proper-frame kinetic pressure zero and R=r.

## F03 · Isotropic shell at rest

Set β=0 and distribute directions uniformly on the momentum sphere of radius mc√(r⁻²−1). The mean momentum vanishes by inversion. With each g=1/r the mean energy is again mc²/r and R=r. Angular averaging gives P=n*mc²(r⁻¹−r)/3. Specular reflection preserves this shell. Thermalizing collisions can destroy it.

For a genuine classical equilibrium alternative import [R318](../R318/NOTES.md) kinetic equilibrium. At inverse energy a>0, A(a)=⟨1/g⟩* under exp(−amc²g)d³p*. Differentiation gives A′=mc²(⟨g⟩*A−1)>0 by strict Cauchy for a spread in g. The cold limit concentrates at g=1. In the hot limit rescale p by 1/(ac) and apply dominated convergence to 1/g under the radial exponential weight, giving zero. Every interior r therefore has a unique equilibrium solution at rest, generally with a different mean energy from the shell.

## F04 · Exact match

At r=4/5 the cold drift and the shell both give 5mc²/4 per particle and 4/5 clock rate. Match lab densities by taking the cold proper density 4/5 of the shell density. Then the gas traces match too, even though the shell has P=3n*mc²/20. At r=1 both preparations coincide. A trace divided by rest mass density cannot by itself diagnose heat without the rest frame and a state model.

## F05 · Discriminator

Measure the signed particle current divided by c times census density. This gives +3/5 for the cold example and zero for the shell. As a second check, two cold particles have pair energy 2mc² in their common frame. Opposed shell particles have 5mc²/2. Directions and particle identities must be resolved. Wall energy can differ between preparations, so equal gas readings imply no equality of box masses. [R357](../R357/NOTES.md) adds energy and number to the inversion.
