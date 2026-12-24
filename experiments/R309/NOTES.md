# R309 notes: published numbers that bear on v/Λ

2026-12-24. [Plan](PLAN.md) · [check](check.py) · [sources](sources.md) · [run](RUN-001.md). No new measurement and no refit. No novelty claim; prior work was not searched beyond the sources listed.

Common premises. Units ħ = c = 1. α, Yukawa couplings and pure numbers fixed. Then X_q = m_q/Λ ∝ v/Λ for u and d, and d ln(m_p/m_e) = −(1 − fp) d ln(v/Λ) with fp = 0.048 (STO bridges.md, N5). The strange quark also follows v. The main rows use fp = 0.048 (no strange share). With the strange quark, 1 − fp = 0.89–0.91 and every μ and x bound is weaker by 5 to 8 per cent (second column in F05). Where a bound is converted, "2σ" means |central| + 2 × error, as STO does.

## F01 · Oklo

The ¹⁴⁹Sm capture resonance (about 0.1 eV) moves by about 10 MeV × (δX_q/X_q − 0.1 δα/α).

- Flambaum and Wiringa 2008 (arXiv:0807.4943): |δX_q/X_q| < 4·10⁻⁹ at 1.8 Gyr, α term dropped (the authors' summary; the single analyses give 2 to 7·10⁻⁹: < 2·10⁻⁹, < 7·10⁻⁹, < 2.6·10⁻⁹, 2σ). They write |Ẋ/X| < 2.2·10⁻¹⁸ per year for a linear drift.
- One analysis has a second, non-zero solution, δE_r from −101.9 to −79.6 meV. That is |Δ ln(v/Λ)| = (0.8 to 1.0)·10⁻⁸ (α fixed, u and d only). The authors say one analysis tentatively ruled it out with Gd data.
- Flambaum and Mansour 2025 (arXiv:2508.07266) quote the 20 meV case: < 2·10⁻⁹, or 1·10⁻¹⁸ per year if linear. It is not a new or independent measurement.
- Davis and Hamdan (arXiv:1503.06011) bound α under a restriction on m_q/Λ. It is not a bound on v/Λ.

**u, d response only; an unmodelled strange term could change it a lot.** The 10 MeV coefficient contains u and d. The strange quark also follows v. Flambaum and Shuryak 2002 (hep-ph/0212403), in a σ-meson model of the nuclear force, find m_s/Λ the most important quantity: |δ(m_s/Λ)/(m_s/Λ)| < 1.2·10⁻¹⁰ from Oklo, with a non-zero solution (−0.56 ± 0.05)·10⁻⁹. A cancellation between the u, d and s terms is not excluded here. (This 2002 paper was opened by the reviewer, not by the author.)

Reading: with α fixed and u, d only, |Δ ln(v/Λ)| < 4·10⁻⁹ over 1.8 Gyr. This is not in N5's list. Under a linear drift it is 38 times (2008) or 76 times (2025 quote) below N5's clock bound of 8.4·10⁻¹⁷ per year. Without the linear assumption the two cannot be compared. An oscillating or late-switching field can evade it.

Model dependence: the coefficient comes from extrapolating light-nucleus calculations to Sm. α and X_q can cancel if both vary.

## F02 · A clock in the Sun's changing potential

Amplitude of U/c² over a year: e GM_sun/(a c²) = 1.65·10⁻¹⁰ (half of peak to peak). Tobar et al. quote the same value.

N2 gives |d ln(v/Λ)/dU| < 2.5·10⁻¹². So the amplitude of ln(v/Λ) is below 4.1·10⁻²². This is e times STO's N3 (2.4·10⁻²⁰ for the Sun's potential at 1 au, e = 0.0167); only the two clock conversions are added.

| Comparison | Sensitivity | Ceiling on fractional amplitude |
|---|---|---|
| optical / Cs hyperfine | 0.954 (1 − fp + κ_Cs) | 3.9·10⁻²² |
| ²²⁹Th / ⁸⁷Sr | 1.19·10⁴ | 4.9·10⁻¹⁸ |

This ceiling holds only for a coupling that is linear in the field, massless over 1 au, and unscreened. It also assumes that the Sun sources the field per unit mass as the Earth does in MICROSCOPE. The Sun is mostly H and He, so its source charge can differ (STO L15 discusses source charges). The reviewer's unsourced estimate is that the two charges differ strongly only if the universal coupling is tuned to cancel.

Strange quark in the clock rows: K_q(²²⁹Th) is a light-quark coefficient and the strange response is not known here, so 4.9·10⁻¹⁸ is "light quarks only". κ_Cs is model-dependent: 0.002 (quoted, not opened) against κ_q + κ_s = 0.044 in Flambaum and Tedesco's ¹³³Cs column. With fp = 0.09–0.11 and κ_Cs = 0.002 the optical/Cs ceiling is 3.7·10⁻²². A quadratic coupling, a short range or screening removes the link. A field that oscillates as dark matter is a different signal and is not bounded here.

