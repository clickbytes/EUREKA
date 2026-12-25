# R509 hostile review (2026-12-26)

Read: PLAN, NOTES, RUN-001, scan.py, analyze.py, check.py, results.json, R500 review-data. No new runs, no web.

## MUST

None.

## SHOULD

1. "Deuterium-limited edges widen by up to 0.19": 0.186 is the largest move of a joint edge. D/H-alone edges in results.json move by up to 0.30. Say "joint edges ... 0.19; D/H alone 0.30".
2. Solver noise is wider than the interpolation test shows by itself. d ln D/H / d ln omega_b between paired runs (baseline against moved density) scatters from -0.3 to -2.8 where one smooth value near -1.6 is expected; small steps dominate the extremes. For the c = 0, C = 0.92, NACRE II runs it is -1.3 to -2.0. The two threshold rows (margin 0.004 to 0.006 of a combined error with He responses zero, 0.035 with eqs. 5.1, 5.2) are undecided, as NOTES says. results.json nevertheless marks them `true`; anyone counting passes from it should count only s f = 0.96 as resolved. Constant-shift edge moves near the plan's 0.02 threshold are also within this noise.
3. RUN-001 summary ("only one LBT-independent marginal cell changes") omits the 0.5 % list change, which also meets a plan fail condition. "LBT-independent" should read "PDG-helium".

## Holds

- Sign and slope: larger m_e at recombination gives larger CMB omega_b. From the fit values quoted in R500 review-data, ln(omega_b ratio)/ln(m_e ratio) = 0.98 (Planck), 0.63 (+BAO), 0.78 (+H0), so 0.6 to 1.0 is right. The quoted fits themselves were not re-read. scan.py applies (1 + f d)^(s), with x = s f, correctly; bbn.py takes `ombh2` from the job.
- Recomputed by hand from R507 and R509 stored runs (c = 0, C = 0.92, KSW, He zero, q171, NACRE II, PDG; combined errors 0.00301 and 0.1097e-5):
  - s f = 0.96: Yp = 0.239644, D/H = 2.70827; pulls -1.780, +1.780. Matches.
  - s f = 0.576 (ln-interpolated): Yp = 0.239604, D/H = 2.72758; pulls -1.793, +1.956. Matches. Direct run 2.72524 gives +1.934, as stated.
  - Direct s f = 0.60: +1.966 (He zero), +1.961 (eqs. 5.1, 5.2). Both fail, barely.
- Passing 1 % cells in results.json are exactly the one described (He 0 and 1). No LBT, Weinberg, c = 2/7, C = 1.16 or PRIMAT cell passes; closest LBT pulls 3.4 (KSW), 5.4 (Weinberg).
- 0.5 %: the only changed list is c = 0, C = 0.58, W, PDG, PRIMAT gaining q249 (He 0 and 1).
- Constant-shift joint table spot-checked against results.json; rows match. 468 runs, 84 tests, error maxima match.
- "Met, narrowly" and the limits section are not overstated.
