# C · What the phase actually integrates

Use R159 §§1, 5 and 6. The internal coordinate x, U=U₀+x=B+M and J are in joules. Set B'=b, M'=1−b and require M/r³+J>0 throughout the Legendre branch, r=√(1−β²), β=v/c. A prime here is a derivative in x. At p=L_v with L=−B−Mr+Jβ²/2,

    H_x|p = (pv−L)_x|p = −L_x|v = b+(1−b)r−J'β²/2.

This is dimensionless. At rest it is unity. When J'=0 the limits b=0 and b=1 are r and 1. In the compensated model J'=b it is r+b(1−r)²/2. For nonzero β it differs from the affine process rate b+(1−b)r by −bβ²/2 and from r by a term beginning at bβ⁴/8. Thus matching both that process and compensation at a nonzero speed requires b=0 **if** the process is identified with H_x and D=r. The first-order rate b+aD with a=1−b in time-matters proofs/D1-068.md (4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1) supplies neither this coupling nor a finite phase law. A monotone positive clock would also need positive response.

## Two different integrations

Let Q=x₂−x₁>0. For two stationary levels of the same momentum, assume coherent overlap, recoil and external phases corrected, and a calibrated independent lab time T. Choose the beat sign so that the unwrapped phase is Δφ=TΔH(p)/ℏ. Then

    ℏΔφ/(QT) = (1/Q) ∫ H_x(p,x) dx.

At fixed p, β is determined implicitly by cp=β(M/r+J). Differentiating gives β_x=−β[(1−b)/r+J']/(M/r³+J). Treating r as constant in this integral generally fails. Phase modulo 2π gives a family of normalized rates spaced by 2πℏ/(QT). The integral is a secant, undefined at Q=0 even though H_x exists.

At fixed v with endpoint momenta p₁,p₂, integrating −L_x instead gives

    Y(v) = −ΔL(v) = ΔB+rΔM−β²ΔJ/2.

This is in J. In an ideal plane-wave comparison along a common path x_lab=vT the spatial term subtracts vΔp, giving TY/ℏ under the same phase convention and independent control of launch, path and readout. A calorimetric measurement of Y does not implement that interference experiment.

An independent check uses convexity. With D_i(p,q)=H_i(p)−H_i(q)−H_i'(q)(p−q),

    ΔH(p₁)−Y=D₂(p₁,p₂)≥0,   Y−ΔH(p₂)=D₁(p₂,p₁)≥0.

Equality for a strictly convex branch requires p₁=p₂. At rest both gaps vanish. These inequalities need a common momentum domain and the same two endpoint Hamiltonians. An unaccounted stress contribution to measured momentum invalidates the canonical identification.

## Two worlds

Perturb J by ε[(x−x₁)(x−x₂)]² with ε in J⁻³. Both J and its derivative are unchanged at the endpoints. Strict Hessian positivity persists on compact branches for small enough amplitude. Thus the endpoint Hamiltonians, p-to-v maps, local endpoint responses and both finite differences agree exactly. Interior responses can differ, directly at fixed v and also at fixed nonzero p since the interior H changes (its derivative in ε is −β²[(x−x₁)(x−x₂)]²/2). Since that change vanishes at both ends its derivative in x cannot vanish everywhere. An unrestricted interior perturbation need not preserve pointwise compensation. The alias applies when that condition is being tested rather than imposed.
