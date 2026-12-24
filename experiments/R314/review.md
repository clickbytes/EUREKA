# R314 review

2026-12-24. Independent reviewer. [Plan](PLAN.md) · [notes](NOTES.md) · [sources](sources.md) · [check](check.py). `check.py` run: PASS.

The cards in D4, D5, D6 and D9 were read and the wanted kind of measurement was fixed before the notes were opened. This was done in my head and not saved.

| Card | What would touch an observable of this card |
|---|---|
| D4-01 | p against n and T (virial or dielectric gas thermometry against an independent k) |
| D4-02 | level populations against an independently known T |
| D4-03 | total radiated power or energy density against T (the coefficient π²/15, the T⁴ law) |
| D4-04 | W/Q_h of an engine |
| D4-05 | absolute entropy or vapour pressure against h |
| D5-01 | level energies or H/D line ratio |
| D5-02 | size of hydrogen |
| D5-03 | hydrogen 2P splitting against the gross energy |
| D6-02 | m_π and f_π against quark masses |
| D6-03 | B_d against a prediction, or its change |
| D6-04 | τ_μ against an independent G_F |
| D6-05 | (m_n − m_p) computed against measured |
| D9-01 | ρ against cell volume and atomic mass |
| D9-02 | sound speed or acoustic frequency ratio |
| D9-03 | K_J, R_K against 2e/h, h/e² |
| D9-04 | a modulus, or cavity against an electronic clock |
| D9-05 | gap isotope exponent or 2Δ/kT_c |

## Sources reopened

| Source | Result |
|---|---|
| arXiv:1112.3748 text | z = 1.003 ± 0.004 ± 0.005: confirmed |
| Jentschura 2011 PDF | 670 999 566.90(66)(60) kHz and 670 994 334 605(15) Hz: confirmed |
| arXiv:astro-ph/0310892 text | δQ/Q = −0.019 ± 0.005: confirmed |
| arXiv:1406.4088 text | 1.51(16)(23), QCD 2.52(17)(24), QED −1.00(07)(14): confirmed |
| arXiv:1203.5425 text | ε_K, ε_J (both sets), h(Si) and h discrepancy handling, H fine-structure rows: confirmed |
| arXiv:1507.07956 | k = 1.38064852(79)·10⁻²³ confirmed |
| arXiv:1612.01467 text | 1.4·10⁻²⁰ /s is a 2σ upper limit on Si cavity against H maser: confirmed |
| NIST SP958, Coblentz article (nvlpubs.nist.gov/nistpubs/sp958-lide/007-009.pdf) | Quinn and Martin measured σ "to within 0.02 %": opened by the reviewer |
| Not reopened | Qu 2017, Murphy 2001, FIRAS, Campbell 2021, Kennedy 2020 numbers |

## Findings

**ERROR 1, D4-01.** Johnson noise thermometry determines k by assuming the Nyquist law. No p, n or p/(nkT) is measured. The CODATA 2014 value rests mainly on acoustic gas thermometry (sound speed), not on p = nkT (standard result, weighting not opened; the note says "gas thermometry" too loosely). Fix: verdict "no match". Keep the k agreement as context. A dielectric-constant gas thermometry k against the noise value would be a real match (Gaiser et al. 2017, Metrologia 54, 280; located by search, value not opened).

**ERROR 2, D4-03.** FIRAS measures the sky against an on-board blackbody, with T taken from the fit. It shows that the sky is thermal. It does not measure π²/15 or T⁴. A direct measurement exists. Fix: replace the row by "total radiation of a blackbody against temperature: σ measured with a cryogenic radiometer agrees with the calculated value within 0.02 % (Quinn and Martin 1985, via NIST SP958, p. on Coblentz; opened by the reviewer) | imported law only". The value 5.66967(76)·10⁻⁸ W m⁻² K⁻⁴, 13 parts in 10⁵ from the calculated one, over about 233 to 373 K, was seen only in a search summary of the abstract. Quote it only after opening it. Keep FIRAS as context.

