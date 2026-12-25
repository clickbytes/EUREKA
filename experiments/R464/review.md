# R464: review of R458

2026-12-25. Independent reviewer; R458 files not edited. [check](check.py) passes. R458's `check.py` arithmetic also agrees with mine.

## Verdict

The main numbers and the conclusion on Oklo hold. Two statements in the sigma-term part are wrong and need a one-line fix each. Neither changes the N5 range.

## MUST

**M1. The "BMW 20" row in table A is not BMW 20.** `f_p = 0.088, N5 = 1.083` uses BMW's sigma_piN with the FLAG 2+1 sigma_s (44.9). BMW prints f_ud = 0.0398 and f_s = 0.0577, and R458's own sigma table gives sigma_s = 54.2.
Corrected row: "BMW 20 | 0.098 | 1.095". The other choice is to label the old row "BMW sigma_piN + FLAG sigma_s (our mix)".

**M2. "Single results run from 0.017 ± 0.07 to 0.058" is false.** FLAG 2024 Tables 71 and 72 also list MILC 09D 59 MeV (0.063), BMW 11A 67(27)(+55, -47) (0.071) and BMW 15 105(41)(37) (0.11).
Corrected: "Single results run from about 0.02 to 0.11; the large values carry large errors, and the more precise ones lie between 0.03 and 0.06."

## SHOULD

1. **The f_p "range".** 0.093 and 0.109 are each consistent (42.2 + 44.9 and 60.9 + 41.0, one N_f each). The gap is almost all sigma_piN: the two FLAG averages differ by 2.7 sigma. Corrected: "0.093 (FLAG 2+1) or 0.109 (FLAG 2+1+1); the difference is the unresolved sigma_piN puzzle, not a statistical spread. 0.085 to 0.12 is the hull of the two 1-sigma intervals."
2. **The Oklo range.** "1e-10 to 1e-8" is not a bound at either end. At a 20 meV shift the lower end is a total of about 180 MeV (singlet sigma, which R458 doubts). The upper end is a total of 2 MeV, close to one central value of R438's own combination (-1.6 MeV), with an error of about 22 MeV. A total of zero gives no bound: +10 (u,d, 0807.4943) and -10 (strange, astro-ph/0209409) cancel exactly, although they come from different models. Corrected: "about 1e-10 to 1e-8 for totals between 180 and 2 MeV; there is no upper limit, and none if the terms cancel."
3. **Say what this does to "47 times stronger than clocks".** That ratio is for u,d only. It is about 1900 at 1e-10 and 19 at 1e-8. Oklo drops below the clocks if the total is under about 0.1 MeV.
4. **Berengut et al.** "No coefficient for binding or for the resonance is printed" is wrong for binding: Eq. (4.1) and later tables give light-quark K factors. Corrected: "No strange coefficient for binding, and nothing for the resonance, is printed."
5. **The -10 MeV of astro-ph/0209409** comes only from the nucleon mass (Eq. 15, -0.05 dM with dM/M = 0.2 dm_s/m_s); it has no meson strangeness. With today's 0.048 the same term is about -2.3 MeV. The negative end of "-10 to +170" is therefore not an independent model of the sign.
6. Minor: in hep-ph/0212403 "the error does not include the theoretical uncertainty" is printed for the second solution (Eq. 40), not for the +170 MeV.

## Holds

- FLAG 2024 Eqs. (444) to (447): 60.9(6.5), 42.2(2.4), 41.0(8.8), 44.9(6.4) MeV. Strange share 0.048(7) and 0.044(9). u,d share 0.045 and 0.065. Sec. 10.4.4 says what R458 reports on PNDME 21, the N-pi prior and the 2.7 sigma.
- N5 = 9.9e-17 / (1 - f_p + 0.002): 1.038 (the value in STO `proofs/core_numbers.py` at da621a6), 1.089, 1.108e-16. The sign before 0.002 is plus.
- Heavy quarks: m_N = (1 - sum f_q) c Lambda_3 + sum sigma_q to first order, so d ln(m_e/m_N) = (1 - f_p)(7/9) d ln v. Adding c, b, t to f_p would count them twice. BMW's heavy sum is 0.212.
- hep-ph/0212403 Eqs. (15) to (17), (37), (38): K_sigma = 0.54, K_omega = 0.15, K_N = 0.19, +1.7e8 eV times dm_s/m_s.
- 0807.4943: strange "should be treated separately", citing Refs. [3, 15]; Eq. (24) is 10 MeV times dX_q/X_q.
- 2211.03325: Eqs. (18), (19), (A6) to (A8): +120 MeV times dm_s/m_s, K_sigma = 0.33 with a singlet sigma.
- 0801.1994 Eq. (8): -10 dX_q/X_q + 100 dX_s/X_s, in MeV. astro-ph/0209409 Eq. (15): -10 and -2 MeV.
- 1301.1738: K_sigma_s = 0.01 (Table I) against -0.01 (text); it varies only u,d.
- -4 to -13 MeV with errors 22 to 25 MeV: reproduced, marked as R458's arithmetic, and printed by its `check.py` (which asserts only that the size is below the error).
- "Neither sign nor size can be fixed from print" is fair for the sources read. It is not a claim about all literature, and R458 says so.

## How the sources were read

arXiv PDFs through `pdftotext`, passages only unless stated. No page images.

| Source | Read |
|---|---|
| 2411.04268 | Sec. 10.4.2 to 10.4.4, Tables 71, 72 |
| hep-ph/0212403 | most of the text, Secs. II to IV |
| 0807.4943, 2211.03325, astro-ph/0209409, 0801.1994 | passages above |
| 1301.1738 | Table I, end of Sec. II, Eqs. 4.1 to 4.3 |
| 2007.03319, 2303.08741 | result lines and abstract |
| 1406.7394, 2105.12095, 1506.04142, 2305.07045, 2211.03744 | abstract only (arXiv abs page) |

Not checked: 2508.07266, hep-ph/0201303, journal versions, kappa_q of caesium, any wider literature search.