Published annual-modulation limits (per unit potential):

| Source | Quantity | Result | 2σ on d ln(v/Λ)/dU |
|---|---|---|---|
| McGrew et al. 2019 (1811.05885) | β(Yb, Cs) | (−0.8 ± 1.4)·10⁻⁶ | 3.8·10⁻⁶ |
| McGrew et al., joint with Yb and Sr records | k_μ | (−1.9 ± 9.4)·10⁻⁷ | 2.2·10⁻⁶ |
| Lange et al. 2021 (2010.06620), used by STO | μ coupling | (7 ± 45)·10⁻⁸ | 1.02·10⁻⁶ |
| Tobar et al. 2013 (1306.1571) | Cs fountain / H maser | difference 3.6 ± 4.8·10⁻⁶ | not converted: two hyperfine clocks nearly cancel |

The McGrew conversions drop its separate α and X_q assumptions, as noted in the R302 review for Lange. They are indicative.

The thorium ceiling (about 5·10⁻¹⁸) is near present optical-clock precision, but a ²²⁹Th frequency ratio is measured at about 10⁻¹²–10⁻¹³ (STO N6). No published annual-modulation limit for ²²⁹Th was found in one search. The α term K_α = −0.82·10⁴ enters the same line.

## F03 · Primordial helium: calculations exist, conversion to fixed Λ not done here

- Yoo and Scherrer 2002 (astro-ph/0211545): −(0.6–0.7)·10⁻² < Δv/v < (1.5–2.0)·10⁻². They move G_F, m_e, m_n − m_p and the deuteron binding (through the pion mass) with v. The range depends on the deuteron model; ⁴He and D data of 2002. No variation of the strong scale was seen in the passages read.
- Burns et al. 2024 (2402.08626): |δv/v| about 0.01. They let Λ move through quark thresholds (roughly as v^0.25), so this is not at fixed Λ.
- Bedaque, Luu and Platter 2011 (1012.3840): −1 % ≲ δm_q/m_q ≲ 0.7 % from ⁴He, quark masses in nuclear inputs only. No statistical level assigned.
- Berengut, Flambaum and Dmitriev (0907.2288): best fit δm_q/m_q = 0.016 ± 0.005, driven by ⁷Li. Also quark masses only.

No row is offered yet. A row needs a check of what each v calculation holds fixed (Λ, pure numbers), the deuteron model and the data used. An earlier version of this note said "blocked"; that was wrong (see RUN-001).

## F04 · Distant gas

