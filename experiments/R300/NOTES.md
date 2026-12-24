# R300 · D2 · Gravitation, translated

2026-12-24. [Plan](PLAN.md) · [Run](RUN-001.md) · [Cards](../../translation/D2.json) · [Check](check.py). STO is read at its pinned commit. All physics formulas below are standard results, sources not opened, unless an STO or reconstruction line is named. This is a translation, not a derivation of gravity.

## Common premises

- Units ħ = c = 1. Scales v, Λ, M. `G = M^-2` up to a pure number.
- Electron mass `y v`: response (1,0,0). Nucleon mass: (fp, 1−fp, 0), fp = 0.048 (STO bridges.md, N5). Proton and neutron are given the same fp. Electrons and nuclear binding in body masses are neglected.
- Rod: `a_B = 1/(α y v)`. Clock: an electronic transition, `ω = α² y v`.
- A macroscopic body is a fixed number N of nucleons. A length is a fixed number n of rods.
- Held fixed everywhere: α, Yukawa couplings, pure numbers. A response is defined only with its held list.

## F01 · D2-01 · Inverse-square law

1. `F = G m1 m2 / r²`.
2. In ħ = c = 1, `F r² = G m1 m2 = N1 N2 (m_p/M)²`. It has no dimension.
3. `d ln(F r²) = 2 fp dln v + 2(1−fp) dln Λ − 2 dln M`.
4. F itself at `r = n a_B` carries two more powers of v. It has dimension 2 and is not observable alone.

**Objective form.** `F r²`. It does not depend on how r is measured. **Status RESPONDS.** Read by matter. The response uses S2 (two-origin mass) and the ratios named in F3. STO is silent about the law itself: [FR08](../../reconstruction/FR08.md) records that STO gives no premise for flat three dimensions, flux conservation or the value of G. L8 obtains 1/r for a scalar by assuming a massless linear field in three dimensions. **Limits.** Static or slow point bodies; no self-gravity binding. A field that follows v/Λ adds a composition-dependent part to the force (F05).

## F02 · D2-02 · Gravitational redshift

1. Static weak field, `N = 1 − U`, U = GM_s/r > 0. Observer at U = 0.
2. Emitter clock of kind k has local frequency `ω_k(U) = ω_k0 (1 + (s_u + K_k β) U)`. `s_u` is a universal part, `β = d ln(v/Λ)/dU`, `K_k = d ln(ω_k/Λ)/d ln(v/Λ)`.
3. The light keeps its frequency along static time. The observer at N = 1 receives `ν_obs = N(U) ω_k(U)` and compares it with its own clock of the same kind, `ν_ref = ω_k(0)`. So `z_k = ν_ref/ν_obs − 1 = 1/[(1−U)(1+(s_u+K_kβ)U)] − 1`.
4. To first order `z_k = (1 − s_u − K_k β) U`. U here is the metric part `N = 1 − U`. It is not the potential read by free fall. `s_u` is not an anomaly. A body B falls with `U_B = (1 − s_u − f_B β) U`, so against it `z_k = (1 + α_k) U_B`, `α_k = −(K_k − f_B) β` to first order.
5. Hence `z_j − z_k = −(K_j − K_k) β U`. The universal part cancels.

Step 5 is S2 (only v/Λ is compared by two kinds) applied at two places, as in S3 ("clocks and free fall test the same number"). `s_u` is not observable through two clocks; STO E2 says a universal variation is a metric for matter, so it is inside the measured U.

Example. Optical clock, `K = 1`. Caesium hyperfine, `ω ∝ α⁴ g_Cs m_e²/m_p`, `K = 2 − fp + kg`, kg = d ln g_Cs/d ln(v/Λ), unknown here. So `z_opt − z_Cs = (1 − fp + kg) β U`.

**Response of z** (same kind, source of N nucleons, radius n rods): (1+fp, 1−fp, −2). **Status RESPONDS** by the precedence rule: z counted against a clock of the same kind moves with the scale ratios. Read by both: clocks are matter, transport is light. STO E8 ("matter at rest reads N") restates the universal part. STO gives no premise for the field equation that fixes U = GM/r. **What is held.** With the radius held in metres of some other standard, the exponents change. β, K and s_u are held. **Measurement, quoted from STO only.** Clock coupling to potential < 1.0·10⁻⁶ per unit potential (bridges.md, N5, Lange et al., abstract); free fall gives 2.5·10⁻¹² (N2). Not re-read here. **Limits.** First order in U, static, α fixed. These responses compare configurations with fixed N and fixed size in rods. They are not the drift law of a self-gravitating body; F04 does use a drift law for its orbit.

## F03 · D2-03 · Deflection and delay of light

1. PPN weak field: `θ = 2(1+γ) GM_s/b`, one-way delay `Δt = (1+γ) GM_s ln(4 r1 r2/b²)`.
2. STO E2 and E8: a share f of the potential is a universal scale variation `Ω² = 1 − 2fU`, the rest is a GR-form metric with `U_g = (1−f)U`.
3. `g00 = −(1−2U_g)Ω² → −(1−2U)`. `g_xx = (1+2U_g)Ω² → 1 + 2(1−2f)U`. So `γ = 1 − 2f`.
4. `θ = 4(1−f) GM_s/b`.
5. Ratio with the redshift of the same body at its radius R: `θ b/(z(R) R) = 4(1−f)`. No scale is left. This holds for β = 0, or for z read by clocks that scale like the matter that measures GM; otherwise it is `4(1−f)/(1+α_k)`.

