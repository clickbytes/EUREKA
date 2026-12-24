# R316 · independent review

2026-12-24. Own derivations were done first: from the Lange et al. PDF, the STO rows and proof files, and the DD normalisation as STO's code states it. NOTES, check.py, sources and RUN-001 were read afterwards. The replay ran: PASS R316. The Lange and Guéna PDFs were fetched again and both hashes match sources.md. The DD PDF was not reopened.

## Verdict

The numbers in the final table reproduce. There is one sign error in a formula, one number that was not recomputed (N6, trend span) and some wording to fix. No physical conclusion is reversed.

## Own derivation

1. **Clock bound.** With alpha fixed and every quark mass following v, d ln(E3/Cs)/dt = -(1 - fp + kq) x, with x = d ln(v/Lambda_QCD)/dt. The value is -3.1(3.4)e-17, so |x| < (3.1 + 6.8)/0.954 = 1.04e-16 per year. Using alpha from E3/E2 gives 9.7e-17. Lange's -8(36)e-18 is recovered as -3.1 + 0.88 + 1.4 = -0.82.
2. **Square root of 2.** kappa^2 = 4 pi G = 1/(2 M^2), so phi_DD = chi/(sqrt2 M). For Delta chi = M, d_q = sqrt2 Delta. The |d_g*| limit falls by sqrt2 and the relative cancellation D/(0.093 d_q^2) by 2.
3. **Scaling with the drift bound b.**

| Item | Dependence on b |
|---|---|
| N6 repeat time (two points) | b^-1 |
| N6 trend span (fixed cadence, white noise) | b^-2/3 |
| N7 shift; N8 attractor limit | b^1 |
| N8 p; N9 longest lifetime; N11 | logarithmic |
| N12 lower mass edge | about b^-1.07 |
| N12 upper edge; C | independent |

For N12, dv = b (1+z_osc)^3 / m and (1+z_osc)^3 goes about as m^1.94 near z = 400 (the radiation share is about 0.1). So m_lo goes as b^-1.07, and 9.3e-30 x (8.4/10.4)^1.07 = 7.4e-30.

## Findings

**ERROR 1 (NOTES, F01, formula for R).** The line "+ d ln mu_(e/p) ... written so that d ln(m_p/m_e) enters with the plus sign" is garbled. As written with mu_(e/p) it has the wrong sign. The next line and check.py are correct. Replace the formula and the clause after it with: "R = (kappa_E3 - 2.83) a + d ln(m_p/m_e) - kappa_q(Cs) d ln Xq, with a = d ln alpha/dt, kappa_E3 = -5.95 and kappa_q(Cs) = 0.002."

**GAP 1 (F04, N6).** STO's N6 also says that a trend fit "needs about 8 to 15 months of span at that cadence" to reach the N5 bound (SIRA D106). This depends on b and is not listed. At fixed cadence with white noise, the slope error goes as T^-3/2, so T goes as b^-2/3: about **7 to 13 months**. D106 was not opened, so label it a scaling estimate. Add to F04 N6 and to the F05 table: "N6 trend span | 8 to 15 months | about 7 to 13 months (scaling) | no".

**GAP 2 (minor, L9).** STO's L9 row and the bridges N5 table use the Yb+/Cs potential bound. NOTES gives 9.6e-7 but not the dependent ratio. Add "L9: 4e5 becomes 3.9e5; no change".

**WORDING 1 (NOTES, On T00).** "should keep the condition on the reading of Delta phi = 1" must not extend to N10. In N10, d is fixed as canonical by rho = m^2 phi^2/2 with M, so the 2e-8 holds under either reading of N4. Replace with: "Point 3 can now say N10 is affected. N4 stays conditional on the reading of Delta phi = 1. N10 is not conditional, because its energy formula already makes d canonical."

**WORDING 2 (table, N6 Ooi).** "yes for 1.3: about equal" overstates a change at fp = 0.048, where 1.06 is still weaker. Use: "ordering unchanged at fp 0.048 (1.06); about equal; marginally reversed at fp 0.109 (0.99)". In RUN-001, "no main conclusion changes; one follow-up comparison becomes about equal" is acceptable.

**WORDING 3 (F01).** "about 70 times the clock bound" is fine (67). No change needed.

## Checked and OK

- **N12 lower edge 7.4e-30** (computed 7.403e-30). The factor 6.9, the xi = 1 and 3 brackets, the limit xi about 8.5, the drift 0.18 and the quasar margin 128 also reproduce.
- **N6.** 2.43 years, and 2.3 to 2.6 across the choices. The floor is 47 times below the bound (2.2e-18).
- **N10.** sqrt2 is applied once to d_q (0.026 to 0.037) and once to |d_g*| (9.4e-11 to 6.6e-11). It enters squared in the cancellation, D/(0.093 d_q^2), so 3.9e-8 becomes 1.9e-8. This is correct and not double counting.
- **N4.** 8.7e-11 and 3.3e-8. The printed 7e-8 is 6.6e-8 unrounded.
- **N7, N8, N9.** They reproduce. N11 is unchanged.
- **F02.** The quasar rows and 0.907 and 0.891 are right.
- **Sources.** Guéna gives kq(Cs) = 0.002, kq(Rb) = -0.019, alpha coefficient 2.83 and d ln(Rb/Cs) = -1.36(91)e-16.

## Accepted table

The F05 table is accepted as printed, with these changes: add the N6 trend-span row (GAP 1), reword the N6 Ooi row (WORDING 2), and optionally add L9 (GAP 2).

## Weakest step

F01 takes kq(Cs) = 0.002 as the whole quark-mass dependence of the Cs g-factor. The strange-quark part is not computed, while the fp values 0.093 and 0.109 do include the strange quark, so the two sides are not treated alike. The NOTES say this. The N12 equivalence-principle estimate and the 0.08 trend figure were checked by neither the author nor this review.
