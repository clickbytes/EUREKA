# R302 · D5 · Quantum and atomic physics · notes

2026-12-24. [Plan](PLAN.md). Cards: [D5.json](../../translation/D5.json). STO is read at its pinned commit. Known formulas are used as input. Items marked "memory" are standard results whose source was not opened.

## Common premises

- Units ħ = c = 1. Fixed: α, Yukawa couplings, pure numbers, M.
- v and Λ are independent, as in STO S2. Λ is the three-flavour strong scale. How Λ follows v through heavy quarks is R298, not used here.
- m_e ∝ v. d ln m_p = fp d ln v + (1−fp) d ln Λ. fp = 0.048 is quoted in STO bridges.md N5 (from Damour and Donoghue, eq. 64). It is a local slope, not a formula m = aΛ + bv for all v.
- The deuteron is given the same fp. Its binding response and the small proton–neutron difference are ignored.
- Short names: μp = m_e/(m_p+m_e), μd = m_e/(m_d+m_e) (`mup`, `mud`).
- A response below is the pair (v, Λ). M is zero on every card. The two add to the mass dimension.

**What STO does not supply.** No Schrödinger or Dirac equation, no outcome rule, no value of ħ (FR05 found none by keyword search; FR04, FR14, FR22). So on every card the law is input and only the scaling is translated.

## F01 · D5-01 · Rydberg energy

1. Law (standard, memory): E_n = −α² m_r/(2n²), m_r = m_e m_p/(m_e+m_p) = m_e/(1+m_e/m_p).
2. Objective form: E_n/m_e = −α²/(2n²(1+m_e/m_p)). Ratios of levels of one atom are pure numbers.
3. x = m_e/m_p has d ln x = (1−fp)(d ln v − d ln Λ). So d ln m_r = d ln m_e − [x/(1+x)] d ln x. Response of E: (1−(1−fp)μp, (1−fp)μp), dim 1.
4. H and D, same line: R = ν_D/ν_H = (1+m_e/m_p)/(1+m_e/m_d). d ln R = (1−fp)(μp−μd)(1,−1). With m_d ≈ 2 m_p (memory) the size is about (1−fp) m_e/(2m_p): a few times 10⁻⁴.
5. The excess: R−1 = (x_p−x_d)/(1+x_d). With equal shares, x_p−x_d scales like x, so d ln(R−1) = (1−fp)(1−μd)(1,−1). This is order one.

**Status RESPONDS.** A dimensionless observable moves. The level law is not in STO.

**Held fixed matters.** With an infinitely heavy nucleus R = 1 and the card would show nothing.

**Limits.** The order-one response of R−1 is a fraction of a number that is itself about 3 × 10⁻⁴ (memory). So it gives no better reach than R. Nuclear size also enters the measured isotope shift and depends on Λ and quark masses; it is not modelled. Recoil beyond m_r, and QED, are left out.

## F02 · D5-02 · Bohr radius

1. Law (memory): a = 1/(α m_r).
2. Response: (−1+(1−fp)μp, −(1−fp)μp), dim −1. Infinite mass: (−1, 0), the rod of the brief.
3. a m_p = (1+m_p/m_e)/α: response (1−fp)(1−μp)(−1, +1). a m_e = (1+m_e/m_p)/α: response (1−fp)μp (1, −1).
4. a_D/a_H = 1/R, so it repeats F01.

**Status RESPONDS**, through a m_p. **The choice of unit is the whole content:** in electron Compton lengths the atom hardly changes, in proton Compton lengths it changes at order one. a m_p is the mass ratio m_p/m_e over α in disguise; it is not a separate test. Limits: nuclear size and QED left out.

## F03 · D5-03 · Fine structure

0. The splitting is α⁴m_r/32: it carries the reduced mass, as the response row does.
1. Dirac–Sommerfeld levels (memory): E(n,j)/m = [1+(Zα/(n−j−½+√((j+½)²−(Zα)²)))²]^(−½).
2. n = 2: E(j=3/2) − E(j=1/2) = m (Zα)⁴/32 + O(α⁶). Checked in check.py.
3. Over |E₁| = α²m/2 this is α²/16. No mass is left.
4. Reduced mass: at leading order both scale with m_r. Recoil terms of relative order (m_e/m_p)² differ (Breit, Barker–Glover; memory, not derived). Their response is of order 10⁻⁶ or smaller and is not listed as zero exactly.
5. Electron anomaly: corrections of order a_e ≈ α/2π are pure numbers at fixed α.

