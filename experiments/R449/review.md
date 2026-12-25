# R449: independent review

2026-12-25. Reviews [NOTES.md](NOTES.md) and [check.py](check.py) against [PLAN.md](PLAN.md). Own script: [review_check.py](review_check.py) (passes, under 1 s). STO text read at 1e99ddb4889c7d97223ec4f6ae617697d73b9d93. Authors' files not edited.

## Verdict

The algebra and the portal numbers are correct. The note hides that every free-fall number assumes c = 2/7 (R448's Higgs portal), mislabels that total charge as f_E, and states the wrong phase fraction at the upper edge.

## The f_E question

du/dΦ = 2 (c + f_E) β², with f_E = 0.048 (R448). R449's "f_E = 0.337" is c + f_E = 2/7 + 0.048 = 0.3337. The extra 1 % is rounding: |d| < 3.5e-6 instead of 3.52e-6 (β = 1.925e-6 instead of 1.935e-6). R449 is consistent with R448 for c = 2/7 only. "f_E = d ln m_Earth/du" can be read with the mass in Planck units, but it clashes with R448's f_E, and c is never named.

## MUST

**M1. State c and give c = 0.** STO's N12 text holds Λ_QCD fixed, and R348 says STO leaves Λ/M_Pl open. R448 says the bound on β depends on c by a factor 2.65 between these two. With β_max = 5.10e-6 (c = 0):

| m [eV] | coupling ratio peak (rms): 2/7 → 0 | peak du/dΦ / N2 | largest drift after free fall, /N5 | phases passing |
|---|---|---|---|---|
| 7.4e-30 | 6.3 (4.4) → 2.4 (1.7) | 39 → 5.6 | 0.31 → 0.77 | 10 % → 28 % |
| 1e-29 | 4.7 (3.3) → 1.8 (1.25) | 22 → 3.1 | 0.31 → 0.70 | 14 % → 38 % |
| 3e-29 | 1.6 (1.2) → 0.62 (0.44) | 2.7 → 0.38 | 0.27 → 0.28 | 42 % → all |
| 5.08e-29 | 1.0 (0.71) → 0.38 (0.27) | 1.01 → 0.14 | 0.18 → 0.18 | 93 % → all |

Section B also changes. At c = 0 and Ω_φ = 0.03 the ceiling is 1.49e-16 per year (1.44 N5), not 5.6e-17 (0.54 N5). It is below N5 only for Ω_φ < 0.015, not 0.10. At Ω_φ = 0.0095 it is 0.81 N5. The verdict bullets "at most about 0.31 of N5" and "5.6e-17", and the table of stricter bounds, hold for c = 2/7 only. (Gluon, c = −1: ratio 10.6 to 1.7, ceiling 0.32 N5.)

Corrected premise 2: "Higgs portal, c = 2/7: the Earth's total charge is c + f_E = 0.334 (f_E = 0.048). c is not fixed by STO; c = 0 (Λ/M fixed) gives β_max = 5.10e-6."

**M2. Upper-edge phase fraction.** "all of them at the upper edge (marginally, r = 1.01)" is wrong. r = 1.006 > 1, so the fraction is (2/π) asin(1/r) = 0.93. Corrected: "about 93 % at the upper edge (r = 1.006)".

**M3. The comparison with STO's "3 to 6" is not like for like.** `proofs/quadratic_field.py` says the reviewer's estimate used universal charge 0.083 and an unverified Poisson factor 2. R449 uses 0.334. With 0.083 in R449's formula the peak ratio at the lower edge is 3.1, not 6.3. The note lists 0.083 as not reproduced, yet its table says "Partly" and matches 4.4 to 6.3 to "3 to 6". STO also speaks of the needed coupling, so the coupling ratio, not its square, is the matching quantity.

Corrected sentence: "STO's N12 marks the equivalence-principle bound as 'not computed, and not shown to pass'. Our estimate, not a check of the reviewer's: for the Higgs portal the free field's coupling exceeds the free-fall limit 6 times (peak; 4.4 rms) at the lower edge, i.e. du/dΦ is up to 39 times N2, and the excess falls as 1/m to about 1 at the upper edge. With Λ/M_Pl fixed the factors are 2.4 (du/dΦ 5.6 times N2) and 0.38 (0.14 times N2). Phases near a zero of the field pass at every mass."

The quote of N12 in full: "**Not computed, and not shown to pass:** the equivalence-principle bound (an order-of-magnitude estimate by the reviewer puts it 3 to 6 times above N2's bound, uncertain by a factor of a few; SIRA M187), ..."

## SHOULD

- **S1. H₀.** R449 uses 67.4, R448 uses 70. Portal ceiling at Ω_φ = 0.03: 5.6e-17 (67.4) against 5.9e-17 (70, R448's "matter-like" row). At 0.0095: 3.2 against 3.3e-17. N5 crossing: Ω_φ = 0.101 against 0.094. State both.
- **S2. Not new against R448.** R448's matter-like row already is this ceiling (1 + w ≤ 2 gives √(6 Ω_φ)). Say so. What R449 adds is the quadratic case.
- **S3. "For any u(φ)"** needs "with V ≥ 0 and β_max for the stated c".
- **S4. "20 to 39"** are phase average and peak of u. "About 1 at the upper edge" is the peak; the average is 0.5.
- **S5. Density.** STO's switch gives Ω_φ = 0.0103 to 0.0125. The exact ODE gives 0.0106 to 0.0131 and drift 1.02, 0.77, 0.29, 0.185 N5 (against 1.00, 0.75, 0.28, 0.18). The column is sound.

## Holds

- u = ū (1 + cos 2θ), ū = (3/2) C Ω_φ H₀²/m² = C ρ_φ/(2 m² M²); drift amplitude 3 C Ω_φ H₀²/m.
- Ω_φ = Ω_m ξ² δv_rec/(3C): 0.03 × 0.315 = 0.0095 at C = 0.25.
- β_eff² = 2Cu, du/dΦ = 4 (c + f_E) C u.
- Free fall as a snapshot: the period is over 10⁶ yr, so MICROSCOPE and the clocks see one phase.
- The phase maximum. β φ̇ goes as sin 2θ, and both NOTES.md and check.py handle it: full amplitude for r ≤ √2, else (2/r)√(1 − 1/r²). A brute-force maximum over θ agrees. The ceiling is reached only for large r.
- "1.00 × N5 at the lower edge", "0.18 at the upper edge" (0.176; 0.133 with the matter formula).
- du/dΦ scales as coupling².
- Linear case: ceiling values (c = 2/7, H₀ = 67.4), amplitudes, 6.5e-31 eV for Oklo, frozen value 9.7e-7, 10 yr at 1.3e-23 eV.

## Not checked

N2, the composition charges, the Oklo limit, the density bounds quoted from memory, screening.
