# R448: a ceiling on the drift from free fall and the expansion

[Plan](PLAN.md), [check](check.py). Units ħ = c = 1, M = reduced Planck mass, u = ln(v/Λ_QCD). Not blind, reviewed once ([review](review.md)); corrections at the end, not read again. No simulation, no literature search, no novelty claim. **Some sentences in the body are superseded: see the reader's note at the end.**

## Verdict

- A ceiling that does not depend on the potential exists: **|du/dt| today ≤ C √(Ω_φ(1+w_φ))**.
- **The plan's fail condition triggers in part.** C depends on one premise that the two-origin model does not make: how the field moves the common mass scale against the Planck mass (the number c below). Free fall on Earth measures β × α_E, not β.
- For a Higgs-portal coupling (c = 2/7): **C = 2.40×10⁻¹⁶ per year**, so x ≤ 2.0×10⁻¹⁶ √(1+w₀) with Ω = 0.7.
- With that coupling, clocks (1.04×10⁻¹⁶) are inside the region already excluded only if 1+w₀ < 0.27. For 1+w₀ = 0.05 the ceiling is 4.5×10⁻¹⁷.

## Premises

| | Premise |
|---|---|
| P1 | u = u(φ), one canonical scalar. β ≡ M du/dφ at today's φ. |
| P2 | α and Yukawas fixed. m = pΛ + qv, f_X = q_X v/m_X. |
| P3 | d ln Λ/dφ = c β/M against the Planck mass, the same for all matter. So α_X ≡ M d ln m_X/dφ = (c + f_X) β. **Not fixed by the two-origin model.** |
| P4 | Range much longer than the Earth's radius (m_φ ≪ ħc/R_E = 3×10⁻¹⁴ eV). No screening: β is the same at the Earth and in the cosmic mean, and the local φ̇ follows the cosmic one. |
| P5 | N2 holds as read: |du/dΦ| < 2.5×10⁻¹² (R444 recomputes 2.47×10⁻¹²). |
| P6 | Flat FRW, general relativity. Every other component has ρ_i ≥ 0 and w_i ≥ −1. |
| P7 | Numbers: H₀ = 70 km/s/Mpc = 7.16×10⁻¹¹ per year, Earth f_E = 0.048 (u, d). |

Not assumed: the potential, the initial state, the sign of the motion, β ≠ 0.

## Derivation

**Free fall.** Static, weak field: ∇²δφ = Σ α_X ρ_X/M. For a source E of mass m_E, δφ/M = −α_E m_E/(4π M² r) = 2 α_E Φ, with Φ = −G m_E/r and G = 1/(8πM²). Hence

    du/dΦ = 2 β α_E = 2 (c + f_E) β²

A body A has a = −∇Φ − α_A ∇φ/M = −∇Φ (1 + 2 α_A α_E). So for bodies A, B

    η = 2 α_E (α_A − α_B) = (f_A − f_B) · du/dΦ        (to lowest order)

The common part c cancels in α_A − α_B but not in the source α_E. N2 is therefore a bound on du/dΦ, and

    β ≤ β_max = √( N2 / (2 |c + f_E|) )

**Relation to earlier conventions.** R348: d = d ln v/d(κφ), κ² = 4πG = 1/(2M²), and du = (7/9) d ln v. So β = (7/9) d/√2. R434: (7/9)(δ/2) sin θ with φ = Mθ, so β = (7/9)(δ/2) sin θ and δ sin θ = √2 d. N2 with c = 2/7 gives d = 3.52×10⁻⁶ (R348: 3.5×10⁻⁶), β = 1.93×10⁻⁶, δ sin θ = 4.97×10⁻⁶ (R434: 4.93×10⁻⁶).

**Cosmology.** For a homogeneous canonical field, whatever V: ρ_φ + p_φ = φ̇². So φ̇² = (1+w_φ) ρ_φ and

    |φ̇|/M = H₀ √(3 Ω_φ (1+w_φ))

If φ is part of a dark sector with total equation of state w₀ and the rest has ρ_i(1+w_i) ≥ 0, then φ̇² ≤ (1+w₀) ρ_DE. Equality holds when φ plus a constant is all of it. If φ is a matter-like part, the same formula holds with its own Ω_φ, and 1+w_φ ≤ 2.

**Ceiling.**

    |du/dt| = β |φ̇|/M ≤ C √(Ω_φ(1+w_φ)),
    C = H₀ √( 3 N2 / (2 |c + f_E|) )

## Numbers