**Response** of θ, and of `ω Δt`, at fixed N and lengths in rods: (1+fp, 1−fp, −2). The log in Δt is fixed when r1, r2, b are fixed in rods. **Status RESPONDS** by the precedence rule. E8 and E8c restate the γ law. The response is the same as for U and comes from no special property of light. Read by light. STO gives no premise for the source law GM/b or for the GR form of the non-universal part of the metric. **Bound quoted from STO** (E8b): f ≤ 1.25·10⁻⁵ at 2σ for the Sun (Cassini; STO says confirmed by search, not read in full). **Limits.** Static, weak field, constant f, clocks of one kind for z. E8 does not cover a composition-dependent variation. These responses compare configurations with fixed N and fixed size in rods. They are not the drift law of a self-gravitating body; F04 does use a drift law for its orbit.

## F04 · D2-04 · Kepler's third law

1. `T² = 4π² r³/(G M_tot)`. In atomic units `(ωT)²/(r/a_B)³ = 4π²/(G M_tot ω² a_B³) ∝ 1/(G M_tot m_e)`.
2. Slow drift of masses and G. The force stays central, so the relative angular momentum `J = μ r² Ω` is conserved exactly (rotation symmetry). The radial action is an adiabatic invariant; with J it fixes the eccentricity, `e² = 1 − J²/(J_r+J)²` (standard result, source not opened).
3. Circle: `μΩ² r = G M1 M2/r²` with J gives `r = J²/(G μ² M_tot)`, `T = 2π J³/(G² μ³ M_tot²)`.
4. All masses ∝ m_p: `r ∝ M²/m_p³`, `T ∝ M⁴/m_p⁵`.
5. In rods and ticks:

| Quantity | v | Λ | M |
|---|---|---|---|
| r/a_B | 1−3fp | −3+3fp | 2 |
| ωT | 1−5fp | −5+5fp | 4 |
| (ωT)²/(r/a_B)³ | −1−fp | −1+fp | 2 |
| ωT at fixed r/a_B | −(1+fp)/2 | −(1−fp)/2 | 1 |

**Status RESPONDS.** Read by matter. STO has no premise about orbits or the inverse-square force; L12 takes the Newtonian force as input. Held: J and the radial action, so the eccentricity is constant. **Why the held quantity matters.** At fixed radius the period goes as M¹. The drifting orbit does not keep its radius; it keeps J, and the period goes as M⁴. The third law relates r and T at one time and holds along the drift; it does not say how either moves. **Limits.** Two bodies, no torque, no mass loss, drift slow against the period, nonrelativistic. A space-dependent field adds forces (F05); a momentum exchange with the drifting field is assumed absent (it keeps rotation symmetry). No measured drift of orbits was opened.

## F05 · D2-05 · Free fall

1. A body with `m(x)` at rest: `a = −c² ∂ ln m` (S3) on top of the metric fall.
2. For `m = aΛ + bv`: `∂ ln m = ∂ ln Λ + f ∂ ln(v/Λ)`, f = bv/(aΛ+bv).
3. Difference: `a_A − a_B = −c² (f_A − f_B) ∂ ln(v/Λ)`.
4. With `v/Λ` following the potential, `η_AB = |(f_A − f_B) β|` to first order (the sign depends on the sign convention for a and U).
5. `d f/d ln(v/Λ) = f(1−f)`, so `d ln(f_A − f_B)/d ln(v/Λ) = 1 − f_A − f_B`. At fixed β, η has response (1−f_A−f_B, −(1−f_A−f_B), 0).
6. Fall time over n_h rods near a body of N nucleons and radius n_R rods: `ωt` has response (−(1+fp)/2, −(1−fp)/2, 1).

**Status RESPONDS** by the precedence rule; S3, with L12 for the Newtonian limit, states the departure. The fall-time response is the strength of gravity (F01), not new content. At β = 0, which all quoted bounds allow, η = 0 and its response is not defined. Read by matter. S3 states the departure from universal fall. It does not derive universal fall: β = 0 is an input ([FR07](../../reconstruction/FR07.md): constant mass ratios and one metric are needed premises). **Bound quoted from STO** (N2): |β| < 2.5·10⁻¹². **Limits.** β is held fixed by choice; in a field model β also depends on v/Λ, and then the η response is not this one. Two-origin model, α fixed. These responses compare configurations with fixed N and fixed size in rods. They are not the drift law of a self-gravitating body; F04 does use a drift law for its orbit.

## Observations

- `z`, `θ`, `ωΔt` have one and the same response, (1+fp, 1−fp, −2). They are one number, U in rods, times pure numbers. The same number inverts into the Kepler combination. This is an identity, not three tests.
- A drifting orbit is far more sensitive to M than the fixed-radius reading: exponent 4 against 1. A card that says "at fixed radius" would give a different answer for the same words "period in atomic ticks".
- `d ln(f_A−f_B)/d ln(v/Λ) = 1 − f_A − f_B` is a small exact identity of the two-origin mass. It is second order and has no practical use at present bounds.
- Sign conventions differ inside STO: L12 writes `m = m0(1+sU)`, L8 writes the shift of ln m as `−dfU`. I see no contradiction; s = −df. An author may want one convention.
- D2-02 anomaly and D2-05 η are two readings of one β (S3: clocks and free fall test the same number), not two independent tests. With the same β, `|z_j − z_k| ≤ |K_j − K_k| × 2.5·10⁻¹² × U` (N2, quoted from STO).
- The F05 fall time is the F04 fixed-radius row up to sign and halves.
- E9 and E9b state no condition on v/Λ. They hold as written when v/Λ is constant. Otherwise `d ln N = −dP/(ε+P)` is the rate of clocks that scale like the fluid's mass, one common scaling assumed; other clock kinds read an additional `(v/Λ)^(K_k−f)`, and a mixture with different f is not covered. Scope note for the author of STO; not a proved contradiction. This rests on an argument from E2, not on a full derivation.
