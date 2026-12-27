# R614: score sheet of the sealed numbers in the sibling labs

E-570, 2026-12-27. The sibling numbers are inputs, not evidence of this lab.

## Verdict

1. With one test per measured quantity, represented by the first-sealed row, there are 11 numeric tests: 5 within 1 standard error, 3 between 1 and 2, 3 between 2 and 3, none beyond 3.
2. If each quantity is represented by its furthest primary row, the counts are 4, 3, 1 and 3, so the number beyond 3 depends on the choice of representative.
3. The furthest rows are E2 (-4.44), the E8 delta window (-4.15, non-Gaussian profile), the E10 critical top mass (+4.03), the AVED Einstein-scale n_s against P-ACT-LB with DESI DR2 (+3.30) and against P-ACT-LB (+2.90).
4. One point row differs from its stated pull by more than 0.2 for a reason of error budget (E1: 2.85 here, 2.12 stated, the lab adds a 0.5 GeV mass-definition term), and one by the range rule (E9 against Planck: inside here, -0.42 stated for N = 60).
5. PDG 2026 lists a newer top mass than SEED quotes (172.60 +- 0.27 direct, 172.1 +- 0.6 pole from cross-section), which moves E1 to 2.96 and 1.47.

## Conventions

Pull = (measured - predicted)/sqrt(err_pred^2 + err_meas^2). A range: distance from the nearest edge in measurement errors, "inside" = 0. No prediction error given: measurement error alone (E2, E3, E6, E7, E10 n_s, D3). Asymmetric measurement error: the side toward the prediction. Flags compare magnitudes; SEED uses the opposite sign in several places (theta12, delta, E7 theta23).

Commits: SEED 04680c8, dessert ca4f395, AVED d0c3abf, time-matters ffb6df4, tm-paradox (time-matters-paradox-studies) 97ea813, mass-confusion 81f9c6d.

Files: P = SEED/docs/predictions.md; I146, I150, I151, I154, I161 = SEED/docs/iterations/iter-NNN-report.md (I161p = iter-161.md); C43, C53 = AVED/claims/C-0043.md, C-0053.md; Ab = AVED/sealed/ADDENDUM-2026-12-b.md; d3 = time-matters/registry/d3.toml; Op = time-matters-paradox-studies/analysis/opera_lvd_table.md.

## Score sheet

Group letters are defined below. All SEED rows are at 04680c8, AVED at d0c3abf.

