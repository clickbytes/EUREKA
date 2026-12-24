# R219/F02–F03 · Exact amplitude-phase equations, rays and conserved flux

[Frozen plan](PLAN.md) b2d325e. Source STO 27f8d868ed16cc121bd908dd641cb5859611d6a4, S2, E2 and T2; prior EUREKA [point action](../R177/force.md) and R218 conformal force. The new premise is a neutral complex scalar field obeying the specified test equation. The metric and positive mass profile are prescribed, smooth and real, with no backreaction or detector coupling.

## F02 · Exact phase and amplitude equations

Use signature (-,+,+,+), x⁰=ct in m, scalar wave operator □=∇_μ∇^μ and real potential V=ξR+m²c²/ℏ² in m⁻². On a local nonvanishing smooth patch, put

    ψ=A exp(i S/ℏ),  A>0,  S real in J s,
    p_μ=∇_μ S.

A phase branch may be chosen locally. At nodes or where no smooth phase can be selected, this representation is not assumed. Differentiate directly:

    exp(−i S/ℏ) □ψ
      = □A − A p²/ℏ² + (i/ℏ)[2 ∇A·p + A □S].

Since the field equation is (□−V)ψ=0, its real and imaginary parts are exactly

    p²+m²c²+ℏ²(ξR−□A/A)=0,
    ∇_μ(A² p^μ)=0.

Here p²=g^{μν}p_μp_ν is signed and has units kg² m²/s²; the curvature and amplitude Laplacian both have units m⁻². No slow-amplitude argument is needed for either identity. Complex V would introduce a source in the transport equation; its reality is essential.

### From the Hamilton–Jacobi relation to the ray equation

In the leading short-wavelength limit the two terms in brackets are small on the momentum scale. The positive mass-shell Hamilton–Jacobi relation is then p²=−m²c². Differentiate it using torsion-freeness (∇_ν p_μ=∇_μ p_ν):

    p^ν ∇_ν p_μ = 1/2 ∂_μ(p²) = −mc² ∂_μ m.

For future-directed timelike p♯, define U=p♯/m, U·U=−c². Expanding ∇_U(m U_μ) gives

    ∇_U U = −c² P grad ln m,
    P=I+U⊗U♭/c².

This is precisely the R177 point-action force for that local congruence, subject to the leading phase-shell premise. The geodesic branch follows if the projected mass gradient vanishes. A single phase field selects an irrotational momentum covector on its smooth patch; it does not construct an arbitrary family of classical rays or a caustic continuation.

A stronger exact identity states what is required to interpret finite-wavelength modes. Define

    M²=m²+(ℏ²/c²)(ξR−□A/A).

Where M²>0 and p♯ is future-directed, take the positive square root M and U=p♯/M. The same differentiation then yields the exact force −c²P grad ln M. In general M depends on the wave amplitude and background curvature, and differs from the stipulated material mass m. The force difference at a common U is determined by P grad ln(M/m). A small pointwise relative value of (M²−m²)/m² does not bound its derivative. For a fixed smooth g,m,ξ on a compact nonvanishing patch with a positive lower bound on m and families of amplitudes A having bounded first derivatives of □A/A (as well as bounded □A/A), ℏ→0 gives M→m in C¹. This supplies one sufficient controlled leading limit for the force law as well as the shell. More generally the relative correction and its first derivatives must be controlled; convergence of the ray velocity requires the selected phase-gradient branch to converge as well. A rapidly varying relative correction can be small in magnitude while its spatial derivative remains finite, so an amplitude-size estimate alone cannot establish the R177 force approximation.

If M²=0 the exact phase is null (or p=0), and normalization by M is forbidden. When M² vanishes identically on an open region and p is nonzero, the differentiated relation gives affine null rays along p♯, but isolated null points do not supply a null-ray congruence. If M²<0, p♯ is spacelike and there is no timelike mass-ray identification through the positive-shell branch. For the distinct massless leading model m=0, require a nonzero null leading phase gradient and negligible corrections relative to a characteristic momentum scale before recovering the affine null geodesic; the massive relative correction criterion is inapplicable at m=0.

### Exact forbidden-branch witness

Take flat spacetime, transverse spatial coordinates x,y and constants κ>|k|>0 in m⁻¹. The field

    ψ=exp(κx+i k y)

solves (□−m²c²/ℏ²)ψ=0 for m²c²/ℏ²=κ²−k²>0. Its amplitude is positive, S=ℏ k y is smooth, □A/A=κ² and p²=ℏ²k²>0. It is an exact local massive scalar-wave profile with spacelike phase gradient. The exponential spatial profile need not satisfy finite-energy boundary conditions and is used only as a local mathematical witness. It invalidates an unconditional identification of phase trajectories with timelike probes for arbitrary scalar-wave solutions. An analogous null branch at positive material mass uses ψ=exp(κy+i k(x−x⁰)), m²c²/ℏ²=κ². Both transport identities hold, and p has no timelike normalization.

## F03 · Conservation, conformal scaling and ray transport

Introduce the real scalar phase current

    j^μ = ℏ/(2i) [ψ* ∇^μψ − ψ ∇^μψ*].

Its normalization is fixed here for convenience; units are amplitude squared times momentum with the units of ψ left unspecified. The real potential implies

    ∇_μ j^μ = ℏ/(2i) [ψ* □ψ − ψ □ψ*] = 0.

On a smooth amplitude-phase patch, j^μ=A²p^μ and this reduces to the imaginary equation above. It is a conserved signed flux.

