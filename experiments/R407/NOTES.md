# R407 · A clock wave and a density defect can coexist

E-362 · Conditional · [plan](PLAN.md) · [check](check.py) · [journal](../ORR/JOURNAL.md). Inputs and versions in the plan. Coordinator, 2026-12-25 UTC, 02:59. The zero-speed proposal preceded the plan. The first tempting argument, that real characteristic speeds imply a uniformly bounded linear solution map, fails below.

## F01 · Frozen equations

Use [R405](../R405/NOTES.md) in a flat periodic cell, t=ct_lab in metres and the same spatial units. Write φ=A(t+ψ), ρ=ρ₀(1+r), v the dimensionless velocity perturbation. Then √X=A(1+ψ_t) at first order and n has spatial part −∇ψ. The particle force is −∇ψ_t. Thus for p=ψ_t, q=∇ψ, w=v+q, α=fρ₀/(4CA³)>0 and scalar equation 4C div(X∂φ)+f div(ρn)=0 the linear parts are

    w_t=0,    q_t=∇p,    r_t=div(q−w),
    3p_t=div q+α(r_t−div q)=div(q−αw).

The last equality eliminates the density derivative via number conservation. All four variables are dimensionless. α is dimensionless because A has units m⁻¹ and ρ₀ has units m⁻³. The sign of α uses the negative particle term. See [R406](../R406/NOTES.md) for a separate derivation.

## F02 · Respect the gradient constraint

For a nonzero Fourier direction e, only q_L=e·q is free because curl q=0. The transverse w stays constant and makes no divergence. Writing Q=q_L−αw_L and R=r−3p in that direction, ∂ denotes the longitudinal derivative. The independent blocks reduce to

    (p,Q)_t = [[0,1/3],[1,0]] ∂(p,Q),
    (R,w_L)_t = [[0,α−1],[0,0]] ∂(R,w_L).

The speed magnitudes in ordinary units are c/√3 and zero. The k=0 mode has no derivative. Mean q is zero for a periodic potential. A spatially constant p changes the homogeneous phase linearly and needs no wave estimate.

## F03 · The exceptional coefficient

At α=1 both static variables are constant. The sum of 3|p|²+|Q|²+|R|²+|w|² over modes with any fixed Sobolev weight is conserved on the curl-free sector. The transformations and inverses are uniformly bounded in direction. At α≠1 the static block has a double eigenvalue and one eigenvector. The co-moving or divergence-free subspace hides the defect. For a fixed frequency cutoff the linear propagator remains bounded on finite times, with a bound depending on that cutoff.

## F04 · A compatible sequence

Fix length L and period 2πL. Use integer j≥1, w=e₁ j^(−s) sin(jx/L), q=αw, p=r(0)=0. A potential is −αL j^(−s−1) cos(jx/L). Take s≥0 and measure H^s using x/L. Then q,w,v stay constant in time and

    r=(α−1)(t/L) j^(1−s) cos(jx/L).

Initial H^s norms are uniformly bounded, final density norm grows as |α−1|(t/L)j for fixed t>0. Initial and final mean density perturbations vanish. Scaling every input further by j⁻¹ gives vanishing initial norm and nonvanishing final norm. An arbitrarily small common factor preserves the ratio. This is a linear failure of continuity at equal regularity. It is not a nonlinear solution sequence or proof of exponential growth.

## F05 · Distinguish the choice of norm

Put Q_vec=q−αw. Then 3p_t=div Q_vec and (Q_vec)_t=∇p. Integration by parts with periodic boundary gives conservation of 3‖p‖²+‖Q_vec‖² and its derivative-weighted versions. For the static pair the exact formula yields

    ‖r(t)‖_s ≤ ‖r(0)‖_s + 3‖p(t)−p(0)‖_s + |α−1| t ‖div w(0)‖_s.

One extra longitudinal derivative controls this estimate. The same issue occurs in the passive pressureless tracer limit α→0. It is therefore insufficient evidence of an intrinsic instability of the proposed clock. Whether a pressure or dispersion mechanism can regularize density without introducing another clock law is open.

**Obstruction.** With common H^s data on the periodic constrained sector, the linear solution map is bounded at fixed positive time exactly when α=1. The clock gradient alone remains bounded at any fixed finite α.