| repo, id | predicted (as written) | measured by | measured as quoted (file:line) | pull | stated | status word | group |
|---|---|---|---|---|---|---|---|
| SEED E1 | 170.97 ± 0.48 GeV | top mass | 172.57 ± 0.29 MC (P:9) | +2.85 | T 2.12 (I146:21) | alive | T |
| SEED E1 | same | pole, cross-section | 172.4 ± 0.7 (P:9) | +1.68 | 1.68 | alive | T |
| SEED E2 | α_s 0.1220 (at 172.57) | α_s world average | 0.1180 ± 0.0009 (P:10) | -4.44 | 4.5 | alive (with E1) | T |
| SEED E2 | α_s 0.1216 (at 172.4) | same | same (P:10) | -4.00 | 4.0 | alive | T |
| SEED E3 | m_τ = 1776.969 MeV | τ mass | 1776.93 ± 0.09 (P:11) | -0.43 | -0.43 | survives | M |
| SEED E4 | none | - | - | - | - | empty row | - |
| SEED E5 | 126.3 + ... ± 2.2; 126.5 at m_t 171.3 | Higgs mass | 125.20 ± 0.11 (P:28, I150:6) | -0.59 | 0.59 | came true | T |
| SEED E5 today | 128.54 ± 1.59 | Higgs mass | 125.20 ± 0.11 (I150:11) | -2.10 | T 2.10 | alive; stands with E1 | T |
| SEED E14 | m_t(m_t) 161.44 ± 0.29 GeV | MS-bar mass | 163.3 ± 2.7 (P:37) | +0.68 | 0.7 | not measured at this precision | T |
| SEED E10 critical | top pole about 171.3 to 171.4 GeV | top mass | 172.57 ± 0.29 (P:9) | +4.03 | none | no status stated for the variant | T |
| SEED E9 | n_s 0.960 to 0.967 | Planck 2018 | 0.9649 ± 0.0042 (I154:7) | inside | -0.42 (N=60) | came true | N1 |
| SEED E9 | same | P-ACT-LB | 0.9743 ± 0.0034 (I154:7) | +2.15 | +2.25 (N=60), +3.14 (N=55) | strained (N=60), disfavoured (N=55) | N1 |
| SEED E10 | n_s = 0.97 | Planck 2018 | 0.9649 ± 0.0042 (I154:9) | -1.21 | -1.21 | consistent | N1 |
| SEED E10 | same | P-ACT-LB | 0.9743 ± 0.0034 (I154:9) | +1.26 | +1.26 | consistent | N1 |
| SEED E11 | up to about three times the matter density | Ω_Λ/Ω_m | 2.17, no error quoted (I154:10) | inside | none | came true | L |
| SEED E12 | n_s 0.962 to 0.966 | Planck 2018 | 0.9649 ± 0.0042 (P:44) | inside | "within 1σ" | open | N2 |
| SEED E12 | same | P-ACT-LB | 0.9743 ± 0.0034 (P:44) | +2.44 | +2.4 to +3.6 | strained | N2 |
| SEED E12 | running -7 to -6 × 10⁻⁴ | ACT DR6 | 0.0062 ± 0.0052, quoted by AVED, not SEED (Ab:25) | +1.31 | none | open | R |
| SEED E6 | sin²θ12 = 0.304 | JUNO | 0.3092 ± 0.0087 (I151:9) | +0.60 | -0.6 | consistent; no row killed | Q12 |
| SEED E7 | sin²θ12 = 0.306 | JUNO | same (I151:9) | +0.37 | -0.4 | consistent | Q12 |
| SEED E6 | δ = 1.529 π | NuFIT 6.0 IC24 IO | 274 -25 +22 (I161p:26) | -0.06 | +0.05 | no row killed | Dcp |
| SEED E6 alt | same | NuFIT 6.0 IC19 IO | 285 -28 +25 (I161p:26) | +0.35 | -0.35 | same | Dcp |
| SEED E6 | sin²θ23 = 0.577 | IC24 IO | 0.550 -0.015 +0.012 (I161p:25) | -2.25 | +2.25 | high; inside 3σ | Q23 |
| SEED E6 alt | same | IC19 IO | 0.562 -0.015 +0.012 (I161p:25) | -1.25 | +1.25 | same | Q23 |
| SEED E7 | δ = 1.438 π | IC24 NO | 212 -41 +26 (I161p:26) | -1.80 | +1.8 | inside 3σ | Dcp |
| SEED E7 alt | same | IC19 NO | 177 -20 +19 (I161p:26) | -4.31 (Gaussian) | "outside 1σ, inside 3σ" | inside 3σ | Dcp |
| SEED E7 | sin²θ23 = 0.459 | IC24 NO | 0.470 -0.013 +0.017 (I161p:25) | +0.85 | -0.85 | inside | Q23 |
| SEED E7 alt | same | IC19 NO | 0.561 -0.015 +0.012 (I161p:25) | +6.80 (Gaussian) | other-octant minimum, "inside 3σ" | inside 3σ | Q23 |
| SEED E8 | δ in [5°, 40°] or [320°, 355°] | IC24 NO | 212 -41 +26 (I161p:26) | -4.15 (to 320°; Gaussian) | [320, 355] outside 1σ, inside 3σ; [5, 40] outside 3σ | has lost ground | Dcp |
| AVED Einstein end | n_s 0.9644 to 0.9653 | Planck 2018 | 0.9649 ± 0.0042 (PLAN.md:8 in analysis/v06) | inside | 0.0 to 0.1 (C43:18) | computed (sealed) | N3 |
| AVED Einstein end | same | P-ACT | 0.9709 ± 0.0038 (same) | +1.47 | 1.5 to 1.7 | computed | N3 |
| AVED Einstein end | same | P-ACT-LB | 0.974 ± 0.003 (same) | +2.90 | 2.9 to 3.2 | computed | N3 |
| AVED Einstein end | same | P-ACT-LB DESI DR2 | 0.9752 ± 0.003 (same) | +3.30 | 3.3 to 3.6 | computed | N3 |
| AVED Einstein end | same | CMB-SPA + DESI | 0.9726 ± 0.0028 (PLAN.md:10) | +2.61 | 2.6 to 2.9 | computed | N3 |
| AVED Jordan end | n_s 0.9702 to 0.9855 | Planck PR3 | 0.9649 ± 0.0044 (C53:18) | -1.20 | 1.19 | computed | N3 |
| AVED Jordan end | same | P-ACT-LB | 0.974 ± 0.003 (C53:18) | inside | 0.00 | computed | N3 |
| AVED wedge | n_s 0.9644 to 0.9855 | P-ACT-LB | 0.974 ± 0.003 | inside | none | computed (sealed) | N3 |
| AVED addendum b | alpha_run -0.00064 to -0.00037 | ACT DR6 | 0.0062 ± 0.0052 (Ab:25) | +1.26 | -1.26 to -1.32 | computed (sealed) | R |
| time-matters D3-008 | exponent differences 0 | H maser vs Cs | (2.2 ± 2.5 to 2.8)e-7 (d3:137) | +0.88 (with 2.5) | none | derived / reported | U1 |
| time-matters D3-008 | 0 | Yb ion, α(Φ) | (14 ± 11)e-9 (d3:137) | +1.27 | none | derived / reported | U2 |
| tm-paradox | H = 74.5 ns (errors 0.5, 0.3) | D, OPERA-LVD muons | 100 ns, errors 5, 16 (Op:8-11, 21) | +1.52 | none; residual 25.5 within 65.4 | Pass | O |