| Coupling | c | f_E | β_max | C per year | x/√(1+w₀) per year, Ω = 0.7 |
|---|---|---|---|---|---|
| Higgs portal (heavy quarks move Λ by 2/9 of v) | 2/7 | 0.048 | 1.93×10⁻⁶ | 2.40×10⁻¹⁶ | **2.01×10⁻¹⁶** |
| same, with strange quark | 2/7 | 0.093 | 1.82×10⁻⁶ | 2.25×10⁻¹⁶ | 1.89×10⁻¹⁶ |
| v alone, Λ/M fixed | 0 | 0.048 | 5.10×10⁻⁶ | 6.33×10⁻¹⁶ | 5.29×10⁻¹⁶ |
| same, with strange quark | 0 | 0.093 | 3.67×10⁻⁶ | 4.55×10⁻¹⁶ | 3.80×10⁻¹⁶ |
| Gluon coupling (Λ alone) | −1 | 0.048 | 1.15×10⁻⁶ | 1.42×10⁻¹⁶ | 1.19×10⁻¹⁶ |

| Ceiling on x, per year (Ω = 0.7) | 1+w₀ = 0.01 | 0.1 | 0.3 | ceiling below N5 if 1+w₀ < |
|---|---|---|---|---|
| portal | 2.0×10⁻¹⁷ | 6.3×10⁻¹⁷ | 1.10×10⁻¹⁶ | 0.27 |
| c = 0 | 5.3×10⁻¹⁷ | 1.67×10⁻¹⁶ | 2.9×10⁻¹⁶ | 0.039 |
| gluon | 1.2×10⁻¹⁷ | 3.8×10⁻¹⁷ | 6.5×10⁻¹⁷ | 0.77 |

**R434.** 1.99×10⁻¹⁶ √(1+w₀) is the portal row with N2 = 2.47×10⁻¹². Taking N2 at face value changes it by under 1 % if c = 2/7 is kept. Dropping the portal assumption changes it by a factor 2.6 (c = 0) or 0.6 (gluon). N2 alone does not fix the coefficient.

**Other shares of the field** (monotonic or instantaneous; the oscillating case is R449):

- Matter-like, Ω_φ = 0.03, 1+w ≤ 2: x ≤ 5.9×10⁻¹⁷ (portal), 1.55×10⁻¹⁶ (c = 0). The 0.03 is from memory.
- Field carrying all of ρ + p, matter included: φ̇²/M² ≤ 2H²(1+q₀). With q₀ = −0.55, x ≤ 1.3×10⁻¹⁶ (portal). This needs only H and q, but it is not a realistic field.
- Pure kinetic field (w = +1, dilutes as a⁻⁶): an extra fraction below about 0.05 at nucleosynthesis (from memory) means Ω_φ today below 10⁻²⁴. No drift.

**Clock potential test (N3, 1.0×10⁻⁶ per unit potential).** It gives β < 1.2×10⁻³ for the portal, about 600 times weaker than free fall.

## Plain consequence

Portal case: the present clock bound says something new only if 1+w₀ > 0.27 (with Ω = 0.7). For 1+w₀ = 0.05 a clock result must reach |du/dt| < 4.5×10⁻¹⁷ per year, 2.3 times better than N5, before it adds anything. For c = 0 the threshold is 1.18×10⁻¹⁶, so present clocks already add something there. For gluon coupling it is 2.7×10⁻¹⁷.

## Reverse reading

A detected drift x implies Ω_φ(1+w_φ) ≥ (x/C)², and in the dark-energy case 1+w₀ ≥ (x/C′)² with C′ = x/√(1+w₀) from the table.

| detected x per year | Ω_φ(1+w_φ) ≥ (portal) | 1+w₀ ≥ portal | 1+w₀ ≥ c = 0 | 1+w₀ ≥ gluon |
|---|---|---|---|---|
| 10⁻¹⁶ | 0.17 | 0.25 | 0.036 | 0.71 |
| 10⁻¹⁷ | 1.7×10⁻³ | 2.5×10⁻³ | 3.6×10⁻⁴ | 7.1×10⁻³ |
| 2.2×10⁻¹⁸ | 8.4×10⁻⁵ | 1.2×10⁻⁴ | 1.7×10⁻⁵ | 3.4×10⁻⁴ |

A drift above the ceiling for the measured w₀ would refute the set P1 to P7, not one premise.

## Loopholes and what matters

