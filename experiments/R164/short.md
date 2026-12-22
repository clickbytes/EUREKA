# R164 · A realization below one light crossing

Suppose 0<T<2R/c. We reproduce the exact full R159 energy and momentum curves, for **every** direction, every center |s|≤T/2 and every |β|≤b for a sufficiently small positive b. Exchange is free as in R161. This tests sharpness of the duration threshold when the observed neighborhood of zero is allowed to be small.

## A compact profile with a known tilted integral

Choose d>0, b>0 and times t₀,t₁ such that

    T/2+bR/c < t₀ < t₁ < (R−d)/c,     b<1.

Take a smooth radial bump ρ supported in |x|≤d with integral one. For a unit direction e and dimensionless speed parameter z∈[−1,1] define

    K_z(t,x)=χ(t) ρ(x−z c t e),

where χ is smooth, one on |t|≤t₀, and zero beyond |t|=t₁. Its support is strictly inside the ball R. On a measured cap the cutoff can be omitted from the **entire** spatial integral. Within the ball this follows from the margin at t₀. Outside, a nonzero translated bump would require |x|≤d+cT/2+b|x|, implying |x|<R. The rank-one affine change of variables on the cap therefore gives

    ∫ K_z(s−β n·x/c,x) dV = 1/(1+zβ n·e).

The determinant is positive even at z=±1. These are patterns of assigned energy or stress with zero energy flux. zc is not the velocity of an independently conserved piece of dust.

Average K_z over isotropic e and apply (1+z∂_z), calling the resulting spatial field L_z. It is smooth, even in z and has the same common compact support. Its cap integral is

    (1+z∂_z) Σ_{l≥0}(zβ)^(2l)/(2l+1) = 1/(1−z²β²).

The series and its derivative converge uniformly on the measured interval. The operation supplied the angular factor missing from a simple spherical mixture.

## Two smooth generators

Write ⟨·⟩ for the arcsine average over z, with probability density 1/(π√(1−z²)). Define

    P=⟨L_z⟩,               Q=⟨(L_z−L₀)/z²⟩.

Even Taylor expansion removes the apparent singularity at zero, including after any field differentiation. The endpoint weight is integrable. Both fields are smooth with units m⁻³. Substitution z=sin θ and the even sine-power recurrence give ⟨z^(2l)⟩=binom(2l,l)/4^l. Their respective cap integrals are 1/r and β²/r. The difference in the second integrand is essential for convergence.

Choose a normalized smooth static density ρ₀ positive on a neighborhood of the common compact spatial support inside the ball. Use

    u=Mρ₀+B P−(J/2)Q,     f=0,     p=(J−B)P−(J/2)Q,

where p denotes each diagonal spatial momentum flux, with zero shear. The cap integrals give A=M+(B−Jβ²/2)/r and G=β[(J−B)−Jβ²/2]/r as required. Transverse charges vanish. Horizontal integrals on the measured time interval give U=M+B and integrated isotropic stress J−B. For B=J these are exactly the integrated rest tensor readings of dust.

The ratios of P,Q to ρ₀ on their support are bounded. Choose M large, then W large enough that u and Wρ₀−u each dominate |p|. Assign the pressure −p to the complement. The total is static dust at every time, and the two smooth divergences are opposite. For fixed M>0 and W>M the same construction works for sufficiently small |B|+|J|. Only the chosen small speed interval is guaranteed. The margin shrinks as T approaches 2R/c. No microscopic interaction, fixed maximum source strength or matter flow at the pattern speed is assumed.
