# R176 · Independent hand checks · 2026-12-23

[Plan](PLAN.md) 4b901a1. One external scalar mass in the same 1D laboratory as [R175](../R175/RUN-001.md). Write β = U/c, q = 1−β², γ = 1/√q, G = m_z/m and T = m_t/m. Hold c, m and the local partial derivatives fixed in speed limits. All accelerations here are dU/dt.

## F01–F02 · Sign and branch

For |U| < c, positive m and forward time, the square-root Lagrangian gives p = γmU in kg m/s and E = pU−ℒ = γmc² in J. Then E²−c²p² = m²c⁴ and E > 0. The kinetic truncation gives p₀ = mU, E₀ = m(c²+U²/2), so E₀²−c²p₀² exceeds m²c⁴ by m²U⁴/4 for nonzero U.

The force equation is γ³m U̇ + γU(m_t+Um_z) = −c²m_z/γ. Dividing by γ³m and combining U² + c²q = c² yields

    U̇ = −q(c²G + UT).

Both terms have units m/s². Differentiating E along the trajectory cancels the convective term, giving dE/dt = c²m_t/γ in watts. Static fields conserve E. For m = m₀ exp(ωt), p is constant and positive ω slows either sign of nonzero velocity. Constant mass gives no acceleration. An independent inversion uses U = c²p/E, ṗ = −c²m_z/γ and Ė = c²m_t/γ, recovering the same sign and factor q.

## F03 · Lost orders

At fixed c, expand ℒ/(mc²) = −1 + β²/2 + β⁴/8 + O(β⁶). The omitted quartic contributes β³/2 to p/(mc) and 3β²/2 to (∂p/∂U)/m. It contributes 3β⁴/8 to E/(mc²). Thus the truncation does not establish a correct quadratic term in acceleration. Direct subtraction of R175 gives exactly

    U̇ − U̇₀ = (3/2)U²G + (U³/c²)T.

The leading discrepancy at fixed nonzero G is quadratic, and when G = 0 but T ≠ 0 it is cubic. At one nonzero speed the terms can cancel if G = −2UT/(3c²). Agreement at that speed alone is inconclusive.

## F04 · Matched event and opposite velocities

For A minus B, replace G,T by ΔG,ΔT. Let D₊,D₋ be their acceleration differences at +U and −U for 0 < U < c. The half-sum and half-difference are −qc²ΔG and −qUΔT. For R175 the corresponding expressions are −(c²+U²/2)ΔG and −UΔT. Thus the even and odd parts recover separate gradients only with a specified action. At rest the temporal coefficient vanishes. A common positive field multiplying both masses cancels from these differences at matched velocities, though it may alter individual accelerations.

## F05 · Exact witness and boundary

Take m_A = m₀ exp(λz), m_B = m₀, λ > 0 in m⁻¹, and U = c/10. The square-root difference is −99c²λ/100. The truncated difference is −201c²λ/200. Subtracting in this order gives +3c²λ/200. Both accelerations point toward decreasing mass for A, B is inertial, and reversal leaves the witness unchanged. At rest both yield −c²λ. Rest agreement cannot select an action.

As U tends to either boundary ±c from inside, U̇ and Ė tend to zero while E and |p| diverge at fixed positive mass. These are limits of coordinate quantities, not states at |U| = c. In particular γ³U̇ need not vanish. The truncated polynomial has no justified boundary prediction. This comparison checks the conditional mathematics only.
