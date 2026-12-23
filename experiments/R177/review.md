# R177 · Independent hand checks · 2026-12-23

[Plan](PLAN.md) 84766f5. [STO E2](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/proofs/correspondence.py) at 27f8d868ed16cc121bd908dd641cb5859611d6a4 supplies the positive square-root substitution. The checks concern the stated point probes only.

## F01–F02 · Form and normalization

With coordinates in metres, dτ = √(−g(dx,dx))/c in seconds. Write Ω = m/M > 0 for constant reference mass M. Then h = Ω²g gives dτ_h = Ω dτ and −Mc² dτ_h = −mc² dτ in J s. Dropping the positivity assumption would introduce |Ω| in the square root.

Conversely, square the equal densities at an event. The symmetric tensor B = h − (m/M)²g vanishes quadratically on the open timelike cone. Fix a timelike V and any W. The polynomial B(V+tW,V+tW) vanishes for all sufficiently small t, so its quadratic coefficient B(W,W) vanishes. Polarization yields B = 0. For fixed Mᵢ every mᵢ/Mᵢ must therefore be identical. With free constants, constant pairwise mass ratios suffice via Mᵢ = mᵢ at one common event. Rescaling every Mᵢ by λ > 0 divides h by λ². As a check, profiles m and 2m fail for equal reference masses but work for M and 2M. Different powers of a constant background still have constant ratio.

## F03 · Projected acceleration

Varying −mc√(−g(x′,x′)) at fixed endpoints, then using g-proper time, gives ∇ᵤ(mu) = −c² grad_g m, with g(u,u) = −c². Thus a = ∇ᵤu = −c² grad_g ln(m/M) − u[ln(m/M)]u. Its contraction with u vanishes. For l = ln Ω, the conformal connection correction on (u,u) is 2u[l]u + c² grad_g l. Replacing u by u/Ω contributes −u[l]u inside the common Ω⁻² factor, leaving exactly the same force law.

In flat 1D, u = γ(c,U). The spatial component is γ⁴ dU/dt = −c²G − γ²U(T+UG), where G = m_z/m and T = m_t/m. Simplification gives −(1−U²/c²)(c²G+UT) for dU/dt as in [R176](../R176/RUN-001.md). At rest the profiles M exp(±λz) give opposite accelerations ∓c²λ even at z = 0 where the masses agree.

## F04 · Clock and phase controls

For angular phase increments ΔE dτ/ℏ, a fixed target gap E₀ requires ΔE = ΩE₀ pointwise for equality on every short segment. A gap proportional to mc² with fixed positive multiplier works. Constant original gap with nonconstant Ω generally fails. For Ω = exp(λz), a controlled path at z = 0 hides the discrepancy. Even equality of a complete integral need not imply local equality. On a static path with Ω = 1, ΔE = E₀[1 + ε sin(2πt/T)] for 0 < ε < 1 gives the same phase over one period as E₀. Null tangents have zero length in both conformal metrics for every Ω, so this check cannot determine the factor or define a timelike probe clock.

## F05 · Distinguish the path quantifiers

With common g, the same timelike path admits the same g-proper-time parameter up to origin and orientation. For matching initial u, equality of paths forces equality of g-accelerations. Subtraction makes grad_g ln(m_A/m_B) parallel to u. Two nonparallel timelike directions at each event already force that vector to vanish. Connectedness gives constant ratio, sufficient by F02 with free normalization. A single direction can miss a temporal gradient. In flat space m_A = M exp(ωt), m_B = M share every rest line but give different accelerations at nonzero U when ω ≠ 0.

For constant masses, g = diag(−1,1,1,1) and h = diag(−4,1,1,1) have zero Christoffel symbols in the same coordinates. Every original timelike line is timelike and straight for h, but h is not conformal. This refutes uniqueness for reproduction of all original paths or comparison on common directions. The line tangent (1,3/2,0,0) is spacelike for g and timelike for h, so this example fails for exact two-way equality of timelike path sets.

Under two-way equality the tangent cones coincide by local existence in every direction. In a g-orthonormal basis the common null vectors (1,±n) for unit spatial n force h₀ᵢ = 0 by subtraction and hᵢⱼ nⁱnʲ = −h₀₀ by addition. Hence h is positive conformal to g. Comparing its geodesics with the effective metric (m/M)²g by the same two-direction projection forces the relative conformal factor to be constant. Even this stronger path information leaves absolute normalization free.
