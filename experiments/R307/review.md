# R307 · independent review (and the R309 pass-3 list)

2026-12-24. Reviewer run. I ran my own count over `translation/D*.json` before opening NOTES.md, check.py and RUN-001.md. I had read the brief and PLAN.md first. `check.py` replays: PASS R307. No literature source was reopened, so the F04 labels are judged on wording only.

## Own count

45 cards, 158 rows, 115 dimensionless, 36 blind, rank 2 (unknown symbols left free). All dimensionless rows obey the sum rule. Of the 79 responding rows, 49 depend on v/Λ only, with or without unknowns. 26 of those have no unknown but `fp`. Vectors proportional to (m_p/M)²: 9 rows. Proportional to m_p m_e/M²: 10 rows. These match the note.

Cross-field matches worth recording:

- D5-04 (hyperfine/Rydberg), D8-02 (21 cm against optical) and D6-04 (ν_Cs τ_μ) all read 1 − fp + nuclear factor. The family filter drops them because of the unknown symbol. D5-04 calls the H factor `kg` and D8-02 calls it `kp`. D6-04's `kg` belongs to Cs.
- D6-04 ν_optical τ_μ is blind only because the muon and electron Yukawas are fixed. It can fail in nature if they are not.
- D2-05 (Eötvös number) depends on v/Λ only, with unknowns fA and fB.
- D8-01 (radiation H/m_e) and D8-02 (optical line in Planck units) share m_e/M, a combination outside A, B and C.

## Findings on R307

**1. ERROR · a smallest spanning set is one card, not two.** D6-01 alone holds m_e/m_p = (1−fp, fp−1, 0) and m_p/M = (fp, 1−fp, −1). They are independent.
Fix: F01 "One card spans both: D6-01, with m_e/m_p and m_p/M_Planck. A gravity row and a non-gravity row are needed, not two cards." RUN-001: "rank 2; one card (D6-01) spans it".

**2. ERROR · "Family A appears in every field except gravitation".** D2 has a row in this direction: the D2-05 Eötvös number, (1−fA−fB)(1, −1, 0). The filter removed it only because fA and fB are unknowns.
Fix: "Among rows with no unknown but fp, family A appears in every field except D2. D2 has one such row with unknown shares (D2-05)."

**3. GAP · family A is not a power of m_e/m_p in every row.** The family is the v/Λ direction at fp = 0.048. D6-02 (m_π/f_π, m_π/m_p, m_μ/m_π) and D4-05 (S/(Nk)) are proportional in log response only, at one point, with fixed Yukawas.
Fix: name A "v/Λ, seen as m_e/m_p" and write "their logarithmic response is proportional to one of three combinations".

**4. GAP · relation 2 omits what is held.** The matter density is held right: each quantity is G m_p m_e times a fixed number, with one power of G. But this needs (a) a solid body of fixed nucleon number and fixed radius in Bohr radii, not a star whose radius follows G; (b) dust only, K = Λ = 0, with nucleon number per Bohr volume held, dark matter left out; (c) the expansion rate squared, H²/m_e². "Redshift in atomic units" has no meaning, since z is a number.
Fix: "The redshift of a solid body of fixed nucleon number and size in Bohr radii, the inverse Eddington time in electronic ticks, and H²/m_e² for dust at fixed nucleon number per Bohr volume each equal G m_p m_e times a fixed number. It could fail if G differed between the systems, or if the held lists did not hold."

**5. GAP · relation 3 mixes three kinds.** S(T/M)² is not a card row. It is a closed combination of D7-03 rows (it does vanish). The blind rows also include D8-05 |Λ|a²/k, which is a pure number in STO's own closure and not in ordinary theory.
Fix: "Most blind rows are pure numbers in ordinary theory: ... The combination S(T/M)² of D7-03 also is. D8-05 |Λ|a_max²/k is a pure number of STO's closure."

**6. WORDING · "No relation in this table could fail in nature".** F03 has no table. F04 also lists the one-moving-v and α relations, which can fail.
Fix: "None of relations 1 to 3 can fail while the imported laws and the held lists hold. That is a negative result. The relations of the one-moving-v premise (R298, R310) can fail."

