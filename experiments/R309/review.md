# R309 · independent review

2026-12-24. Reviewer run. I wrote down the conversions of the five published quantities to ln(v/Λ) before opening NOTES.md, check.py and sources.md. I had already read the brief, PLAN.md and the R303 review. `check.py` replays: PASS R309.

Reopened as PDF text, named passages only: 0807.4943, 2508.07266, 1412.7757, 1206.2653, 1811.05885, 2010.06620, 2105.08015, 1311.3438, 1306.1571, nucl-th/0601050. Opened in addition: hep-ph/0212403, astro-ph/0211545, 2402.08626, and STO bridges.md N1–N5, theory.md N6–N12. Not reopened: Bedaque et al., Berengut et al. (BBN), Davis–Hamdan, Ubachs, the K_q papers.

## Findings

### F01 Oklo

**1. ERROR · the bound is for the u, d response only, and the missing strange term can be the largest one.** Flambaum and Wiringa say that they "do not consider effects of variation of the strange quark mass", that these are more uncertain, and they point to their refs. [3, 15]. Under the note's premise (Yukawas fixed) m_s/Λ moves with v. Flambaum and Shuryak 2002 (hep-ph/0212403) call m_s the most important quantity and give |δ(m_s/Λ)/(m_s/Λ)| < 1.2·10⁻¹⁰ from Oklo, with a second solution (−0.56 ± 0.05)·10⁻⁹. That rests on a σ-meson model of the nuclear force.
Fix: in F01 add: "The 10 MeV coefficient contains u and d only. The strange quark also follows v. Its term is model-dependent; one 2002 model (hep-ph/0212403) finds it dominant, 1.2·10⁻¹⁰ (non-zero solution −5.6·10⁻¹⁰). A cancellation between the two terms is not excluded here." In F05 replace "u,d only" by "u, d response only; strange term not included". Do not offer 4·10⁻⁹ as a bound on v/Λ without this sentence.

**2. GAP · "older, wider figure" is not the envelope.** The three analyses give 2·10⁻⁹, 7·10⁻⁹ and 2.6·10⁻⁹ (2σ, eqs. 13–15). The headline 4·10⁻⁹ is narrower than the second. The 2025 value uses the same 10 MeV and the same 20 meV as eq. 13, so it is not a newer or independent measurement.
Fix: write "4·10⁻⁹ (the authors' summary; the single analyses give 2 to 7·10⁻⁹)" and "the 2025 paper quotes the 20 meV case".

**3. GAP · the second branch has no number.** δE_r from −101.9 to −79.6 meV gives |Δ ln(v/Λ)| = (0.8 to 1.0)·10⁻⁸ with α fixed and u, d only. FW say that one analysis tentatively ruled it out with Gd data.
Fix: add this sentence and put the branch in the table row.

**4. OK** · X_q ∝ v/Λ for u, d at fixed Yukawas; the average drift 2.2·10⁻¹⁸ per year against N5's present rate 8.4·10⁻¹⁷; the factors 38 and 76; the statement that the two compare only under a linear drift.

### F02 Sun

**5. GAP · the ceiling is N3 times the eccentricity, and the note does not say so.** STO N3 already applies N2 to the Sun's field at 1 au: 2.4·10⁻²⁰. Times e = 0.0167 gives 4.0·10⁻²².
Fix: add "This is e times STO's N3; only the two clock conversions are added."

**6. GAP · strange quark in the clock rows.** K_q(²²⁹Th) is a light-quark coefficient; the strange response is not known here. κ_Cs is model-dependent: 0.002 (quoted, not opened) against κ_q + κ_s = 0.044 in Flambaum–Tedesco's ¹³³Cs column.
Fix: add both to the limits of F02. With f_p = 0.093–0.109 the optical/Cs ceiling is 3.7·10⁻²² (not 3.9), and the 4.9·10⁻¹⁸ thorium figure is "light quarks only".

**7. WORDING · source charge.** "Can differ" is right. My estimate, not from a source: in the N1 family the Sun's and the Earth's charges are both close to the universal d_g, or both close to f_p, so they differ little unless d_g is tuned. Fix (optional): "differs strongly only if the universal coupling is tuned to cancel".

**8. WORDING · Tobar.** 4.8·10⁻⁶ is the standard error; the result is 3.6(4.8)·10⁻⁶. Fix: write "3.6 ± 4.8·10⁻⁶".

**9. OK** · e·GM/(a c²) = 0.016709 × 9.870·10⁻⁹ = 1.649·10⁻¹⁰, also the value in McGrew, Lange and Tobar; 4.1·10⁻²²; |K_q − 1| = 1.19·10⁴; McGrew 3.8·10⁻⁶ and 2.2·10⁻⁶; Lange 1.02·10⁻⁶; ratio 4·10⁵.

