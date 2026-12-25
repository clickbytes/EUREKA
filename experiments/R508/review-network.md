# R508: hostile review of R507, second network and claims

2026-12-26. Reviewer wrote none of R507 or R500. [Check](check.py) (`python3 experiments/R508/check.py`, about 25 s, ends `PASS R508`). Read: R507 notes, driver, scan, analysis, results; R506 notes; R500 check and review. No web. Companion: [sign review](review-sign.md).

## Verdict

**The headline holds as R507 computed it** (fixed Omega_b h^2 = 0.02230, |a_s|^2, central response): with the R500 network a frozen 1 % fits in no cell. It does **not** survive unqualified if the baryon density follows the electron mass (MUST 1).

## Second network (R500), c = 0

Both pairs, four neutron-proton inputs, He/t responses zero and as R507; constant shifts +-0.5 and +-1 %; frozen 1 % at C = 0.92 and 1.16; both rate sets (pulls) and both helium values.

- Ratios to the standard run, R500 against R507: largest difference 0.08 % in Yp and 0.6 % in D/H.
- Frozen 1 %: no case fits.

| Frozen 1 %, C = 0.92, input 2.05, NACRE II | Yp ratio R500 / R507 | D/H ratio R500 / R507 | pulls He LBT, He PDG, D/H (R500) |
|---|---|---|---|
| Weinberg | 0.9388 / 0.9391 | 1.116 / 1.119 | -10.6, -4.4, +2.7 |
| KSW | 0.9497 / 0.9501 | 1.084 / 1.082 | -8.6, -3.5, +1.9 |

c = 2/7 was run once outside check.py (R500's cG = 2/7, central, He zero). It agrees less well: at C = 0.68, input 1.71, KSW, PRIMAT the D/H pull is +3.5 against R507's +4.2, and the PDG helium pull -1.03 against -1.27. Cause not traced. No central verdict at fixed baryon density changes.

## MUST

**1. "A frozen 1 % does not pass" depends on a fixed baryon density.** A shifted m_e moves the CMB value of omega_b: d ln omega_b = 0.6 to 1.0 d ln m_e ([R500 data review](../R500/review-data.md)). R498 carried this (`Dwb_*`); R507 dropped it and does not list it among the softer assumptions. On R507's own runs, scaled with the stored d ln D/H / d ln omega_b:

| slope | frozen 1 % cases that fit, central response, \|a_s\|^2 |
|---|---|
| 0 (R507) | none |
| 0.6 | none |
| 1.0 (Planck alone) | **one: KSW, c = 0, C = 0.92, input 1.71, NACRE II, PDG helium** (pulls He -1.78, D/H +1.82) |

The margin at fixed density is thin there: D/H +2.22 against 1.96. Add "at fixed baryon density" to verdict 2 and this cell to the exceptions. LBT helium is unaffected (-4.7 or worse).

**2. "Helium-limited edges move by at most 0.02" (exponent section) is wrong.** results.json gives up to 0.038 (KSW, LBT, exponent 0.5: upper helium edge 0.97 to 1.01 PRIMAT, 0.95 to 0.98 NACRE II).

## SHOULD

1. The softer assumptions were taken one at a time. Response +-1 sigma, exponent below 2 and moving omega_b all act in the same direction for KSW with PDG helium; say that their combination was not run. In R500, exponent 1 with omega_b slope 0.6 already fits two KSW PDG cells with PRIMAT D/H (input 1.71) that fit with neither alone.
2. The edge note names 1.20; say that -1.20 (for example Weinberg D/H, NACRE II) is a scan edge too. The envelope's upper K_D = -0.2 is its grid edge.
3. The additivity check (8 comparisons) covers two corner grid points at inputs 1.71 and 2.49, PRIMAT. The same shortcut applied to the exponent shift was not tested. Its error, 0.00012 in Yp, is 0.1 combined error.
4. "Limits: the R500 network was not used" can now point here, for c = 0. "Network numbers not reviewed" likewise.
5. Say in verdict 2 that with KSW and PDG helium the failure is carried by NACRE II D/H at 2.2 and by helium only for higher inputs: it is a failure of the pair, not of one observable.

## Holds

- No 1 % entry passes in results.json (central, |a_s|^2), He zero or He from eqs. 5.1, 5.2.
- The 95 % range table and the response-error line agree with results.json (compared by eye).
- 45 % (1.44 PRIMAT, 1.42 NACRE II) and 20 % width differences; the plan's fail condition is met, so no single bound.
- Data: helium 0.2458 +- 0.0013 (LBT) and 0.245 +- 0.003 (PDG 2025), D/H 2.513 +- 0.028, as in R500's data review. Theory errors are R498's: Yp 0.00024 (PRIMAT value used for both sets), D/H 0.038 and 0.106. They include the baryon-density error, not its shift with m_e.
- He responses move range edges by at most 0.044 (claimed 0.06); pass lists unchanged.
- The 0.5 % table and the exponent's D/H effect agree with results.json.
- "Scenarios, not a bracket" and the conditional wording are not overstated. No new-physics claim found.

## Not checked

The c = 2/7 difference; constant shifts for c = 2/7; EMPRESS; lithium; CMB effects of the changed G_N; R500's analytic rate fits (only ratios compared); the source paper.
