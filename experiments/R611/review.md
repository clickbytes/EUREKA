# R611 review (2026-12-27)

Hostile review by a worker that did not write R611. Scratch scripts: `/tmp/claude-1000/s/664407720896/scratchpad/review-b/` (temporary). No file other than this one was edited. No network run, no fit.

The product formula and the transcription are right, and the upper value 1.70 km/s/Mpc (34 %) follows from the central-response table. The wording around it claims more than that table supports.

## MUST

**M1. "Every scanned case has a ceiling" (verdict 1) is false once the lattice response error is included.** d_max is taken from the central-response table only. R507 also scanned a ±1 sigma grid in K_D and K_as. In `R507/results.json`, LBT helium, joint, any input, KSW reaches **+1.20 %, the scan edge**, with both PRIMAT and NACRE II (Weinberg: +0.76, +0.74). This is already so at fixed baryon density, and R509 reports that moving the density only widens edges. For these cases there is no ceiling, fail condition 3 cannot be evaluated, and "34 % at most" is not shown. The note's Limits do not say that the response error is left out, and "95 %" in verdict 1 reads as if it were in. Say "at the central lattice response" and report the KSW ±1 sigma cases as unbounded.

**M2. The lower end "5 %" (0.36 %, slope 1.0) is not a supported ceiling share.**
- 0.36 to 0.43 % are the "all inputs" entries, i.e. the shift that passes at every one of four neutron-proton inputs at once. The input is one unknown value, so the allowed set for an upper limit is the union ("any input": 0.68 to 1.00 %). The intersection understates the ceiling.
- No published flat fit gives a slope below 1.53, and no curved one below 1.40.
- At 0.68 to 1.00 % and slopes 1.5 to 2.48 the LBT shares are about 14 to 34 %. Keeping the intersection but using published slopes gives 7 % at the bottom. A ceiling over unknowns is one number: at most about a third (central response).

**M3. Slope (ii) = 1 is not derived from the stated premises (SLOPES.md verdict 2, step 8 and caveat).** Step 8 holds Omega_m and h r_d fixed. With both fixed, omega_m = Omega_m h^2 ∝ h^2, so r_d must be solved together with h. My quadrature gives **d ln h / d ln m_e = 1.50** (1.30 if omega_b is held fixed), not 1. The value 1 needs omega_m ∝ m_e, and then Omega_m ∝ m_e^-1, which contradicts "with Omega_m fixed". The caveat notes the r_d slope of -1.25 but does not carry it into h. "1" can be kept only as "CMB densities ∝ m_e and h r_d fixed, ignoring the BAO constraint on Omega_m". The check "published slopes lie between the two derived directions" depends on the choice: with 1.50, the rows at 1.40 and 1.48 fall below it.

**M4. Verdict 5: "a frozen 1 % fails at the central lattice response (R507)" is superseded.** R509, and R507's own "After review" section, show that with the baryon density following the electron mass one cell **passes**: KSW, c = 0, C = 0.92, input 1.71 MeV, NACRE II, PDG helium, s f = 0.96 (pulls -1.78, +1.78). R611 uses the moving-density column elsewhere. So "the recombination shift then stays below 0.96 %" does not follow for PDG helium. It holds as stated only for LBT helium. No frozen shift above 1 % was run for the quadratic field, so "fails at 1 %, therefore below" also assumes monotonicity.

**M5. "With H0DN (73.50 ± 0.81) every share falls by about a tenth of itself" is wrong.** Gap 5.33 against 5.00: shares are multiplied by 0.938, a fall of about **6 %** (34.1 % becomes 32.0 %).

## SHOULD

