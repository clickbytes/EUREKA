# R317 review

2026-12-24. Independent reviewer. Derivations were done before the notes, check and figure were opened. Lookback times were computed separately (quadrature, H0 = 67.4, Ω_m = 0.315, with radiation). check.py passes and figure.py reproduces map.svg byte for byte (both run from a scratch copy for the figure).

## Verdicts

| Target | Verdict |
|---|---|
| F01 table | accept; fix the figure (below) |
| F02 same assumptions | partial: CMB is not converted to the shared held quantities in either option |
| F03 histories | accept after fixes 1–4 |
| F04 gaps | partial: the plan asks what could fill them; the notes do not say |
| F05 conditions | accept with fix 7 |

## Confirmed

- Lookback: z = 0.137 gives 1.8 Gyr (input 0.14 gives 1.84); 0.886: 7.46; 1.36: 9.16; 2: 10.52; 4.2: 12.34; 1090 and 4·10⁸: 13.79 Gyr.
- Constant rate: Oklo 2.2·10⁻¹⁸, methanol 5.6·10⁻¹⁷ per year. Power law: |A| < 3.1·10⁻⁸, without Oklo 6.6·10⁻⁷, clocks 1.5·10⁻⁶. Ratios 25 and 21.
- Step table, including "2 to 4·10⁸: helium". The CMB row does apply for z_s < 1090, but helium also samples the pre-step value and is tighter on both signs.
- Linear frozen field: Δ < x/(1.5 H0 √Ω_m) = 1.8·10⁻⁶ in the matter era; 1.6·10⁻⁶ at z_on = 1100, 1.1·10⁻⁷ at 10⁶. "Nearly independent of onset" holds only in the matter era, as the notes say.
- Against N7 (2.3·10⁻⁶ in R316): R316 sets m = H_rec (ξ = 1). 2.7·10⁻⁶ / 1.15 (radiation) = 2.35·10⁻⁶; divided by 1.5 it is 1.57·10⁻⁶. So the two agree. For a frozen start ξ = 3/2 is exact in the matter era (N12, QF6), so R317's figure is the right one for this history.
- Linked option: u = (7/9) Δln v, Δln(Λ/M) = (2/7)u, G_NΛ² by (4/7)u, slope +0.21, envelope −3.7·10⁻³ to +7.6·10⁻³. Only helium changes among converted rows (factor about 1.1).

## Findings and exact fixes

1. **The quadratic-case masses are wrong by 3–5 %.** check.py takes z_on from the matter-only ceiling `lin` and then computes m = 1.5 H(z_on) with radiation. Solving Δ = x(1+z)³/(1.5 H(z)) with one H gives:

   | Δ | z_on | m (eV) | printed |
   |---|---|---|---|
   | 7·10⁻³ | 253 | 5.1·10⁻³⁰ | 247, 4.9·10⁻³⁰ |
   | 10⁻² | 323 | 7.4·10⁻³⁰ | 314, 7·10⁻³⁰ |
   | 3.5·10⁻³ | 158 | 2.47·10⁻³⁰ | 155, 2.4·10⁻³⁰ |

   Fix: find the root with the full H (bisection) and assert it. The corrected 10⁻² value equals N12's lower edge, 7.4·10⁻³⁰ eV, so they are fully consistent. Replace in H2: "Δ = +7·10⁻³ needs z_on ≥ 253, m ≥ 5.1·10⁻³⁰ eV. A 1 % shift needs z_on ≥ 323, m ≥ 7.4·10⁻³⁰ eV (N12's lower edge)".
2. **A lower edge only.** Add: "N12 also has an upper edge, 5.1·10⁻²⁹ eV, from requiring the shift to be still present at recombination. This map does not impose it."
3. **"Today's offset is negligible for z_on ≳ 10" is true against Δ, not against later rows.** For the linear case today's envelope is A(0); at Oklo it is only 1.22 A(0), at methanol 2.6 A(0). So |u| there can reach 1.8 and 1.4 times the envelope. Replace with: "Today's offset is negligible against the frozen value. Against the Oklo and methanol rows it is not: with unlucky phases those two conditions are up to 1.8 and 1.4 times stricter."
4. **H2 lacks the statement without Oklo.** Add: "Without Oklo: linear, clocks set the limit for every z_on ≳ 10 (1.8·10⁻⁶ at 10); quadratic, clocks from about 10 to 250 (6.5·10⁻⁵ at 10)." Also "clocks for z_on ≳ 60" is nearer 70 (crossover 66).
5. **Step table rests on helium above z_s = 2.** Add below it: "If k_d is positive there is no helium row: then CMB, 1.9·10⁻², for 2 < z_s < 1100, and nothing from 1100 to 4·10⁸." For z_s < 4.2 the same helium entry holds, so nothing else changes.
6. **The figure puts a rate on the shift axis.** The clock point sits at 1.04·10⁻¹⁶ on an axis of dimensionless |u|. It reads as the strongest limit on the map, despite the label. Fix: delete the point and put "clocks today: |du/dt| < 1.0·10⁻¹⁶ per year (not drawn)" as a text note or caption. Minor: the helium band shows only the positive side and only k_d from −5; the caption says so only partly.
7. **F05 drops conditions.** Row 8 should carry "Damour–Donoghue coupling pattern". Row 6 cannot be called a condition on u under the common premises. Say "electron mass alone; not converted". The R319 sentence cites an unreviewed, conditional result (a_DM = a_Earth) and adds nothing to the inequalities; remove it or add that condition.
8. **F02: levels and held quantities are not homogenised.** Add: "Levels are not converted: H₂ is 3σ, the others 2σ, helium about 2σ (an envelope). CMB is not converted to common α/Yukawa response in either option. The main column uses fp = 0.048, although N1 (all quark masses follow v) implies 0.09–0.11; the difference is 5–8 %." Under a naive Gaussian scaling H₂ at 2σ would be near 3.5·10⁻⁶; this is not a refit and should not be entered.
9. **F04: add fillers, marked as not searched.** Examples to check, none opened: more radio absorbers or OH lines at z = 0.14–0.89; molecular or fine-structure lines at z > 4.2; 21 cm from the dark ages; CMB recombination or spectral-distortion analyses that vary quark masses between 1100 and 4·10⁸. Or state that F04 is left open.
10. **Check coverage.** The step table and the quadratic crossovers are printed, not asserted. The control `abs(S(2.66)) < 0.01` only restates the formula. Add assertions on the step rows and on the corrected roots.

## Oklo

Used responsibly for H1 and H4: the conditions (u, d only; null branch) are stated and results with and without it are given. H2 needs fix 4. In the step table it affects only z_s < 0.14, where without it the limit is methanol, 4.2·10⁻⁷; worth one clause. The non-zero branch would weaken Oklo by 2–2.5. The strange term can tighten or cancel; it is not bounded.

## Weakest step

Agreed: Oklo for the constant rate, the power law and late steps. For early histories it is the helium row, which vanishes for positive k_d; the step table and the quadratic mass edge both rest on it.