**ERROR 3, D5-03.** The Si IV analysis assumes the α² doublet law and reads α from it. It bounds a held-fixed quantity and cannot test the card's ratio. This is the case R312 and R313 rejected. A direct hydrogen comparison is in the already opened arXiv:1203.5425. Fix: replace by

- measured: ν(2S1/2−2P3/2) = 9 911 200(12) kHz (Hagley and Pipkin 1994) plus ν(2P1/2−2S1/2) = 1 057 845.0(9.0) kHz (Lundeen and Pipkin 1986), so ν(2P3/2−2P1/2) = 10 969 045(15) kHz (sum and quadrature by the reviewer);
- theory: 10 969 041.571(41) kHz (eq. 87);
- difference 3(15) kHz, 1.4 ppm, 1σ. Verdict "imported law only".

Say that the card's α⁴m_r/32 is the leading term only. It is about 0.23 % low, mainly from the electron anomaly (reviewer's estimate). Also say the two inputs are part of the CODATA adjustment. Si IV stays as context for α fixed.

**ERROR 4, D6-03.** δQ/Q is a free parameter of a nucleosynthesis fit that assumes standard physics otherwise. It is not B_d/m_p measured against anything, and the card predicts no number (kd is an input). Same case as Ġ/G and N_ν in R313. Fix: verdict "no match"; keep the number as context with the lithium caveat.

**ERROR 5, D9-02.** The card predicts no number (s unknown). Campbell et al. use the scaling to bound a dark-matter field. That is only a bound on something else. Fix: verdict "no match"; keep the text as context. Delete "weak".

**GAP 6, D9-01.** Accept, but the row must not end at a failed check. Add: "The disagreement is between two routes to h and was not traced to the cell relation. CODATA 2014 and later report agreement (standard result, source not opened)." In the table write "3.8σ in 2010, later reported resolved (not opened)".

**WORDING 7, D5-01.** Write: "The gap is closed by fitting the radius difference, so it is not an independent check below 7.8·10⁻⁶." Table says 606(15), the opened source says 605(15); say "606(15) (Parthey); 605(15) in the opened source".

**WORDING 8, D9-04.** For the maser drift write "2σ upper limit" and "cavity against H maser, after maser correction". The paper's own cavity-only bound is 2.8·10⁻²⁰ /s and assumes an LPI limit; do not mix the two.

**OK.** Maser conversion: 1.4·10⁻²⁰ /s × 3.156·10⁷ s = 4.4·10⁻¹³ per year; divided by 0.952 it is 4.6·10⁻¹³. The ratio to 8.4·10⁻¹⁷ (bridges.md) is about 5500. The premises (α fixed, nuclear g response dropped) are stated. It is rightly not counted.

**OK.** D4-05, D6-05 (lattice inputs are not n − p, so a real comparison; QCD and QED are both imported), D9-03. The "no match" rows D4-02, D4-04, D5-02, D6-02, D6-04, D9-04, D9-05.

**GAP 9, check.py.** After the fixes set the counts to 7 "imported law only" and 10 "no match", and add `assert abs(9911200 + 1057845.0 - 10969041.571) < (12**2 + 9**2)**0.5`. Update NOTES (F01 to F04, table, observations on the weakest entry), sources.md and RUN-001.md.

## Verdict for pass 3

| Card | Decision |
|---|---|
| D4-01 | reject (no match) |
| D4-02 | reject (no match) |
| D4-03 | accept after fix 2 (Quinn and Martin, not FIRAS) |
| D4-04 | reject (no match) |
| D4-05 | accept |
| D5-01 | accept (wording 7) |
| D5-02 | reject (no match) |
| D5-03 | accept after fix 3 (hydrogen, not Si IV) |
| D6-02 | reject (no match) |
| D6-03 | reject |
| D6-04 | reject (no match) |
| D6-05 | accept |
| D9-01 | accept after fix 6 |
| D9-02 | reject |
| D9-03 | accept |
| D9-04 | reject (no match) |
| D9-05 | reject (no match) |

Accepted: **D4-03, D4-05, D5-01, D5-03, D6-05, D9-01, D9-03**, all "imported law only", with fixes 2, 3 and 6. No card has a "test". None of these supports STO over ordinary physics.
