# R346 · second review: quotations, newer limits, advice for STO

2026-12-24. Reviewed: PLAN.md, NOTES.md, sources.md. I read the notes first, so this is not a blind derivation. PDFs were fetched again from arxiv.org; the eight hashes in sources.md match.

## Verdicts

| Target | Verdict |
|---|---|
| F01, what the papers removed | OK, with one WORDING error and one missing sign convention |
| F02, two routes | OK (arithmetic of both routes re-done) |
| F03, 1.04e-16 per year | OK. No stronger published single limit found |

## Part 1 · F01 against the papers

- **OK.** Lange et al.: the quoted sentence, -8(36)e-18, alpha 1.0(1.1)e-18, the Cs term 0.14(9)e-16 and R = -3.1(3.4)e-17 are as printed.
- **OK.** Huntemann et al.: the subtraction sentence, its source (87Rb/133Cs) and kappa = 0.002 are as printed.
- **OK.** Godun et al.: the sentence on the Cs g-factor, B_Cs = -1 and A = -5.95, 0.88, 2.83 are as printed.
- **OK.** Filzinger et al.: 1.8(2.5)e-19. A keyword search found no mass-ratio limit.
- **OK.** Guena et al.: all numbers are as printed, including the 0.048 basis change.
- **OK.** Flambaum and Dzuba 2008, Table III: Cs kappa = -0.016, radius -0.025. Dinh et al.: 0.009, -0.007, 0.002.

**WORDING (W1).** Guena et al. define mu = m_e/m_p (McGrew et al. too). Lange, Huntemann, Godun and Schwarz use m_p/m_e. In the Guena row replace "global fit: mu 1.5(3.0)e-16" with "global fit: mu = m_e/m_p (opposite sign to the other rows) 1.5(3.0)e-16".

**ERROR (E1, small; no number in the bound changes).** 0.110 is only the light-quark coefficient of the valence model. With the strange quark it is 0.127, the value used in the F03 table. Replace

> Flambaum and Tedesco 2006 (nucl-th/0601050) give for the Cs magnetic moment 0.110 (valence nucleon), 0.044 (with the other nucleons) and, as final value, 0.009 (with the spin-spin interaction), for a common relative change of light and strange quark masses.

with

> Flambaum and Tedesco 2006 (nucl-th/0601050) give for the Cs magnetic moment 0.127 (valence nucleon; 0.110 light quarks plus 0.016 strange), 0.044 (with the other nucleons) and, as final value, 0.009 (with the spin-spin interaction), for a common relative change of light and strange quark masses.

## Part 2 · Newer or competing limits

With alpha and Yukawas fixed, every optical/Cs ratio obeys R = -(1 - 0.048 + kappa) x = -0.954 x. The optical sensitivity K drops out. So the bound is (|R| + 2 sigma)/0.954.

| Work | Published ratio drift, 1e-17 /yr | Bound on x, 1e-16 /yr | Read |
|---|---|---|---|
| Lange et al. 2021, Yb+ E3/Cs, arXiv:2010.06620 | -3.1(3.4) | (3.1+6.8)/0.954 = **1.04** | results pages |
| Schwarz et al. 2020, Sr/Cs, world data over 12 years, arXiv:2005.07408 | -4.2(3.3) | (4.2+6.6)/0.954 = 1.13 | Secs. III, IV |
| McGrew et al. 2019, Yb/Cs plus rescaled Sr/Cs, arXiv:1811.05885 | -4.9(3.6) | (4.9+7.2)/0.954 = 1.27 | drift pages, App. D |
| Huntemann et al. 2014 and Godun et al. 2014 | older Yb+ analyses | weaker (their mu errors are 11e-17 and 16e-17) | as in part 1 |
| Sherrill et al. 2023, arXiv:2302.04565 | none found; minutes to a day | no drift bound | abstract, keyword search |
| Kobayashi et al. 2022, Yb/Cs, arXiv:2212.05721 | none found; oscillation search | no drift bound | keyword search only |
| Elder et al. 2025, arXiv:2504.07179 | no new drift; quotes Lange's -8(36)e-18 and McGrew's 5.3(6.5)e-17 | none | drift paragraphs |

The published mass-ratio numbers must not be used directly. McGrew's 5.3(6.5) and Schwarz's -6.9(6.5) (both e-17) have a measured alpha drift and a free quark-mass term taken out, which STO's premises do not allow.

**Strongest today (in what I found): Lange et al. 2021, 1.04e-16 per year.** Schwarz et al. is close behind and confirms the size with another optical clock.

**Search limits.** A few web searches and the papers above. Not found is not proof of absence. Not read: a 2025 JHEP article on Lambda_QCD from clock comparisons (JHEP11(2025)086; the server did not deliver it), BIPM frequency-adjustment fits, raw data. The JHEP article is the one open lead.

**GAP (G1, a stronger number probably exists but is not published).** Under STO's premises Lange and Schwarz measure the same x. A naive weighted mean, -3.7(2.4)e-17, would give 0.88e-16. This is **not** a result: both rest partly on the same PTB caesium fountains, so the errors are correlated, and no joint fit was done. Do not print it.

Replace in "What would change the verdict":

> or a newer E3/Cs series. None was done or searched for here.

with

> or a newer E3/Cs series. No joint fit was done. A second review searched briefly and found no stronger published single limit: Sr/Cs (Schwarz et al. 2020) gives 1.13e-16 and Yb/Cs with Sr/Cs (McGrew et al. 2019) 1.27e-16. See [review-2](review-2.md).

## Part 3 · Advice for STO

"Print 1.04e-16 per year" is still the right advice. No newer number should replace it. STO should say that it derives it from the frequency ratio, because the paper's mass-ratio limit contains assumptions STO rejects. Print 1.04, not 1.0: rounding down would tighten an upper bound.

Proposed text (STO is read only here; this is for its author):

- N5 row: replace "clocks today < 8.4 × 10⁻¹⁷ per year" with "clocks today < 1.04 × 10⁻¹⁶ per year (our conversion of the Yb⁺ E3/Cs ratio drift −3.1(3.4) × 10⁻¹⁷ per year of Lange et al. 2021, at fixed α and Yukawa couplings, |central| + 2σ)".
- O6 summary: replace "8.4 × 10⁻¹⁷ per year (clocks)" with "1.04 × 10⁻¹⁶ per year (clocks)".
- O6 table: replace "| drift of ln(v/Λ_QCD) today | 8.4 × 10⁻¹⁷ per year |" with "| drift of ln(v/Λ_QCD) today | 1.04 × 10⁻¹⁶ per year |".
- `core_numbers.py` computes the old number from the mass-ratio limit, so it needs the same change of input.

**GAP (G2).** NOTES does not say that other STO numbers use this bound. Add to F03:

> STO numbers that use this bound must be recomputed if it changes. N6: "38 times below N5" becomes about 47, and the "about 3 years" repeat time shortens. N7 and N12 scale their limits with the drift bound (factor 1.24 for N7). These were not rerun here.

## Weakest step

"Strongest today" rests on a short search. The bound itself rests on one series with a linear fit, at 0.9 sigma from zero, and on premise P2 for the strange quark.