### F03 helium

**10. ERROR · "blocked" is too strong.** Calculations that move v and the v-dependent BBN inputs exist. Yoo and Scherrer 2002 (astro-ph/0211545, abstract): −(0.6–0.7)·10⁻² < Δv/v < (1.5–2.0)·10⁻², with the deuteron binding included, range set by the binding model, ⁴He and D data of 2002; strong scale not varied as far as my text search shows. Burns et al. 2024 (2402.08626, abstract): |δv/v| about 0.01, but they let Λ move through quark thresholds (roughly v^0.25), so it is not at fixed Λ.
Fix: replace the obstacle by: "Published BBN calculations vary v (astro-ph/0211545; 2402.08626). They were not read. A row needs the reading of what each holds fixed, the deuteron model and the data used." RUN-001: F03 "not blocked; open, sources found in review, not read". Remove "no calculation" from the RUN table. The statement about Bedaque et al. and Berengut et al. may stay.

### F04 distant gas

**11. ERROR · κ_gp drops the strange quark, although the same table gives it.** Flambaum–Tedesco, ¹H column: κ_q = −0.087, κ_s = −0.013. With v moving all three, κ = −0.100.
Fix: in F04 use d ln x = (1 − f_p − 0.100) d ln(v/Λ); the bound is 3.2·10⁻⁶ (not 3.1) at f_p = 0.048 and 3.4·10⁻⁶ with f_p about 0.1. In check.py set kgp = F(-100,1000), expect 3.17e-6, and update the F05 row.

**12. GAP · f_p with the strange quark is not propagated.** The note calls it "an open correction" without a size. With 1 − f_p = 0.89–0.91 every μ and x bound is weaker by 5 to 8 per cent.
Fix: add the second column of the table below, or one sentence giving that size. No conclusion changes.

**13. WORDING** · "14 times below" uses Muller's 3σ number; the F05 row (4.2·10⁻⁷) gives 13. Muller's own 1σ result (−1.8 ± 1.2)·10⁻⁷ gives 4.4·10⁻⁷ by the |c| + 2σ rule. So "about 4·10⁻⁷" is right for all three.

**14. OK** · numbers, levels and epoch match the abstracts: Kanekar 1.1·10⁻⁷ and 4·10⁻⁷ (both 2σ), z = 0.88582; Muller 3.6·10⁻⁷ (3σ); Bagdonaite (−1.0 ± 0.8 ± 1.0)·10⁻⁷; Rahmani x = g_p α²/μ, (−0.1 ± 1.3)·10⁻⁶, mean z = 1.36, α held fixed here.

### F05 and observations

**15. OK** · "Omission does not make any STO statement false": N5 is a table of what kinds of measurement allow, not a claim of completeness.

## Verdicts

| Target | Verdict |
|---|---|
| F01 Oklo | accept after fix 1, 2, 3 |
| F02 Sun | accept after fix 5, 6 |
| F03 helium | reject "blocked"; accept as "open" after fix 10 |
| F04 distant gas | accept after fix 11, 12 |
| F05 table | accept as below |

## Table I would accept (α and Yukawas fixed)

| Row | Bound, f_p = 0.048 | With f_p = 0.09–0.11 | Level | Epoch | Condition |
|---|---|---|---|---|---|
| Oklo ¹⁴⁹Sm | Δ ln < 4·10⁻⁹ (analyses 2–7·10⁻⁹) | same; f_p does not enter | 2σ | 1.8 Gyr ago | u, d response only; strange term not included (one model: 1.2·10⁻¹⁰); null branch, else (0.8–1.0)·10⁻⁸; α does not cancel |
| methanol, PKS1830−211 | Δ ln < 4.2·10⁻⁷ | < 4.5·10⁻⁷ | 2σ | z = 0.89 | one sight line; line-shape systematics |
| H₂ quasars (STO's) | Δ ln < 5.3·10⁻⁶ | < 5.6·10⁻⁶ | 3σ | z = 2.0–4.2 | as STO |
| H I 21 cm / metals | Δ ln < 3.2·10⁻⁶ | < 3.4·10⁻⁶ | 2σ | z ≈ 1.36 | g_p model value κ_q + κ_s = −0.100 |
| Sun modulation, derived | amplitude < 4.1·10⁻²² | same (N2 is a composition test) | from N2 at 2σ | today | e × N3; linear, massless, unscreened, Sun charge like Earth's |
| clock annual modulation (STO's) | d ln/dU < 1.02·10⁻⁶ | < 1.09·10⁻⁶ | 2σ | today | measured; no improvement found |
| ⁴He / D | no row yet | — | — | BBN | published calculations exist (−0.007 to +0.02 in one abstract); not read |