**Status SILENT.** STO has no fine-structure law. The ratio to the gross structure is fixed because both scale with the reduced mass at fixed α.

Withdrawn after review: the first status was REWRITTEN by S4. S4 states neither the splitting nor α²/16; it is about masses aΛ+bv. E6d takes the Dirac ground-state energy and shows ticks = energy; it gives no splitting.

**Held fixed matters.** If α moves, this ratio is the first thing that moves.

## F04 · D5-04 · Hyperfine splitting of the ground state

1. Fermi energy (memory): E = (4/3) g_p α⁴ (m_e²/m_p) (1+m_e/m_p)⁻³, times (1+a_e). Equivalent form (16/3)α² R_∞ (μ_p/μ_B)(1+m_e/m_p)⁻³, checked symbolically.
2. Here g_p stands for the whole nuclear factor: magnetic moment and finite size. Write d ln g_p = kg (d ln v − d ln Λ). kg is not computed here. For heavy atoms the size matters too, because the nuclear radius depends on quark masses: for Cs, g-factor 0.009, radius −0.007, total 0.002 (Dinh et al. 2009, arXiv:0903.2090, Table II, as quoted in [review](review.md); not opened by the author).
3. d ln E: v = 2 − fp + kg − 3(1−fp)μp, Λ = fp − 1 − kg + 3(1−fp)μp. Sum 1.
4. Over the Rydberg energy of H: (8/3) α² g_p (m_e/m_p)(1+m_e/m_p)⁻². Response (1−fp+kg−2(1−fp)μp)(1, −1).
5. Two hyperfine clocks of different atoms both carry m_e²/m_p. At leading order only kg(A) − kg(B) is left. Relativistic factors depend on α (memory). The finite nuclear size is inside kg.

**Status RESPONDS.** Hyperfine against optical sees v/Λ at leading order, unless kg = −(1−fp). The hyperfine law is not in STO.

**Why not REWRITTEN by S2.** S2: d ln(m_A/m_B) = (f_A−f_B) d ln(v/Λ), f the Higgs-made fraction of a mass. The hyperfine frequency is not a mass of the form aΛ+bv. Its effective exponent 2−fp+kg is not a mass fraction and need not lie between 0 and 1.

## F05 · D5-05 · Compton wavelength and frequency

1. λ̄ = ħ/(mc), ω_C = mc²/ħ. STO E3: proper time = Compton phase × ħ/(mc²). P1: ∫(−T)d⁴x = mτ.
2. Electron: ω_C (1, 0), λ̄ (−1, 0).
3. H atom, m = m_p + m_e − E_b (E6, E6b: the clock reads the whole mass), E_b = α²m_r/2: v = (fp m_p + m_e − E_b(1−(1−fp)μp))/m, Λ = (1−fp)(m_p − E_b μp)/m. Sum 1. So an atom's Compton clock is almost a Λ clock, with v-share near fp.
4. m_e/m_p: (1−fp)(1, −1). An electronic optical frequency over the Compton frequency of a heavy atom: the same at leading order. The atom's electrons and nuclear binding are dropped there.
5. The Compton shift of a scattered photon, Δλ = 2πλ̄_e(1−cos θ) (memory), uses the same length. E3 does not speak about scattering.

**Status RESPONDS**, through m_e/m_p (S2). E3, with P1, restates the Compton relation itself. The first status, REWRITTEN, was corrected under the status precedence. STO takes ħ as input. The frequency is a clock reading by identity; no device that counts it directly is claimed here.

## Which clock pairs see v/Λ

Write each rate as v^x Λ^(1−x). A pair sees x_A − x_B.

| Clock | x at leading order |
|---|---|
| electronic optical (gross or fine structure), electron Compton | 1 |
| H hyperfine | 2 − fp + kg |
| atom or nucleon Compton | fp |

| Pair | x_A − x_B | Sees v/Λ? |
|---|---|---|
| optical / optical, same atom; fine / gross | 0 | no |
| optical H / optical D | (1−fp)(μp−μd) | only suppressed by ≈ m_e/2m_p |
| hyperfine / hyperfine, two atoms | kg_A − kg_B | only through g-factors |
| hyperfine / optical | 1 − fp + kg | yes |
| optical / atom Compton | 1 − fp | yes |
| hyperfine / atom Compton | 2 − 2fp + kg | yes |
| Compton / Compton, two heavy atoms | difference of mass shares | yes, small (S2) |

