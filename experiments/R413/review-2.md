# R413 · Second audit using the independently frozen constitutive family

2026-12-25 UTC, 03:05. Revisited [energy calculation](NOTES.md) alongside [variation](../R411/NOTES.md), [stress decomposition](../R412/NOTES.md) and [quadratic law](../R414/NOTES.md). The action check uses fixed integrated number, an independently chosen time coordinate on the background, and a smooth family before stream crossings. The direct flux check requires periodic or zero-net-flux data. A stable cone and a positive quadratic form are distinct tests.

## Action expansion and field projection

Take a particle volume Jacobian J_lab carrying a fixed collection of tags. Rest count density is proportional to 1/(J_lab u⁰), so the second-order correction relative to a coordinate count perturbation contains −|v|²/2. For the scalar magnitude H/A=√[(1+εp)²−ε²|q|²], the ε² coefficient is −|q|²/2. In units A⁴ the Hessian on (H/A,ρ/ρ₀) at the origin has entries 3D, −hμ and −hb. Substitution of the two second-order norm terms contributes −G|q|²/2 + h|v|²/2 to the action integrand. The mixed term −hμpr is linear in ψ_t when r is represented by −div ξ. The corresponding Legendre subtraction cancels that term. Keeping a freely varying density as a second scalar velocity would instead give an incorrect momentum and positivity test. Zero second-order mean count is needed in this particular coefficient comparison. It is absent from the separate linear energy balance.

For a second check multiply the diagonal quadratic in F01 by two and write R=r−3p, w=q+v. Completing the squares at fixed 4K≠0 with P=p+hbR/(4K), J=−q+h w/(4K) gives exactly

    2𝓔 = 4K(3P²+|J|²) + [h/(4K)] [ bD R²+G|w|² ].

The p cross term is cancelled by 4K= D+3hb. The q cross term cancels by 4K=G+h. In the first component the result is 3D p²+hb r². In the spatial components it is G|q|²+h|v|². On the strictly positive branch 4K>h>0, D>0, b>0 this quadratic is positive. Its relative part divided by D is precisely the relative weight bR²+(G/D)|w|² in [R414](../R414/NOTES.md), up to a common factor. When both D and G are negative, a positive auxiliary norm on the relative variables at b>0 would not imply positivity of this action quadratic. The completion cannot be used at K=0.

## Exact coefficients and singular cases

For F=fz+λz² the energy test gives G=4C−fz+2λz², D=4C−2λz² and b=2λz/(f+2λz). On the positive branch the cone inequality b≤2K/(2K+h) reduces to 2λ²z³≤Cf. With C=f=z=1 and λ=1/8 this gives G=13/4, D=15/4, b=1/5, y=13/75 and a positive local quadratic. At λ=15/8, same C=f=z=1, G=27/4, D=1/4 and b=15/19 are positive even though y=405/19. Mere positivity would miss this failure. At λ=2, C=f=z=1, D vanishes. The admissibility relation there is G div w=0. It has no solved derivative for arbitrary mean p, consistent with the displayed failure of uniqueness.

The K=0 defective branch admits an independent resonance check. Put a=k/√3 and write R=cos(kx)cos(at). The forced oscillator for the p amplitude has right-hand side −(3b−1)k² cos(at)/9. Since (∂ₜ²+a²)[t sin(at)]=2a cos(at), its zero-position and zero-speed response is −(3b−1)kt sin(at)/(6√3). Integrating q_t=∇p gives the stated sine-minus-phase-cosine factor and respects both zero initial scalar marks. At b=1/3 the forcing disappears. The independent systems then avoid defect even at equal speeds as long as D≠0.

The untuned dust limit has initial w=1 in amplitude and density excursion √[G/(bD)] at a quarter relative period. The tuned fixed-path f=4,C=z=1 polynomial in R414 instead gives θ/b=(2+λ)/(2−λ)→1. This verifies why tuned endpoint data alone cannot select a uniform pressure bound without identifying how coefficients approach that endpoint. The audit covers the linear action and a pressure parent chosen before seeing detector data. It supplies no calibration of a material pressure law.

03:05 UTC. The action, cone criterion, singular rank and repeated-speed obstruction agree under these hypotheses. The zero flux boundary assumption is needed to convert the local identity into a conserved integral.
