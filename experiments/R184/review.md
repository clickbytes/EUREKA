# R184 · Independent hand checks · 2026-12-23

[Plan](PLAN.md) 0253884. [R181](../R181/review.md) supplies the static pressure balance. The conserved radiation preparation and reversible wall law are additional assumptions. Let R₀ be a candidate equilibrium, A₀ = 4πR₀², u = U(R₀) > 0, x = A/A₀ and w(x) = W(A₀x)/u.

## F01–F02 · Sign and stiffness

Since p = U/(4πR³), dU/dR = −U/R. Thus UR is a positive constant and U/u = x^(−1/2). The total potential F = U+W gives

    F_R = −U/R + 8πRσ = −A(p−2σ/R).

Outward excess pressure lowers energy on expansion. Balance gives A₀σ₀ = u/2 or w′(1) = 1/2. Differentiating before substituting this equality gives

    K = F_RR(R₀) = 3u/R₀² + (8πR₀)² W″(A₀)
                  = (u/R₀²)[3 + 4w″(1)].

As an independent check, p_R = −4p/R and (2σ/R)_R = 16πW″ − 2σ/R². At balance the derivative of the pressure difference is −K/A₀. K is in N/m. Positive K restores locally and negative K reverses the response. No inertia or frequency follows.

## F03 · Two-sided saturation

The local inequality is w ≥ |xw′|. Near equilibrium the derivative is positive. Equality at the center means w(1) = 1/2. Then g = w−xw′ has a two-sided minimum zero. Since g′ = −xw″, one gets w″(1) = 0 and K = 3u/R₀². Also g″(1) = −w‴(1) ≥ 0. Equality at one radius does not require globally linear W. For example w = x/2 − (x−1)³ gives g = (x−1)²(2x+1) and w′ > 0 near one. In contrast w = x/2 − (x−1)² satisfies the center equality and balance but has K = −5u/R₀². Its g = (x−1)(x+1) is negative immediately to the left. Checking just the center would admit this invalid two-sided example.

## F04 · Powers and matched local laws

Using any positive reference area A_ref and energy W_ref, let y = A/A_ref and u_ref be the radiation energy there. A power wall W_ref y^α satisfies the inequality precisely for |α| ≤ 1. Balance requires 2αW = U. Thus α ≤ 0 never balances for positive radiation, including α = −1/2. Every α > 0 has one formal positive root

    y = [u_ref/(2αW_ref)]^[1/(α+1/2)].

The root is admissible only for α ≤ 1. There W/U = 1/(2α) and K = (1+2α)u/R₀². The pressure force is outward below the root and inward above. No admissible positive power gives a negative K.

For exact local counterexamples set h = x−1 and

    w(x) = 2 − x^(−1/2) + λ hⁿ,   |h| ≤ 1/16,  |λ| ≤ 1,  n = 2,3,4.

All share w(1) = 1 and w′(1) = 1/2. Throughout this two-sided interval, x^(−1/2) < 16/15 and n|h|^(n−1) ≤ 1/8. Hence w ≥ 2−16/15−1/256 > 9/10, while |xw′| ≤ 8/15 + 17/128 < 7/10. Even xw′ stays positive since x^(−1/2) ≥ 16/17. The energy bound holds strictly with fixed law parameters once the example is chosen. For n = 2 the total F/u = 2 + λ h² has K = 8λu/R₀². Taking λ = +1 and −1 yields opposite signs at identical energy, pressure and tension.

## F05 · Zero quadratic term

For n = 4 the same examples at λ = +1 and −1 give a strict minimum and a strict maximum with K = 0. At n = 3 and λ = 1 the energy crosses its equilibrium value, while λ = 0 gives a locally flat total potential. In all cases p−2σ/R = −2uλn x h^(n−1)/(AR), so the cubic example has inward pressure difference on both sides. The sign of a single expansion test cannot discriminate it from a quartic minimum. Even a zero residual at one finite expansion need not imply local neutrality. These distinctions concern only the specified radial energy path and preserve the scope of the [STO pressure note](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/docs/pressure-radiation-stress.md) at 27f8d868ed16cc121bd908dd641cb5859611d6a4.
