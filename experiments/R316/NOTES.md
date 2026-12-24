# R316 · STO numbers that rest on N4 and N5, recomputed

2026-12-24. Translation with visible expected outcomes, not a blind derivation. STO at `27f8d868`, read only. x = d ln(v/Lambda_QCD)/dt. Fixed: Yukawa couplings; alpha as stated. 2 sigma. Check: [check.py](check.py). Sources: [sources.md](sources.md).

## F01 · The clock bound

Lange et al. measured R = d ln(E3/Cs)/dt = -3.1(3.4)e-17 per year. Then

R = (kappa_E3 - 2.83) a + d ln(m_p/m_e) - kappa_q(Cs) d ln Xq, with a = d ln alpha/dt, kappa_E3 = -5.95 and kappa_q(Cs) = 0.002.

So d ln(m_p/m_e) = R + 8.78 a + kappa_q d ln Xq. The source used a = 1.0(1.1)e-18 (from E3/E2) and **added back** kappa_q(Cs) d ln Xq = 1.4(9)e-17 (from the Rb/Cs ratio of Guéna et al.). This gives -0.82(3.64)e-17. The source prints -8(36)e-18. So the reading is confirmed.

The subtracted part treats Xq = m_q/Lambda as free of mu. Its central value means d ln Xq = 7e-15 per year, about 70 times the clock bound. With fixed Yukawas, Xq and mu both follow x:

R = -8.78 a - (1 - fp + kappa_q) x.

