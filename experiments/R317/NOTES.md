# R317 notes: one map of limits on v/Λ through time

2026-12-24. [Plan](PLAN.md) · [sources](sources.md) · [check](check.py) · [figure script](figure.py) · [run](RUN-001.md). Reserved evidence: E-272 (not appended here). Known physics and published numbers. No new measurement, no refit, no novelty claim.

**Convention.** u(t) = ln(v/Λ) at time t minus its value today. Units ħ = c = 1. Held fixed: α, Yukawa couplings, pure numbers. "Level" is the number of standard deviations. A limit holds at its own epoch only. It says nothing about the times between rows.

![Limits on u against 1+z](map.svg)

Vertical axis logarithmic. The clock limit is a rate, so it is written as text and not drawn. The helium bar shows the positive side only, for k_d from −5 to −0.41. Spatial (potential) rows are not histories and are not drawn.

## F01 · Table

| Row | Limit | Level | Epoch | Conditions | Run |
|---|---|---|---|---|---|
| Clocks, drift | \|du/dt\| < 1.04·10⁻¹⁶ per year | 2σ | today | α fixed (9.7·10⁻¹⁷ with α from data); Cs g-factor term 0.002 | R316 |
| Oklo ¹⁴⁹Sm | \|u\| < 4·10⁻⁹ (single analyses 2–7·10⁻⁹) | 2σ | 1.8 Gyr, z ≈ 0.14 | u, d response only, strange quark not included; null solution (else 0.8–1.0·10⁻⁸) | R309 |
| Methanol lines | \|u\| < 4.2·10⁻⁷ | 2σ | z = 0.89 | one sight line; line-shape systematics | R309 |
| H I 21 cm / metals | \|u\| < 3.2·10⁻⁶ | 2σ | z ≈ 1.36 | model value of the g_p response, −0.100 | R309 |
| H₂ in quasars | \|u\| < 5.3·10⁻⁶ | 3σ | z = 2.0–4.2 | as STO N5 | R309 |
| CMB with BAO | \|u\| < 1.9·10⁻² | 2σ | z ≈ 1100 | electron mass alone varied; proton share and gravity held; abstract-level source | STO N5 |
| ⁴He | −3.5·10⁻³ < u < +7·10⁻³ | about 2σ | z ≈ 4·10⁸ | k_d ≤ −0.41; G_NΛ², η, three neutrino species fixed; strange quark and matrix errors left out; **no bound for positive k_d** | R315 reviewed |

Here k_d = d ln(B_D/Λ)/d ln(m_q/Λ) is the deuteron response. Meyer and Meißner 2024 (arXiv:2403.09325), with a positive response, allow about +1 % on helium alone at 1.6 to 2.3σ. We have not resolved this.

Spatial rows, today (not limits on u(t)):

| Row | Limit | Conditions | Run |
|---|---|---|---|
| Free fall (STO N2) | \|du/dΦ\| < 2.5·10⁻¹² | Damour–Donoghue coupling pattern | R309, STO |
| Clocks in the Sun's potential | \|du/dΦ\| < 9.6·10⁻⁷ (2σ) | α fixed | R309, R316 |
| Sun modulation, derived from N2 | amplitude < 4.1·10⁻²² | linear, massless, unscreened, Sun's charge like Earth's | R309 |

## F02 · Same held quantities

**Not homogenised.** Levels are not converted: H₂ is 3σ, the others 2σ, helium about 2σ (an envelope). The CMB row (electron mass alone) is not converted to the common α and Yukawa response in either option. The main column uses fp = 0.048, although STO N1 (all quark masses follow v) implies 0.09–0.11; the difference is 5–8 %.

- **Proton share.** Table values use fp = 0.048 (no strange quark). With fp = 0.09–0.11: clocks 1.09–1.11·10⁻¹⁶, methanol 4.5·10⁻⁷, 21 cm 3.4·10⁻⁶, H₂ 5.6·10⁻⁶. Oklo's strange term is a different, unbounded matter.
- **Option "free Λ".** Λ/M does not move with v. The table applies as it stands.
- **Option "linked"** (R298: d ln Λ = (2/9) d ln v). Then u = (7/9) ln v (change from today) and d ln(Λ/M) = (2/7) du.
  - Atomic and molecular rows depend on v/Λ only (α held fixed). Unchanged.
  - Helium: G_NΛ² moves by (4/7)u. With the Dent entry ∂ln Y_p/∂ln G_N = 0.36 the slope gains +0.21. Envelope for k_d ≤ −0.41: −3.7·10⁻³ < u < +7.6·10⁻³.
  - CMB: the fit holds gravity fixed. **Not converted.**
  - Spatial rows: the universal coupling changes. **Not converted.**

## F03 · Histories

Times from flat ΛCDM with H₀ = 67.4, Ω_m = 0.315 (memory). The quasar row is applied at z = 2, its weakest end. Helium uses the positive side, 7·10⁻³; use 3.5·10⁻³ if u was negative.

**H1 · Constant rate**, u = −r τ (τ = lookback). Condition: r τ_i < b_i for every row, and |r| < 1.04·10⁻¹⁶ per year.
Strongest: **Oklo, |r| < 2.2·10⁻¹⁸ per year.** Without Oklo: methanol, 5.6·10⁻¹⁷ per year. A rate at the clock limit is excluded by both.