For a positive smooth Ω, transform gtilde=Ω²g and ψtilde=Ω⁻¹ψ. The phase S is unchanged, Atilde=Ω⁻¹A. Raising the phase covector with the new inverse metric gives ptilde^μ=Ω⁻²p^μ. Hence

    jtilde^μ=Ω⁻⁴ j^μ,
    sqrt(|gtilde|) jtilde^μ=sqrt(|g|) j^μ.

Alternatively the same weight follows from directly differentiating Ω⁻¹ψ in the bilinear definition; the derivative terms of real Ω cancel. In four dimensions the metric determinant density scales by Ω⁴, so

    ∇tilde_μ jtilde^μ=Ω⁻⁴∇_μ j^μ.

For a spacelike hypersurface Σ in the shared chart, use future unit normals n with n·n=−1. The covector normal transforms as ntilde_μ=Ω n_μ and the proper volume measure as dΣtilde=Ω³dΣ. The local density measured against that normal and its integrated flux transform by

    ρ=−n_μ j^μ,
    ρtilde=Ω⁻³ρ,
    ρtilde dΣtilde=ρ dΣ.

Thus the signed integrated flux on matching hypersurfaces is invariant when the integral exists, with an analogous invariant oriented hypersurface element for non-null timelike boundaries. This scaling is algebraic and does not by itself ensure ψtilde satisfies a chosen transformed wave equation; F01 supplies the operator condition for that interpretation. The density relation does not apply to a unit normal of a null hypersurface, since a null unit normal does not exist. Current density as a differential three-form still gives a directed flux where the appropriate directed surface element is used.

For future timelike leading rays p♯=mU, the transport law reads

    ∇_μ(m A² U^μ)=0,
    U(ln A) = −[∇_μ U^μ + U(ln m)]/2.

Here U(ln A) assumes a fixed amplitude reference if A carries units. Both terms in brackets have units s⁻¹. The amplitude weight necessarily includes the variable m by the specified current and momentum normalization. An exact finite-wavelength timelike phase branch uses M in place of m. The expression does not justify an unweighted probability-density law for amplitude alone. The weighted flux is conserved provided the leading transport equations are satisfied; on a valid conformal wave map with mtilde=m/Ω, Utilde=U/Ω and Atilde=A/Ω, the leading current transforms with the same Ω⁻⁴ factor.

### Exact exponential conformal witness

In flat coordinates x⁰,x¹ (metres), define uₙ=x⁰−x¹ and vₙ=x⁰+x¹. These are null coordinates, unrelated to the Higgs scale v. Let α>0 in m⁻¹, K=m₀c/2>0 in momentum units and A=1. Choose

    Ω=exp(αuₙ/2),
    m=m₀ Ω,
    S=−K[exp(αuₙ)/α + vₙ].

Then p⁰=K(exp(αuₙ)+1)>0 and p¹=K(exp(αuₙ)−1). The other components vanish. Directly,

    p²=−4K² exp(αuₙ)=−m²c²,
    □S=0,
    □A=0.

Thus the original wave ψ=exp(iS/ℏ) solves the flat variable-mass equation exactly, with no eikonal approximation. The original flux has j⁰=K(exp(αuₙ)+1), j¹=K(exp(αuₙ)−1), divergence zero. Since Ω depends on one null coordinate, □Ω=0 and the scalar curvature of Ω²η vanishes. The transformed ψtilde=Ω⁻¹exp(iS/ℏ) solves the constant-mass equation on Ω²η for every ξ in this example. This checks the zero-curvature-residual branch independently by applying the transformed density-form wave operator. The transformed current has density factor Ω⁻³ on slices x⁰=constant and those slices' volume factor Ω³. Local oriented flux elements coincide even though the numerical densities differ. The exact ray velocity obeys ∇·(mU)=0 with nontrivial m, verifying the variable-mass amplitude transport law on A=1. The field is local and no total flux over infinite spatial volume is assumed.

### Signed flux is not a general probability density

For a single future timelike phase branch, the density −n_μ j^μ is positive. General exact scalar fields can have interference, nodes, spacelike or past-directed phase gradients, and no global positive-frequency decomposition need exist on arbitrary time-dependent backgrounds. Even a superposition of positive-frequency modes can have negative local density. In flat spacetime with constant m, take two positive energies E₁=mc² and E₂=3mc², momenta p₁=0 and p₂=2√2 mc along x. The plane-wave superposition

    ψ=2 exp(−iE₁ t/ℏ) − exp(−iE₂ t/ℏ+i p₂ x/ℏ)

satisfies the same Klein–Gordon equation. At t=x=0, ψ=1 while j⁰=(2E₁−E₂)/c=−mc. This exact local counterexample does not deny the existence of positive global norms on restricted positive-frequency solution spaces in suitable stationary backgrounds. It does establish that the present algebraic current alone is insufficient to identify a local Born probability density. No quantization or detector model enters this result.

## Exact controls

Run `.venv/bin/python experiments/R219/wkb.py`. Tests use direct differentiation in a nontrivial flat amplitude-phase family, exact timelike/null/spacelike witnesses, the exponential conformal metric with its density-form operator and conserved flux, ray amplitude conservation and the signed local positive-frequency superposition counterexample. These verify the mathematical identities and stated branch obstructions. They do not establish that the stipulated scalar equation describes clocks, realistic charged probes or any particular quantum detector.