## Rows with no pull (bound or no measurement)

| id | prediction | bound or state as quoted |
|---|---|---|
| E6, E7 | Σm 0.0995, 0.0759 eV | < 0.064 eV (Λ constant), < 0.163 eV (evolving), 95 % (I151:10) |
| E8 | Σm 66 to 84 meV; m_ee 0.003 to 3 meV | same bounds |
| E15 (dessert/sealed/E15.md:7) | Σm 0.0589 (0.0587 to 0.0592) normal, 0.0996 inverted; m_ββ 1.5 to 3.7, 18 to 49 meV | < 0.064 eV 95 % ΛCDM; m_ββ < 28 to 122 meV; sealed |
| E6, E7 | m_ee 0.047, 0.010 eV | not compared |
| E9, E10, E12 | r 0.0033 to 0.0048; 0.0034; ≳ 0.004 | r < 0.036, 95 % |
| E13 | r about 1e-8 | same bound |
| AVED sealed | r 0.0040 to 0.0209 (Einstein), 0.0259 to 0.0345 (Jordan) | same bound |
| E12 | axion 50 to 200 μeV; ΔN_eff 0.03 | no measurement quoted |

mass-confusion/OPEN_QUESTIONS.md holds no sealed numerical prediction (it holds questions, one written expectation for Q-0004, and a quoted observed Λ). AVED's A2 top mass "about 170.9 GeV" repeats group T. dessert P7's D = +0.0105 (z 3.5) is a reading of the same top mass, not a sealed number. time-matters claims on step sizes and field strengths (D1-071, D1-097, D1-117 and related) are bounds on free parameters and are not scored; P14's 10.676 s has no measurement quoted. These claims were screened by text search, not read one by one.

## Duplicate groups

A test is one measured quantity. Rows behind one quantity are counted once.

| test | rows resting on it | first-sealed representative | furthest primary row |
|---|---|---|---|
| top mass and λ(M_Pl) = 0 | E1, E2, E5, E14, E10 critical (group T) | E1 2.85 | E2 4.44 |
| τ mass | E3 | 0.43 | 0.43 |
| Ω_Λ/Ω_m | E11 | 0 | 0 |
| n_s | E9, E10, E12, AVED (N1, N2, N3) | E9 ACT-LB 2.15 | AVED Einstein DR2 3.30 |
| running | E12, AVED b (R; AVED is built on SMASH) | E12 1.31 | E12 1.31 |
| θ12 | E6, E7 | E6 0.60 | 0.60 |
| θ23 | E6, E7 | E6 2.25 | 2.25 |
| δ_CP | E6, E7, E8 | E6 0.06 | E8 4.15 |
| clock-species difference, masers | D3-008 | 0.88 | 0.88 |
| clock-species difference, α | D3-008 | 1.27 | 1.27 |
| OPERA timing | tm-paradox | 1.52 | 1.52 |

E6, E7 and E8 are mutually different models, so their rows share a measurement but not a premise. N1, N2 and N3 are different models against one n_s.

## Primary-source checks (six largest)

| rows | opened | found | repository value current? |
|---|---|---|---|
| E2 | PDG 2026 QCD review PDF, pdg.lbl.gov/2026/reviews/rpp2026-rev-qcd.pdf, text extracted | α_s = 0.1180 ± 0.0009 | yes |
| E1, E10 critical | PDG 2026 t-quark listing PDF, rpp2026-list-t-quark.pdf, text extracted | direct 172.60 ± 0.27; pole from cross-section 172.1 ± 0.6 | no: 172.57 ± 0.29 and 172.4 ± 0.7 are older. E10 critical becomes +4.44 |
| E8 δ | NuFIT 6.1 table, nu-fit.org v61.tbl-parameters.pdf | IC24 NO δ = 212 -36 +26, 3σ 125 to 365; IO 274 -25 +22; NO θ23 0.470 -0.014 +0.017; θ12 0.3088 ± 0.0067 | superseded (6.0 quoted); the -4.15 is unchanged. IC19 NO δ is 207 -20 +23 (6.0: 177) |
| AVED DR2 | arXiv:2503.14452v2 PDF, Table 5 | P-ACT-LB2 n_s = 0.9752 ± 0.0030 | yes |
| AVED P-ACT-LB | same | P-ACT-LB 0.9743 ± 0.0034; text rounds to 0.974 ± 0.003 | rounded; with the table value the pull is 2.65. AVED C-0053 records 0.9743 ± 0.0034 as not found in the papers; Table 5 holds it |