**H2 · Frozen until z_on, then falling.** Frozen value Δ. Envelope after onset: A(z) = Δ [(1+z)/(1+z_on)]^p, with p = 3/2 (linear coupling) or p = 3 (quadratic coupling). Onset H(z_on) = m/1.5. Today's offset is negligible against the frozen value. Against the Oklo and methanol rows it is not: with unlucky phases those two conditions are up to 1.8 and 1.4 times stricter.
Conditions: Δ < b_i for rows at z_i ≥ z_on; A(z_i) < b_i for later rows; today's rate Δ (1+z_on)^(−p) m < 1.04·10⁻¹⁶ per year.
These are envelope conditions for a typical phase. Near a zero or turning point one row can be evaded.

- Linear: in the matter era the rate condition is **Δ < 1.8·10⁻⁶, nearly independent of z_on** (m grows as (1+z_on)^(3/2)). Strongest row: clocks for z_on ≳ 70 (crossover 66) (1.8·10⁻⁶ at 100, 1.6·10⁻⁶ at 1100, 1.1·10⁻⁷ at 10⁶). Oklo for late onset (1.2·10⁻⁷ at z_on = 10). This is STO N7 again (2.3·10⁻⁶ in R316, with a different onset convention).
- Quadratic: the rate condition is Δ < 1.8·10⁻⁶ (1+z_on)^(3/2). Strongest row: Oklo for z_on ≲ 80 (3.6·10⁻⁶ at 10); clocks from there to 250; **helium, Δ < 7·10⁻³, for z_on ≳ 250.** Δ = +7·10⁻³ needs z_on ≥ 253, m ≥ 5.1·10⁻³⁰ eV. A 1 % shift needs z_on ≥ 323, m ≥ 7.4·10⁻³⁰ eV (N12's lower edge), and only survives if helium does not bind it (positive k_d); then CMB (1.9·10⁻²) is the early limit. The field's matter fraction and the equivalence principle are not checked here (STO N12).
- These are lower edges only. N12 also has an upper edge, 5.1·10⁻²⁹ eV, from requiring the shift to be still present at recombination. This map does not impose it.
- Without Oklo: linear, clocks set the limit for every z_on ≳ 10 (1.8·10⁻⁶ at 10); quadratic, clocks from about 10 to 250 (6.5·10⁻⁵ at 10).

**H3 · Step at z_s**: u = Δ before, 0 after. Condition: |Δ| < b_i for every row with z_i > z_s.

| z_s | Strongest row | Limit on Δ |
|---|---|---|
| < 0.14 | Oklo | 4·10⁻⁹ |
| 0.14 – 0.89 | methanol | 4.2·10⁻⁷ |
| 0.89 – 1.36 | 21 cm | 3.2·10⁻⁶ |
| 1.36 – 2 | H₂ | 5.3·10⁻⁶ |
| 2 – 4·10⁸ | helium | +7·10⁻³ / −3.5·10⁻³ |
| before nucleosynthesis | none | none |

If k_d is positive there is no helium row: then CMB, 1.9·10⁻², for 2 < z_s < 1100, and nothing from 1100 to 4·10⁸. Without Oklo the limit for z_s < 0.14 is methanol, 4.2·10⁻⁷.

For 2 < z_s < 4.2 part of the quasar sample still sees Δ. That part was not refitted, so it is not used.

**H4 · Power of the scale factor**, u = A ln a = −A ln(1+z). Conditions: |A| ln(1+z_i) < b_i, and |A| H₀ < 1.04·10⁻¹⁶ per year (|A| < 1.5·10⁻⁶).
Strongest: **Oklo, |A| < 3.1·10⁻⁸.** Without Oklo: methanol, 6.6·10⁻⁷. (Helium alone gives 3.5·10⁻⁴.)

## F04 · Gaps

| Epoch | State |
|---|---|
| z = 0 to 0.14 | a rate today and one point at 1.8 Gyr; nothing in between |
| z = 0.14 to 0.89 | no row |
| z = 4.2 to about 1100 | no row |
| about 1100 to 4·10⁸ | no row |
| before nucleosynthesis | no row |

"No row" means none was opened here, not that no data exist.

Candidate fillers, **not searched** and none opened:

| Gap | Candidate |
|---|---|
| z = 0.14 to 0.89 | more radio absorbers, OH lines |
| z > 4.2 | molecular or fine-structure lines |
| about 30 to 200 | 21 cm from the dark ages |
| 1100 to 4·10⁸ | CMB recombination or spectral-distortion analyses that vary quark masses |

## F05 · What a law for u(t) must satisfy

With α and Yukawas fixed, all of:

1. |du/dt| today < 1.04·10⁻¹⁶ yr⁻¹ (2σ)
2. |u(z = 0.14)| < 4·10⁻⁹ (2σ; u, d quarks only, null branch)
3. |u(0.89)| < 4.2·10⁻⁷ (2σ)
4. |u(1.36)| < 3.2·10⁻⁶ (2σ; g_p model)
5. |u(z)| < 5.3·10⁻⁶ for z in the quasar sample, 2.0–4.2 (3σ)
6. |u(1100)| < 1.9·10⁻² (2σ; electron mass alone; not converted to the common premises)
7. −3.5·10⁻³ < u(BBN) < +7·10⁻³ (about 2σ; k_d ≤ −0.41 and the R315 conditions)
8. In space today: |du/dΦ| < 2.5·10⁻¹² (free fall; Damour–Donoghue coupling pattern).

u = 0 meets all of them. The rows are separate limits, not a joint fit. An oscillating law must meet them at the actual phases.

## Weakest step

Oklo. It sets the strongest limit for the constant rate, the power law and late steps, and it covers the u and d quarks only. A strange term could change it a lot (R309). Without it these limits are 25 times (rate) and 21 times (power law) weaker. For early histories it is the helium row, which vanishes for positive k_d; the step table and the quadratic mass edge rest on it.