## Observations

1. **E7 is stated more widely than it is proved.** See the points for the author of STO below.
2. **E6b reads the mass, not the line.** "A hydrogen atom's clock reads its whole mass" is the Compton clock (x ≈ fp). The laboratory atomic clock is a level difference (x ≈ 1 or 2). The two are far apart.
3. **STO N5 and the Cs clock.** The first version asked whether the g-factor was forgotten. It was not: Lange et al. subtract it (per the review). The open point is different, see below.
4. D5-02 (a m_p) and D5-05 (m_e/m_p) carry the same combination. It is one observable, not two.
5. D5-03 is an identity of the common electron scale, not a check of STO.

## Points for the author of STO

### E7 wording

1. E7 says: every clock ratio drifts as (f_A − f_B) d ln(v/Λ_QCD).
2. S2 defines f as the Higgs-made fraction of a mass.
3. The E7 proof (`proofs/correspondence.py`, `e7_gr_is_the_frozen_sector`, read) takes the clock ratio to be a mass ratio m_A/m_B.
4. So it covers clocks that read a rest mass (Compton clocks, E6). It does not cover transition clocks.
5. For H hyperfine against optical the coefficient is 1 − fp + kg. That is not the difference of the two atoms' mass fractions.
6. The algebra is not wrong. The word "every" is wrong if f keeps its S2 meaning.
7. The half "v/Λ frozen implies every dimensionless ratio constant" holds at fixed α and Yukawas.

Suggested wording: "every ratio of rest masses drifts as (f_A − f_B) d ln(v/Λ); a ratio of clock frequencies drifts as (K_A − K_B) d ln(v/Λ), K the log-slope of the frequency." K need not be a mass fraction or lie in [0, 1]. The same caution applies to "one difference, f_A − f_B" where it covers clocks and free fall together.

### N5 drift bound, recombined

Sources of the numbers: STO `proofs/core_numbers.py` (read) for the μ inputs. The other values are as quoted in [review](review.md) from Lange et al. (arXiv:2010.06620), Dinh et al. 2009 and Flambaum and Tedesco 2006 (nucl-th/0601050). The author did not open these papers. −5.95 is memory.

1. STO: drift μ̇/μ = (−8 ± 36)·10⁻¹⁸ per year. Bound (8 + 2·36)·10⁻¹⁸ / 0.952 = 8.4·10⁻¹⁷.
2. Lange measured d ln(ν_E3/ν_Cs) = (−3.1 ± 3.4)·10⁻¹⁷ per year.
3. To get μ they removed the α part and a Cs quark-mass part, (1.4 ± 0.9)·10⁻¹⁷, with X_q = m_q/Λ treated as independent of μ.
4. With fixed Yukawas both follow v/Λ. Then d ln(ν_E3/ν_Cs) = κ_α d ln α − (1 − fp + κ_Cs) d ln(v/Λ).
5. κ_α = −5.95 − 2.83 = −8.78. κ_Cs = 0.002. 1 − fp + κ_Cs = 0.954.
6. α held fixed: (3.1 + 2·3.4)·10⁻¹⁷ / 0.954 = 1.04·10⁻¹⁶.
7. α part removed, d ln α = (1.0 ± 1.1)·10⁻¹⁸: centre −3.1 + 8.78·0.10 = −2.22; error √(3.4² + (8.78·0.11)²) = 3.53 (units 10⁻¹⁷). Bound (2.22 + 7.07)/0.954 = 9.7·10⁻¹⁷.
8. Cross-check: removing also the quark part, −2.22 + 1.4 = −0.82 and √(3.53² + 0.9²) = 3.64. This gives back STO's (8 ± 36)·10⁻¹⁸ in size. So the inputs are consistent with each other.
9. κ_Cs = 0.009 instead changes the bound by under 1 %.

Result: the arithmetic reproduces. The N5 drift bound looks too strong by about 15 to 25 %. The order of magnitude is unchanged.

Limits: a hand recombination of published values, errors in quadrature, correlations ignored, not a refit. The review says the potential bound changes little (about −4·10⁻⁹ against an error of 45·10⁻⁸), so L9 is unaffected; this line was not recomputed here, the needed input is not quoted. Results that use the drift bound (the review names N6, N7, N8, N12) were not rerun.