1. **c near −f_E.** If the Earth's mass does not move against the Planck mass, the Earth does not source φ and this bound on β disappears. It needs v and Λ to move in a tuned ratio. Sources of other composition (the Sun) still give a residual force, so β is probably not free, but that bound was not computed.
2. **Screening** (chameleon, symmetron, Vainshtein), or β that depends on the environment. This breaks the link between free fall and cosmology. So does a range shorter than the Earth's radius.
3. **Other couplings** (photon, leptons, separate quark masses) can cancel the Ti–Pt difference. α is then no longer fixed.
4. **Several fields.** Not needed as a premise if all couple with the same c: free fall bounds Σβ_i², kinetic energy bounds Σφ̇_i², and Cauchy–Schwarz gives the same ceiling. With different c the terms in α_E can cancel.
5. **Dark sector.** A phantom or negative-density component breaks φ̇² ≤ (1+w₀)ρ_DE. If φ couples to dark matter, the w₀ fitted from distances need not be the true one. w₀ is the value today, not an average; a line fit w₀, w_a that crosses −1 cannot be a single canonical field.
6. **Non-canonical kinetic term.** A function of φ alone is a field redefinition and changes nothing. A dependence on (∂φ)² can change both sides differently.
7. **Couplings not linear** are covered as long as the slope at the Earth equals the cosmic slope today (P4).

## Prior art (from memory, not opened)

Linking the drift of a constant to quintessence kinetic energy and to the equivalence-principle bound is old: Dvali and Zaldarriaga 2002, Chiba and Kohri 2002, Wetterich 2003. Couplings and free-fall charges: Damour and Donoghue 2010. Treat this result as an application of a known argument.

## Not checked

- No search for prior art or for current w₀ limits. 1+w₀ values are chosen examples.
- N2 and N5 are taken from R444; the composition factor 2.83×10⁻³ and the nuclear model behind it were not rechecked. It omits any change of binding energy with v.
- The c = −f_E case with sources other than the Earth.
- Oklo and the other history rows are not used. R434 finds Oklo much stronger than this ceiling for fields that have not turned.
- Oscillating fields (R449), range below the Earth's radius, screened models.
- The clock bound shifts by a few per cent between couplings (R348: 1.02 portal, 1.07 gluon); N5 = 1.04 is used throughout.

## Corrections after review (coordinator, 2026-12-25)

The [review](review.md) rederived the formula ([its check](review_check.py)): du/dΦ = 2βα_E, α_E = (c + f_E)β, c = 2/7 for the portal, the kinetic bound and the several-fields argument all hold. Accepted changes:

1. **The Earth's charge.** f_E = 0.048 is the value for a free nucleon. N2 was derived with charges that include nuclear binding, and the same charges give f_E ≈ 0.081 for the Earth. The constants become:

| Case | C per year (× √(Ω_φ(1 + w_φ))) | clocks at N5 reach the ceiling only if 1 + w₀ > (Ω = 0.7) |
|---|---|---|
| Portal (c = 2/7) | 2.29 × 10⁻¹⁶ | 0.30 |
| v alone (c = 0) | 4.87 × 10⁻¹⁶ | 0.065 |
| Gluon (c = −1) | 1.45 × 10⁻¹⁶ | 0.74 |

2. **The rows labelled "strange quark" were mislabelled.** 0.093 is a u, d value with binding. With the strange quark f_E is about 0.13 to 0.14 (C about 2.1 × 10⁻¹⁶ for the portal). The strange part of the binding terms in N2 is unknown.
3. **"For c = 0 present clocks already add something" is withdrawn.** Against free fall and the expansion alone, clocks say something new for c = 0 only if 1 + w₀ > 0.065. History bounds are not used here; for a field that has not turned, Oklo (u, d quarks, [R434](../R434/NOTES.md)) is already much stronger than the clocks.
4. **Scope of the headline.** The ceiling holds for any potential that gives the field no mass above about 3 × 10⁻¹⁴ eV and no screening. Other components need only ρ + p ≥ 0.
5. **The loophole c ≈ −f_E** can be closed in part with the Sun as source; the ceiling is then 6 to 20 times weaker (from memory, not opened).
6. **Prior art** ([R450](../R450/NOTES.md)): the relation is in print since 2001 to 2002, and the Higgs case with a number since 2008. No novelty.

## Reader's note from the ledger (coordinator, 2026-12-25)

The verdict paragraph still shows the constants before review (2.40 × 10⁻¹⁶, 2.0 × 10⁻¹⁶ √(1 + w₀), threshold 0.27). In force: 2.29 × 10⁻¹⁶, 1.91 × 10⁻¹⁶ √(1 + w₀), 0.30. See [the ledger](../R453/NOTES.md) for the values in force.