**7. GAP · α step.** The number is right: 6 from leptons and c, b, t, plus 4/9 from u, d, s through Λ ∝ v^(2/9); (4/3)(58/9) − 7 = 43/27; divided by 2π gives 43/(54π). The note does not say it is a derivative, and leaves premises out.
Fix: "d ln α / d ln v = (43/54π) α ≈ 1.85·10⁻³, if the electroweak and strong couplings are fixed far above v, at one loop, with sharp thresholds and the light-quark thresholds taken to follow Λ (a rough hadronic model)."

**8. WORDING · labels.** PLAN allows known, not found or trivial. Use "known" for "known in kind", and "known (standard thresholds); no separate search" for "textbook step". The "abstracts only" and "search summary only" limits are honest and should stay.

**9. GAP · F02 of the plan asks which bound is stronger.** The note only points to R309 and says nothing for B and C.
Fix: add "No bound for B or C was collected here." For A, name the strongest row by epoch from R309.

**10. WORDING · F01 and the last section.** New directions also come from letting Yukawa couplings vary. Add it to the list. Replace "would raise the bar" by "would add cards to the count".

**11. GAP · check.py tests less than the note says.** The orbit, clock and α assertions use typed constants, not the card files. `fam B + A = C` and `5/3·41/10 − 19/6 = 11/3` cannot fail. The counts 36, 115, 45, 26, 9 and 10 are printed, not asserted. Relations 2 and 3 are not checked. The sum-rule and rank assertions can fail on bad cards. The negative control only tests another typed vector.
Fix: read T and r from D2-04. Assert the counts. Assert that the D2-02 z, D7-04 time (sign reversed) and twice the D8-01 dust H/m_e vectors are equal. Unused output `orbit_over_clock` can go or be explained.

**OK** · 45 cards and 115 rows; 36 blind, 79 responding, 26 + 9 + 10 = 45; C = A × B; rank 2 and the sum rule; relation 1 (T ∝ 2πm r²/J, so T r⁻² m_e/m_p is fixed, and the card vectors agree); the five heat cards are SILENT; `silent_on` is filled on 42 of 45 cards.

Verdict on R307: accept after fixes 1, 2, 4 and 6. The others improve it.

# R309 · "Cards with a measured comparison"

| Card | Observable on the card? | Verdict for pass 3 |
|---|---|---|
| D6-01 | yes, row m_e/m_p; the methanol and H₂ analyses measure μ | accept |
| D5-05 | yes, row m_e/m_p, the same as D6-01 | accept; same data, not a second test |
| D5-04 | yes, row hyperfine/Rydberg; x = g_p α²/μ is that ratio at fixed α, the reduced-mass term is negligible | accept, with metal lines as proxy for Rydberg (stated) |
| D8-02 | yes, extra row (1+z_21)/(1+z_opt) | accept; same Rahmani datum as D5-04 |
| D2-02 | yes, but z_j − z_k is in the objective form, not in a response row (the optical and Cs rows are its parts) | accept; say "objective form" |
| D2-05 | yes, row "Eötvös number of the pair A, B" is what MICROSCOPE measures for Ti, Pt | accept |

**ERROR · the reason for excluding D2-05 does not hold.** R309 counts STO's own H₂ and Lange rows, and the brief allows numbers quoted in STO if this is said. N2 is as much a published measurement as those.
Fix: add the row "D2-05 | Eötvös number of Ti, Pt | |η| ≲ 7·10⁻¹⁵ (|central| + 2σ, errors in quadrature, from η = (−1.5 ± 2.3 ± 1.5)·10⁻¹⁵) | Touboul et al. 2022, arXiv:2209.15487, quoted from STO bridges.md N2; not opened here". Delete the D2-05 sentence under "No for the others". Add the limit: the data bound β (|d ln(v/Λ)/dU| < 2.5·10⁻¹², using Damour–Donoghue charges). They allow β = 0, where the card's η response is not defined. This is a comparison, not a confirmation.

**WORDING** · D2-02: add that its clock bound on β is about 4·10⁵ weaker than the D2-05 route (STO L9).

Accepted pass-3 list: **D2-02, D2-05, D5-04, D5-05, D6-01, D8-02**. Six cards rest on four kinds of measurement: μ spectra, the 21 cm/metal ratio, the Yb⁺/Cs annual modulation and MICROSCOPE. No other card gains a match from the R309 rows. Oklo matches no card observable.