1. **0.96 is not an upper limit on f.** See Holds. Write "f ≤ 1 for C > 0; 0.58 to 0.96 at the least C of the four frozen-1 % cases, window masses". State that C > 0 is a premise (for C < 0 the field grows).
2. **The "frozen" definition does not fit the quadratic field.** "Present, unchanged, from the first minutes to recombination" is not so: electron-positron annihilation lowers u by a large factor during nucleosynthesis (u/u_after = 1.6 to 4.6 at C = 0.92 to 1.16; the field crosses zero for C of a few). R507/R509 ran u(T), and "frozen" there means the value after annihilation. The sentence "cannot grow between nucleosynthesis and recombination" is true for the C values used (u during BBN is at least 1.6 times the later value) but not pointwise in general: for C of about 3 and above, u(T) vanishes at some temperatures.
3. **The share depends strongly on the local value.** It is quoted against SH0ES only. ACT also compares with CCHP 70.39 ± 1.94 (listed in SLOPES.md): gap 2.22, and 1.70 km/s/Mpc would be 77 % of it. "Small part" must be read as "of the SH0ES / H0DN gap".
4. **Helium choice.** EMPRESS was not evaluated (R507). A low helium value favours a positive shift and would raise d_max. Add this to Limits.
5. **d_max is not a joint 95 % limit.** It is a per-observable 1.96 cut on each of helium and D/H. Say so where "95 %, joint" appears. The |a_s| exponent moves the KSW upper edge to 1.01.
6. **The largest slope 2.48 rests on a † row** (baseline from another paper, DESI DR1). Without † rows the largest DESI flat slope is 1.98. This is generous for an upper end, so say it. The "largest published" slope overall is 2.71 (SDSS), giving 37 % at 1.00 %.
7. **The |delta| < 0.5 % cut is not in the plan.** The excluded rows give ratios far from the others (one large and positive, one negative). State that the cut was chosen after the plan and that fail condition 2 is judged with it.
8. "Flat and curved ratios differ by at most 1.84" leaves out the one same-background row: 2.71/1.40 = 1.94. Still below 3.
9. "The width column estimates it at 1.3 to 2.5": the curved widths go down to 0.89.

## Holds

- **Transcription.** All 32 numbers in EDGES match R509's "Constant shift" table, moving density and brackets. The three edge cells are (W, NACRE II, PDG, any), (KSW, PRIMAT, PDG, any), (KSW, NACRE II, PDG, any). The moving-density column gives the larger edges, so it is the conservative one for a ceiling. (W, NACRE II, PDG, any) has a ceiling at fixed density (1.02) and none with moving density.
- **Slope (i).** My own Gauss-Legendre quadrature: **3.183**. Against 3.23 (2007.03381 eq. 8, re-opened): pass. r_d slope: -1.000 (densities ∝ m_e), -1.249 (omega_m ∝ m_e^2).
- **Published rows re-opened** (arXiv PDFs, text extraction). Shift, H0 and data labels match, and my recomputed slopes match:

| Row | delta, H0 | baseline | slope |
|---|---|---|---|
| ACT eq. 19, P-ACT-LB (DR1); base 2503.14452 eq. 40 | 0.96 ± 0.60, 69.8 ± 1.1 | 68.22 ± 0.36 | 2.40 |
| ACT eq. 20, curved | 2.2 ± 1.6, 71.0 ± 1.7 | same | 1.84 |
| SPT tables VIII / VI, SPT+DESI, curved | 1.5 ± 1.1, 70.1 ± 1.2 | 68.21 ± 0.31 | 1.84 |
| SPT, CMB-SPA+DESI, curved | 1.9 ± 1.0, 70.8 ± 1.1 | 68.10 ± 0.24 | 2.07 |
| 2508.09025 table II, ACT+LB2S | 1.74 ± 0.65, 70.50 ± 0.86 | 68.36 ± 0.29 | 1.79 |
| same, P-ACT+LB2S | 0.78 ± 0.47, 69.41 ± 0.68 | 68.35 ± 0.27 | 1.98 |
| 2510.21931 table III, three CMB-A rows | 1.07 / 0.63 / 1.16 | 68.30 / 67.63 / 68.39 | 1.80 / 2.29 / 1.83 |
| 2407.16845 table 1, P18+DESI flat / curved | 1.21, 70.03 / 2.52, 70.94 | 67.97 † | 2.48 / 1.72 |

  Baseline 68.17 ± 0.28 is in 2503.14738 table V, DESI+CMB (CamSpec), as stated. The rows use baselines from their own data sets; the product uses 68.17, which is harmless at this precision. SH0ES 73.17 ± 0.86 appears in both ACT and SPT.
