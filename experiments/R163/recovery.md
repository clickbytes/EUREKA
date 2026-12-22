# R163 · Which local quantity is uniquely identified?

## Arm 1. Moving the origin of the cut

The measured signed combination is A(s,b)=(E′−v·p′)/r. Use dimensionless boost vector b=v/c, r=√(1−|b|²) and t=s−b·x/c. All data refer to one split in one common rest history. Assume smooth compactly supported spacetime **departures** from a known stationary reference, and write u,S for departures in energy density and flux. Then

    A(s,b)=∫ [u+b·S/c](t,x) d³x,
    ∂ₛA(s,b)=∫ g(t,x) d³x,     g=∂ₜu+div S.

Indeed the spatial divergence of S(s−b·x/c,x) is div S−b·∂ₜS/c. Its integral vanishes by compact support. With a fixed wall add the outward flux integral to ∂ₛA to get the bulk transform. Without that record the effective source includes a negative surface term. An unknown static exchange present in the reference cannot be found by differentiating these departures. Units of A, ∂ₛA and g are J, W and W/m³.

Use Fourier convention exp[−i(ωt+k·x)] with angular frequency ω and wave vector k. Changing the integration variable gives

    iω Â(ω,b) = ĝ(ω, ωb/c).

For each fixed nonzero real ω the right hand side is entire in the components of k by compact spatial support. An open set of boost vectors fills a real open set of k. If two histories agree there, the transform of the difference vanishes there, hence everywhere by the real analytic identity theorem. This holds for each nonzero ω. Continuity supplies ω=0, and Fourier uniqueness determines g. The use of all s can be reduced to the known interval containing all translated supports. Measuring a continuum of directions at one magnitude alone does not give the requisite open set.

The result identifies the net local power supplied to the selected part. Possible allocations among multiple source mechanisms remain indistinguishable. For a known closed total the complement receives the opposite. With all momentum components and an invertible boost, apply the same proof to each column of the symmetric tensor, using x⁰=ct. See kernel.md for the undetermined conserved part. No continuation of a finite table or stable statistical inversion follows.

## Arm 3. Small data can conceal large sources

Choose a compact spatial bump ψ (J/m³) where there is positive margin in each of two static dust shares, and a smooth compact dimensionless time profile a with a′ nonzero somewhere. Keep flux and stresses zero. Transfer the following density from one share to the other, with L a fixed length and integer N≥1,

    δu_N(t,x)=a(t)ψ(x) cos(N x₁/L).

Scale ψ once so joint dominance holds for all N. The source change is a′ψ cos(N x₁/L). Its L² norm squared tends to ||a′||² ||ψ||²/2 by the double-angle formula and integration by parts. Its amplitude stays bounded. The signed A reading is an integral of the oscillation against a(s−b·x/c)ψ(x). Integrating by parts m times in x₁ bounds its magnitude by

    (L/N)^m Σ_{j=0}^m binom(m,j) c^(−j) ||a^(j)||∞ ||∂₁^(m−j) ψ||₁.

The estimate is uniform over all s and |b|<1. The same proof replaces a by any fixed time derivative for errors specified on any finite number of center derivatives. Thus vanishing uniform errors in these data can conceal a nonvanishing L² source difference. This sequence is analytical. No finite sweep was performed. It has no uniform bound on spatial gradients. A prescribed length scale or a priori spatial regularity could change the stability question. This concerns A, not the raw boosted energy at arbitrarily large γ.

## Fixed magnitude check

For finitely many magnitudes b_j, even allowing every direction, take a compact smooth seed φ and the perturbation u=∏_j (Δ_x−b_j²∂ₜ²/c²)φ, with zero flux and stress. Give φ units of energy density times length to power twice the number of factors. Each factor annihilates the corresponding Fourier slice. A nonzero compact seed gives nonzero u by analyticity away from the zero set of the product. Its time derivative cannot vanish identically by compact support. Small amplitude inside two positive dust shares preserves dominance. This provides exact equal cap records with different power for the three speeds of P097 if one tries to use those readings to reconstruct an arbitrary source. It leaves the bounded curvature test intact.

In contrast, an infinite sequence of distinct subluminal magnitudes with a common open set of directions suffices for exact compact-support uniqueness. For each nonzero ω and fixed direction the transform is analytic in the scalar magnitude, including at the accumulation point even if it is 1. Its values on the sequence determine the whole line. The recovered cone contains a real open set. This statement offers no uniform stability.
