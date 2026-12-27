# R614 review (2026-12-27)

One AI referee, not a physicist.

## MUST

1. **E8's -4.15 is not a number of standard errors and is counted as one.** It divides the 108 degrees from 212 to 320 by the local upper 1 sigma error (26). The source the row uses puts the 3 sigma range at 124 to 364 degrees, so the edge at 320 is **inside 3 sigma**. SEED says the profiles are not Gaussian and reports "[320, 355] outside 1 sigma, inside 3 sigma; [5, 40] outside 3 sigma". The note's "non-Gaussian" tag does not repair its use in verdict 2 and 3, in the "furthest" histogram (beyond 3) and in "six largest". The row should read: "window edge 320 deg, 108 deg from best fit; outside 1 sigma, inside 3 sigma (profile); a Gaussian ratio would be 4.15 and does not apply".
   - Corrected "furthest" count: 4 within 1; 3 between 1 and 2; 1 between 2 and 3; 1 (delta) between 1 and 3, not resolved; **2 beyond 3** (E2, AVED DR2). If E7 (-1.80) stood for delta instead: 4, 4, 1, 2.
   - The "first-sealed" count (5, 3, 3, 0) is unchanged.

## SHOULD

1. **E2 as a "furthest" row.** SEED says E1 and E2 are one test and that 4.5 is on the alpha_s error alone, with the full budget giving E1's value (2.12). So -4.44 is the top test with the prediction error left out. The note says this under "Flagged rows", but verdict 3 lists E2 first without it. With this and MUST 1, only AVED DR2 (3.30) and the E10 critical variant (+4.03, no prediction error, "about 171.3 to 171.4") are beyond 3 on their face. E10 critical is the same critical-mass condition as E1.
2. **E1: 2.12 is the fairer number for the Monte Carlo mass.** 2.85 includes the prediction budget 0.48 GeV (matching 0.11, alpha_s 0.36, M_h 0.05, non-perturbative 0.3) and the experimental 0.29. 2.12 adds 0.5 GeV because a Monte Carlo mass is not the pole mass that is predicted; PDG says that uncertainty is hard to quantify. Leaving it out compares unlike quantities. The value 0.5 is SEED's own choice (iteration 140). The cross-section pole mass (1.68) needs no such term. No bin of the first-sealed histogram changes with 2.12.
3. **Lead convention.** The verdict leads with "first-sealed", the less unflattering of the two ("furthest" is the harsher). PLAN fixed no representative rule, so say that it was chosen after seeing the pulls, or give both in one sentence. Within "first-sealed" the harsher measurement was taken for the top (MC) and n_s (P-ACT-LB); say so.
4. **Grouping rule is not uniform.** "A test is one measured quantity" does not describe group T, which merges top pole mass, alpha_s, Higgs mass and MS-bar mass by shared premise. Group N merges different premises by shared measurement. State both rules. "11 independent tests" also ignores correlations (theta23 with delta), which the note's last limit only partly covers.
5. **E10 n_s.** SEED iteration 154 says of its own 1.26: the reading to believe is that of E9. The row quotes "consistent" without this.
6. **Flag list.** E9 against P-ACT-LB: the stated N = 55 value 3.14 differs from 2.15 by 0.99. It is explained under "Flagged rows" but verdict 4 names only two flagged rows.
7. **NuFIT 6.1 rests on an unverified download.** The 6.1 values, "superseded" and IC19 delta 207 depend on that file alone (nu-fit.org failed certificate checks for me too, and I did not bypass it). Mark them unverified. No pull uses them. The tau value equals SEED's quote, so E3 does not depend on the file.

## Holds

- **Rows re-opened** at SEED 04680c8: E1, E2, E3, E5 (both), E8, E9, E10, E11, E12, E14, the E6/E7 NuFIT table (iteration 161), JUNO and DESI in iteration 151. AVED d0c3abf: PLAN values, C-0043, C-0053, addendum b. time-matters ffb6df4: D3-009 values. tm-paradox: the OPERA table. Predicted values, errors and quoted measurements match on these.
- **Status words** match SEED's text for E1, E3, E5, E8, E9, E10, E11, E12, E14 and AVED's "computed". E2's "alive (with E1)" is an inference from "the two fall together".
- **Pulls recomputed:** E1 2.853 (2.130 with 0.5 GeV); E10 critical 4.03; E8 ratios 4.15 (to 320) and 4.20 (to 40). `check.py` was run: PASS, SHA-256 matches RUN-001. Both histograms recounted from its representatives: (5, 3, 3, 0) and (4, 3, 1, 3) as coded; see MUST 1.
- **PDG 2026**, downloaded with certificate checking on: direct top mass 172.60 +- 0.27 GeV (scale factor 1.5); pole mass from cross-section 172.1 +- 0.6 GeV; alpha_s 0.1180 +- 0.0009. These give E1 2.96 and 1.47, and E10 critical 4.44.
- **No verdict sentence** says or implies a prediction is confirmed, refuted or in trouble. "Came true", "strained" and "disfavoured" are SEED's words.
- **Fail condition:** applied as planned. E1 and E9 Planck are flagged, nothing in a sibling repository is corrected.

## Not checked

- NuFIT 6.0 and 6.1 at source; Planck 2018; JUNO; DESI; the ACT papers (AVED DR2, Table 5 and the running); Higgs and tau listings; clock and OPERA papers.
- Every file:line citation individually; E4, E6/E7 sum of masses, E13, E15 and the no-pull table beyond the text seen.
- The text-search claims that no other sealed number exists.