- **f.** R509's 0.58 to 0.96 comes from R496 (`check.py`, function `history`; used in its review, SHOULD 3). Running it over more C and mass: at C_min the corners are 0.962 (c = 0, C = 0.92, 7.4e-30 eV) and 0.584 (c = 2/7, C = 0.92, 5.08e-29). Smaller C or lower mass gives larger f: 0.985 (C = 0.25), 0.998 (C = 0.02, 3.9e-30). **f never exceeded 1** for C from 0.02 to 40. So verdict 5's direction survives. The bound is f ≤ 1: with matter and bare mass-squared positive and slowly falling the amplitude cannot grow. Across annihilation I checked numerically (C up to 300): u never exceeds its starting value. At f = 1 the 1 % figure is 1.70 km/s/Mpc, not 1.63.
- **Product as an upper estimate.** The arithmetic is right (0.25, 0.88, 1.70 km/s/Mpc).
  - A ratio of means through the zero-shift baseline is, for a Gaussian posterior, the conditional-mean slope if the baseline equals H0 given delta = 0. That is only approximately so, but it is an acceptable estimate under a cap.
  - Correlated changes at recombination (my order-of-magnitude estimate, not computed): proton mass +0.05 % per 1 % of v, absorbed by the free omega_b; Y_p lower by about 0.007 at 1 % (R507 slope), about 1 % more free electrons per baryon, of order 0.1 to 0.2 km/s/Mpc at most. Neither changes the conclusion compared with 1.7.
  - The 95 % edge with the largest DESI slope is a generous pairing at central response. It is not a 95 % limit on H0.
  - 73.17 is a fair named comparison. H0DN gives smaller shares. CCHP does not (SHOULD 3).

### Verdict sentences

1. **Does not hold as written** (M1, M2). Suggested: "With LBT helium and the central lattice response, the largest allowed constant shift over the two power countings, two rate sets and four inputs is 1.00 % (per-observable 95 % cuts). With the largest DESI slope it raises H0 by at most 1.7 km/s/Mpc, about a third of the SH0ES gap (about a quarter at the median slope). Within ±1 sigma of the lattice response the KSW cases reach the scan edge and have no ceiling."
2. **Holds with a change of wording:** "... taking whichever of the four inputs allows most, three of sixteen table entries reach the scan edge at 1.20 %. Their limit lies at or beyond it, where the share is already 16 % to 41 %; how much larger it can be is not known."
3. **Holds with a change of wording.** It says it is not an exclusion. Write "largest published slope with DESI" (with 2.71 the figure is 2.65 %), and open with "No shift inside the scan reaches the whole gap".
4. **Does not hold as written** (M1): "At the central response the third fail condition is not met for LBT helium (34 %). It cannot be evaluated for the three PDG entries, or for KSW within ±1 sigma of the response. 'A small part' is shown only for LBT helium at central response."
5. **Does not hold as written** (M4, SHOULD 1): "With LBT helium a frozen 1 % of the quadratic field fails at the central response; with PDG helium one threshold case passes (R509). f is at most 1 (0.58 to 0.96 in the cases run), so below a frozen 1 % the recombination shift is below 1 % and H0 rises by less than 1.7 km/s/Mpc." The 0.5 % figures (4 to 16 %) recompute.

## Fail conditions

1. Control slope off by more than 20 %: **not met** (3.183 against 3.23, recomputed).
2. Published slopes differ by more than a factor three: **not met** (1.94 including the same-background row), given the unplanned |delta| ≥ 0.5 % cut.
3. Upper end reaches half the gap: **not met at central response** (34 %; 41 % at the scan edge; half needs about 1.46 % at slope 2.48). **Not evaluable** for the edge cases, including LBT KSW within ±1 sigma, which the note does not report.

## Not checked

- The R507/R509 network, response coefficients, R506, R609, R610 (R610's quoted numbers were only compared with its note).
- Rows from 1912.03986, 2607.13283, 2612.25042; the DESI DR1 baseline 2404.03002 and Planck 1807.06209; H0DN 73.50 ± 0.81.
- The curvature values -0.139 / -0.107 and the Omega_m slope -5.37.
- Whether the application is already in print.
- Whole papers: only the passages and tables found by text search. Opened: arXiv PDFs 2503.14738, 2503.14454, 2503.14452, 2506.20707, 2508.09025, 2510.21931, 2007.03381, 2407.16845.