| Choice | fp 0.048 | 0.093 | 0.109 |
|---|---|---|---|
| alpha fixed (STO's N1 premise) | **1.04e-16** | 1.09e-16 | 1.11e-16 |
| alpha from E3/E2 | 9.7e-17 | 1.02e-16 | 1.04e-16 |

STO prints 8.4e-17. Correlations: E3/E2 and E3/Cs share only the E3 clock, whose error is negligible in both, so rho is near 0. A full bracket rho = -1 to +1 on the alpha-subtracted line gives 7.4e-17 to 1.15e-16. Adding Rb/Cs as a second datum on x has weight below 0.1 %. Potential coupling row: 1.02e-6 becomes 9.6e-7 (alpha fixed); no real change. L9, the ratio of that row to free fall: 4e5 becomes 3.9e5; no change.

Status: recombination of published values, not a refit. T00 point 2 holds (16 % weaker with alpha from data, 24 % with alpha fixed).

## F02 · The factor

Premise: every quark mass follows v (N1), so fp includes the strange quark (R303).

| Row (bound on ln(v/Lambda)) | 0.952 | 0.907 | 0.891 |
|---|---|---|---|
| quasars, z 2 to 4 (3 sigma) | 5.3e-6 | 5.5e-6 | 5.6e-6 |
| clock drift, alpha fixed, per year (with F01; factor 1-fp+0.002) | 1.04e-16 | 1.09e-16 | 1.11e-16 |
| CMB + BAO, m_e alone | 1.9e-2 | same | same |
| free fall N2, N3 | DD charges | not changed here | |

T00 point 1 holds: 5 to 7 % weaker through m_e/m_p. The strange term in free-fall charge differences is taken to cancel, as DD argue; not computed.

## F03 · The square root of 2

DD eqs. 3 to 6: the canonical field chi has L = (d chi)^2/2; the dimensionless field is phi = kappa chi with kappa^2 = 4 pi G, action (R - 2 (d phi)^2)/(16 pi G). With M^2 = 1/(8 pi G), chi = sqrt2 M phi. STO bridges.md and theory.md say the field moved by one **reduced** Planck mass. STO's code uses delta_phi = 1 in DD's phi, which is chi = 1.41 M. The code docstring says both.

With chi = M: d_q = sqrt2 (0.02). Bound on |d_g*|: 1.2e-10 becomes **8.7e-11**. Cancellation: 7e-8 (6.6e-8 unrounded) becomes **3.3e-8**. For 0.1 M: 1.2e-11 to 8.7e-12 and 7e-10 to 3.3e-10. d_g and d_m themselves (eq. 12) are not redefined.

The other reading is possible: if phi_DD = 1 was meant, the numbers are right and the words "one reduced Planck mass" are wrong (DD's own mass 1/kappa = 3.44e18 GeV). One of the two needs a change. T00 point 3 holds under its stated condition.

## F04 · What follows

New values use alpha fixed, fp = 0.048, x bound 1.04e-16. Larger fp moves them a few per cent further the same way.

- **N6.** A repeat after about 3 years reaches the bound: now about 2.4 years (2.3 to 2.6). The alpha floor is 47 times below the bound, not 38. STO's follow-up comparisons with Ooi et al.: trends "2.9 and 1.3 times weaker than N5" become 2.3 and 1.06; "3.9 times" becomes 3.2. With fp = 0.109 the 1.1e-16 figure is equal to the bound (0.99). The Nature-figure estimate is then about as strong as N5. These are STO's own estimates, not redone. The ordering is unchanged at fp = 0.048 (1.06, about equal) and marginally reversed at fp = 0.109 (0.99). STO also says a trend fit needs about 8 to 15 months of span (SIRA D106, not opened). At fixed cadence and white noise the span scales as b^(-2/3): **about 7 to 13 months** (scaling estimate).
- **N7.** 1.9e-6 to 2.3e-6; estimates 2.2e-6 to 2.7e-6 and 1.2e-6 to 1.4e-6. A 1e-2 shift stays excluded for the free linear field.
- **N8.** p >= 1.29 becomes 1.26. Attractor limit 2.4e-4 becomes 3.0e-4. It still fails.
- **N9.** Lifetime 3.7e5 to 8.0e8 years becomes 3.7e5 to 8.2e8. Quasar-epoch value 1.3e-6 to 1.35e-6, below 5.3e-6. Unchanged in substance.
- **N10.** The canonical coupling d > 0.026 (m/H_rec) does not depend on the drift bound and is unchanged. It is d chi/M, so in DD units d_q = sqrt2 d > 0.037. The cancellation "about 4e-8" becomes **about 2e-8**; |d_g*| 9.4e-11 becomes 6.6e-11 at the edge. N10 does reuse the N4 error.
- **N11.** 97 to 111 orders: unchanged.
- **N12** (quadratic coupling; C is defined with M, no sqrt2). Window 9.3e-30 to 5.1e-29 eV becomes **7.4e-30 to 5.1e-29** (factor 6.9, was 5.5). xi = 1: lower edge 4.0e-30 to 3.2e-30. xi = 3: 3.9e-29 to 3.1e-29. No window from xi about 8.5, was 7. Drift at the upper edge 0.18 of the bound, was 0.22. Quasar margin 128, was 197. C >= 0.25 unchanged. The window exists more easily. Not rechecked: the equivalence-principle estimate, the 0.08 trend figure, BBN. The T00 helium point does not use the drift bound.

## F05 · For the author

| Item | Printed | Recomputed | Conclusion changes? |
|---|---|---|---|
| N5 clock drift, per year | 8.4e-17 | 1.04e-16 (9.7e-17 with alpha from data; 1.11e-16 with fp 0.109) | no; number 16 to 32 % weaker |
| N5 m_e/m_p factor | 0.952 | 0.907(7) or 0.891(12) | no |
| N5 quasar | 5.3e-6 | 5.5e-6 to 5.6e-6 | no |
| N5 CMB | 1.9e-2 | 1.9e-2 | no |
| N4 \|d_g*\| | 1.2e-10 | 8.7e-11 | no |
| N4 cancellation | 7e-8 | 3.3e-8 | no |
| N6 repeat time | about 3 yr | about 2.4 yr | no |
| N6 alpha floor below N5 | 38 times | 47 times | no |
| N6 Ooi trend against N5 | 2.9, 1.3, 3.9 times weaker | 2.3, 1.06, 3.2 | ordering unchanged at fp 0.048 (1.06, about equal); marginally reversed at fp 0.109 (0.99) |
| N6 trend span | 8 to 15 months | about 7 to 13 months (scaling) | no |
| L9 potential / free-fall ratio | 4e5 | 3.9e5 | no |
| N7 max shift | 1.9e-6 | 2.3e-6 | no |
| N8 p; attractor | 1.29; 2.4e-4 | 1.26; 3.0e-4 | no |
| N9 longest lifetime, yr | 8e8 | 8.2e8 | no |
| N10 cancellation | 4e-8 | 2e-8 | no; price doubles |
| N11 shortfall | 97 to 111 | 97 to 111 | no |
| N12 window, eV | 9.3e-30 to 5.1e-29 | 7.4e-30 to 5.1e-29 | no; wider |
| N12 quasar margin; drift at upper edge | 197; 0.22 | 128; 0.18 | no |

**On T00.** Points 1, 2 and 3 are not found wrong. Point 2 should add N9 to the list of users (N11 uses it too, without visible change). Point 3 can now say N10 is affected. N4 stays conditional on the reading of "Delta phi = 1". N10 is not conditional, because its energy formula already makes d canonical.

## Limits

Weakest step: F01 rests on kappa_q(Cs) = 0.002 as the whole quark-mass dependence of the caesium g-factor. The strange quark's part in it is an unnamed unknown (call it kg); it shifts the bound in proportion to kg/0.95. Another calculation gives kappa_q = 0.009 (quoted in R302, not opened), under 1 %. No raw-data refit.

## Corrections

2026-12-24, after [review.md](review.md). F01: the formula for R had a garbled mass-ratio term with the wrong sign; the next line and check.py were right. Added: the N6 trend span and the L9 ratio. Reworded: the N6 Ooi row (it said "yes for 1.3") and the last sentence on T00 point 3 (it extended the condition to N10).