Also opened: PDG 2026 τ listing (1776.93 ± 0.09, unchanged); arXiv:2503.14454v2 (running 0.0062 ± 0.0052 for P-ACT-LB, seen through a fetch summary).

## Flagged rows

- E1 (MC): 2.85 against stated T 2.12. The lab's T adds 0.5 GeV in quadrature for the Monte Carlo to pole relation.
- E9 (Planck): inside the sealed range; the stated -0.42 is for the point N = 60, which this script reproduces. Against P-ACT-LB the stated N = 55 value +3.14 is also a point inside the range; the edge value is +2.15.
- Without a single stated number, so not flagged by the 0.2 rule: E7 IC19 (Gaussian 6.80 and -4.31 against "inside 3σ") and E8 δ (Gaussian -4.15 against "inside 3σ" for [320°, 355°]). The NuFIT profiles are not Gaussian, so these three distances do not convert to probabilities.
- E2: agrees with the stated 4.5 and 4.0 on the α_s error alone; the lab's full-budget figure for the same test is T 2.12.

## Next measurements

No date for a deciding measurement of the top mass, n_s or δ was found by text search of SEED/docs, AVED (sealed, claims, questions) and dessert/studies, and none was recorded from the primary sources opened. None is given here.

## Limits

- Not read at the primary source: Planck 2018, JUNO (search snippet only), DESI, BICEP/Keck, Higgs mass, Alekhin et al., OPERA and LVD, the clock comparisons.
- The τ and NuFIT PDFs were downloaded with certificate verification switched off (curl -k).
- E11's measured ratio has no quoted error; it lies inside the range.
- Several rows are retrospective: E3 (post hoc), OPERA (the lab says retrospective), D3-008 (registered, not sealed, same as general relativity), E11 and E9 (recorded after the measurement).
- A pull says nothing about how a prediction was derived, and correlations between data sets are ignored.

## After review (2026-12-27)

Added by the coordinator. [Review](review.md): one required change. This section is in force where it differs from the text above. check.py is unchanged; its histogram "furthest" still codes the E8 row as a ratio and is superseded by the count below.

- **SEED E8 is not a number of standard errors.** The value −4.15 divides 108 degrees by a local one-sigma error. The measured profile is not Gaussian. The row reads: window edge at 320 degrees, 108 degrees from the best fit; outside 1 sigma and inside 3 sigma, as SEED itself says; the other window, 5 to 40 degrees, is outside 3 sigma. A ratio of 4.15 does not apply.
- **Counts over 11 measured quantities.** By the first-sealed row: 5 within 1 standard error, 3 between 1 and 2, 3 between 2 and 3, none beyond 3. By the furthest row: 4, 3, 1, **2 beyond 3**, and one (the phase of E8) between 1 and 3 and not resolved. The plan fixed neither convention; both were chosen after the pulls were seen. The second is the harsher.
- **What "beyond 3" contains.** SEED E2 (the strong coupling, −4.44) is the same test as E1 with the prediction error left out; with the full budget it is E1. The E10 critical top mass (+4.03, +4.44 with the 2026 listing) has no prediction error and is the same condition as E1. The one row beyond 3 that stands by itself is AVED's spectral index against the combination with DESI DR2 (+3.30).
- **SEED E1.** 2.12, the lab's own number, is the fairer one for the Monte Carlo mass: it adds 0.5 GeV because a Monte Carlo mass is not the pole mass that is predicted. 2.85 leaves that out. Against the pole mass from the cross-section no such term is needed (1.68).
- **Current listing (Particle Data Group 2026, opened by the referee):** direct top mass 172.60 ± 0.27 GeV, pole mass from the cross-section 172.1 ± 0.6 GeV, strong coupling 0.1180 ± 0.0009. With these E1 reads 2.96 against the direct value without the 0.5 GeV term and 1.47 against the pole mass.
- The grouping uses two rules, not one: rows are merged when they share a measurement, and the top-mass group is merged because its rows share a premise. Correlations between groups are ignored.
- The NuFIT 6.1 values rest on one download made with certificate checking off. They are unverified. No pull uses them.
- SEED says of its own E10 spectral index that the reading to believe is that of E9; the row's word "consistent" should be read with that.