| Ratio | Combination | Result | Epoch | As Δ ln(v/Λ) |
|---|---|---|---|---|
| H₂ lines (Ubachs et al., 1511.04476) | μ = m_p/m_e | < 5·10⁻⁶ (3σ) | z 2.0–4.2 | < 5.3·10⁻⁶ (STO's row) |
| methanol, VLA (Kanekar et al., 1412.7757) | μ | ≲ 4·10⁻⁷ (2σ, robust line set) | z = 0.886 | < 4.2·10⁻⁷ |
| methanol, three telescopes (Bagdonaite et al., 1311.3438) | μ | (−1.0 ± 0.8 ± 1.0)·10⁻⁷ | z = 0.89 | < 3.7·10⁻⁷ (2σ) |
| methanol, ALMA (Muller et al., 2105.08015) | μ | < 3.6·10⁻⁷ (3σ) | z = 0.89 | < 3.8·10⁻⁷ (3σ) |
| H I 21 cm / metal lines (Rahmani et al., 1206.2653) | x = g_p α²/μ | (−0.1 ± 1.3)·10⁻⁶ | mean z 1.36 | < 3.2·10⁻⁶ (2σ) |

The "about 10⁻⁷" for methanol is a 1σ figure. The 2σ to 3σ figure is about 4·10⁻⁷. Muller's 3σ figure is 14 times below 5.3·10⁻⁶, the 4.2·10⁻⁷ row 13 times; Muller's own central value gives 4.4·10⁻⁷ by |c| + 2σ. It is, at a lower redshift. It does not replace the H₂ row, which covers z 2 to 4.2.

For x: d ln x = (1 − fp + κ_gp) d ln(v/Λ) with κ_gp = κ_q + κ_s = −0.087 − 0.013 = −0.100 (Flambaum and Tedesco, ¹H column). Without the g-factor the bound would be 2.8·10⁻⁶. κ_gp is a model number. α is held fixed here; x also measures α².

## F05 · Rows that could be offered to STO (α and Yukawas fixed)

| Row | Bound, fp = 0.048 | With fp = 0.09–0.11 | Level | Epoch | Source and depth | Condition |
|---|---|---|---|---|---|---|
| Oklo ¹⁴⁹Sm | Δ ln < 4·10⁻⁹ (analyses 2–7·10⁻⁹) | same; fp does not enter | 2σ | 1.8 Gyr ago | 0807.4943, 2508.07266; passages | u, d response only; strange term not included (one model: 1.2·10⁻¹⁰); null branch, else (0.8–1.0)·10⁻⁸; α does not cancel |
| methanol, PKS1830−211 | Δ ln < 4.2·10⁻⁷ | < 4.5·10⁻⁷ | 2σ | z = 0.89 | 1412.7757; abstract | one sight line; line-shape systematics |
| H₂ quasars (STO's) | Δ ln < 5.3·10⁻⁶ | < 5.6·10⁻⁶ | 3σ | z = 2.0–4.2 | 1511.04476; passages | as STO |
| H I 21 cm / metals | Δ ln < 3.2·10⁻⁶ | < 3.4·10⁻⁶ | 2σ | z ≈ 1.36 | 1206.2653; abstract | g_p model value κ_q + κ_s = −0.100 |
| Sun modulation, derived | amplitude < 4.1·10⁻²² | same (N2 is a composition test) | from N2 at 2σ | today | N2 + orbit values | e × N3; linear, massless, unscreened, Sun charge like Earth's |
| clock annual modulation (STO's) | d ln/dU < 1.02·10⁻⁶ | < 1.09·10⁻⁶ | 2σ | today | 2010.06620; passages | measured; no improvement found |
| ⁴He / D | no row yet | — | — | BBN | astro-ph/0211545, 2402.08626; passages | calculations exist; conversion to fixed Λ not done here |

## Cards with a measured comparison (roadmap pass 3)

"Yes" only where a reviewed row above measures an observable listed on that card. All conversions keep α and Yukawas fixed.

| Card | Observable on the card | Bound | Source |
|---|---|---|---|
| D6-01 | m_e/m_p | \|Δ ln(m_p/m_e)\| ≲ 4·10⁻⁷ (2σ, z = 0.89); < 5·10⁻⁶ (3σ, z 2.0–4.2) | Kanekar et al. 1412.7757; Ubachs et al. 1511.04476 |
| D5-05 | m_e/m_p (same observable as D6-01) | as D6-01 | as D6-01 |
| D5-04 | hyperfine / Rydberg energy of H | Δx/x = (−0.1 ± 1.3)·10⁻⁶, mean z = 1.36, x = g_p α²/μ. Metal lines stand in for the Rydberg scale; heavy-atom relativistic factors depend on α, held fixed | Rahmani et al. 1206.2653 |
| D8-02 | extra row (1+z_21)/(1+z_opt) | the same Δx/x = (−0.1 ± 1.3)·10⁻⁶ | Rahmani et al. 1206.2653 |
| D2-02 | two kinds of clock in one potential, z_j − z_k = −(K_j − K_k)βU/c² (objective; optical and Cs frequencies are response rows) | \|β\| < 1.02·10⁻⁶ (2σ), from the annual modulation of Yb⁺/Cs | Lange et al. 2010.06620 (STO's figure) |

No for the others. D6-03: no row measures the deuteron binding (no BBN row). D8-04: no helium row. Oklo measures a Sm resonance, which is no card's observable. The methanol and H₂ analyses compare lines of one molecule, so they are not counted for D8-02's rotation-against-optical row. Cards in D1, D3, D4, D7 and D9 have no matching row.

## Observations

- N5 jumps from clocks to z 2–4. Oklo and the z ≈ 0.9 methanol lens fill that gap and are stronger than the quasar row where they apply. Their omission does not make any STO statement false. STO's N7, N9 and N12 compare fields with "today's drift" and the quasar bound; the Oklo and z = 0.89 points are extra tests of those histories that were not run here.
- Oklo's place in that gap holds only for the u, d response (F01).
- L9 (free fall beats clocks by 4·10⁵) is consistent with F02: it is the same ratio.

**Correction after the [pass 3 review](../R307/review.md).** D2-05 is counted too. MICROSCOPE measured its Eötvös number: |η(Ti,Pt)| ≤ 7 × 10⁻¹⁵ (|central| + 2σ, errors in quadrature), Touboul et al. 2022, arXiv:2209.15487, quoted from STO N2 and not opened here. The first version left it out as "STO's input", although other rows of STO were counted. The data allow β = 0, so this is a comparison and not a confirmation. D5-05 uses the same data as D6-01, and D8-02 the same as D5-04. Six cards rest on four kinds of measurement.

**Later, 24 December 2026.** [R313](../R313/NOTES.md) converted a published helium response at fixed Λ. The bound is about 4 × 10⁻³ at 2σ, with conditions listed there.
