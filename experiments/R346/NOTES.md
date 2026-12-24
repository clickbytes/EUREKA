# R346 · The disputed clock bound · notes

2026-12-24. [Plan](PLAN.md) · [sources](sources.md) · [check](check.py) · [run](RUN-001.md). STO at `27f8d868`, read only.

## Summary

1. Under STO's own premises the clock bound on the drift of v/Lambda_QCD is **1.04e-16 per year**, not 8.4e-17.
2. The published limit on m_p/m_e that N5 uses had a caesium quark-mass term taken out, using a quark-mass drift measured separately and treated as independent of m_p/m_e.
3. STO ties the two to one variable; the removed term, 1.4e-17 per year, then rests on a drift of m_q/Lambda_QCD of 7e-15 per year, about 67 times larger than the bound itself.
The same published number also has an alpha term taken out, which STO's fixed alpha does not allow; the quark term accounts for about two thirds of the change from 8.4e-17, the alpha term for about one third.
4. The plan's wording "STO removes it twice" is not exact: the 4.8 % proton-mass factor that STO applies is a different quark effect, and it is applied correctly and once.
5. The frequency ratio itself, and the published mass-ratio limit with its quark term put back and alpha held fixed, give the same result within printed rounding; with alpha taken from the E3/E2 data instead, the bound would be 9.7e-17.

## Premises

- P1. alpha is constant (STO's two-origin model).
- P2. All Yukawa couplings are constant, so every quark mass and m_e follow v. This includes the strange quark.
- P3. Lambda is the strong scale at low energy, as in R302. The effect of heavy-quark thresholds on it is not treated here.
- P4. Drift linear in time. Confidence rule of N5: |central value| + 2 x (published 1 sigma).
- x = d ln(v/Lambda_QCD)/dt. Rates below are per year.

## F01 · What the papers removed

| Paper | What it did (quoted) | alpha | caesium g-factor and size | proton mass quark content |
|---|---|---|---|---|
| Lange et al. 2021, arXiv:2010.06620 (the input of N5) | "Using the restrictions on (1/alpha)(dalpha/dt) from the nu_E3/nu_E2 measurements and on (1/Xq)(dXq/dt) from Ref [8], we find (1/mu)(dmu/dt) = -8(36) x 10^-18 /yr." | removed, 1.0(1.1)e-18 | removed: "kappa_q(Cs)(1/Xq)(dXq/dt) = 0.14(9) x 10^-16 /yr in Ref. [8]" | not removed; it is part of mu = m_p/m_e |
| Huntemann et al. 2014, arXiv:1407.4408 | mu obtained "after subtracting a small contribution for a possible variation of the quark masses": the same 0.14(9)e-16, "inferred from a comparison of the 87Rb and 133Cs hyperfine frequencies"; "kappa(Cs) = 0.002" | fitted | removed | not removed |
| Godun et al. 2014, arXiv:1407.0164 | "As the 133Cs nuclear g-factor has negligible sensitivity to changes in the strong interaction [37, 38], an AFM history can also be interpreted to set constraints on mu-dot/mu (B_Cs = -1)." | fitted | neglected | not removed |
| Filzinger et al. 2023, arXiv:2301.03433 | drift of alpha only, "1.8(2.5) x 10^-19 /yr", from E3/E2; no mass-ratio limit found in the text | the result | not used | not used |
| Guena et al. 2012, arXiv:1205.4235 | Rb/Cs gives d ln(alpha^-0.49 (mq/Lambda)^-0.021)/dt = -1.36(91)e-16; global fit: mu = m_e/m_p (opposite sign to the other rows) 1.5(3.0)e-16, mq/Lambda 71(44)e-16 | separated by fit | is the signal | in the other basis "kq' = kq - 0.048 [16]" |

Sensitivities: Flambaum and Tedesco 2006 (nucl-th/0601050) give for the Cs magnetic moment 0.127 (valence nucleon; 0.110 light quarks plus 0.016 strange), 0.044 (with the other nucleons) and, as final value, 0.009 (with the spin-spin interaction), for a common relative change of light and strange quark masses. The same paper writes X(m_e/m_p) = (mq/Lambda)^-0.037 (ms/Lambda)^-0.011 (m_e/Lambda): total quark content 0.048. Dinh et al. 2009 (arXiv:0903.2090, Table II) add the nuclear radius: k_mu = 0.009, k_hq = -0.007, k = 0.002.

## F02 · Two routes

**Law.** An electronic optical frequency scales as m_e alpha^(2+K_E3). The Cs hyperfine frequency scales as m_e alpha^(2+K_Cs) (m_e/m_p) times (mq/Lambda)^kappa. Both nuclear moment and size sit in kappa. Hence

R = d ln(nu_E3/nu_Cs)/dt = (K_E3 - K_Cs) a + d ln(m_p/m_e)/dt - kappa d ln(mq/Lambda)/dt,

with a = d ln alpha/dt, K_E3 = -5.95, K_Cs = 2.83 and kappa = 0.002.

**STO's premises.** d ln(m_p/m_e) = -(1 - s) x with s = 0.048, and d ln(mq/Lambda) = x. So

R = -8.78 a - (1 - s + kappa) x = -8.78 a - 0.954 x.

**Route A, the ratio itself.** R = -3.1(3.4)e-17.
- a = 0 (P1): x < (3.1 + 6.8)e-17 / 0.954 = **1.04e-16**.
- a from E3/E2, 1.0(1.1)e-18 (not STO's premise): x < 9.7e-17.

**Route B, from the published mass ratio.** The printed mu = R - (-8.78) a + Q with Q = kappa d ln Xq = 1.4(9)e-17 from Rb/Cs. Check: -3.1 + 0.88 + 1.4 = -0.82, error sqrt(3.4^2 + 0.97^2 + 0.9^2) = 3.65, in 1e-17. The paper prints -8(36)e-18. So what was done is understood.

To use it under STO's premises, take Q out again (mu - Q) and its error out of the quadrature. Then the same formula applies: 9.6e-17 with a from data, 1.025e-16 with a = 0. Route A gives 9.7e-17 and 1.038e-16. The 1.3 % difference is inside the rounding of -8(36) and 1.4(9). The routes are not independent measurements. Route B only tests that the subtraction is read correctly.

**Why STO may not keep Q.** Q comes from Xq measured as a free quantity: (1/Xq) dXq/dt = 0.14e-16/0.002 = 7e-15 per year, 1.5 sigma from zero. Under P2, Xq follows the same x, which the E3/Cs ratio limits to 1e-16. Using the Rb/Cs datum correctly, as -0.021 x = -1.36(91)e-16, its weight next to E3/Cs is below 0.1 %.

**Not a double removal.** kappa is the quark-mass response of the Cs nucleus (moment and radius). s is the quark content of the proton mass. Lange et al. removed only the first. STO applies only the second. N5's error is that it keeps a removal made with a free Xq, and that it drops kappa in the factor (0.952 instead of 0.954, a 0.2 % effect).

**N5 as printed** is (8 + 72)e-18 / 0.952 = 8.4e-17. The arithmetic is right. The input is a mass-ratio drift from which an alpha term (8.8e-18) and a Cs quark term (1.4e-17, from a freely fitted Xq) were removed. STO's premises allow neither removal as made.

## F03 · Verdict

**1.04e-16 per year** (two figures: 1.0e-16), rule |c| + 2 sigma, premises P1 to P4. N5's 8.4e-17 is 19 % below it, so the printed bound is too strong by a factor 1.23. The order of magnitude does not change.

Spread, a = 0, s = 0.048:

| Cs coefficient kappa | Source | bound, 1e-16 /yr |
|---|---|---|
| -0.016 | Flambaum and Dzuba 2008, arXiv:0805.0462, Table III (radius -0.025) | 1.06 |
| 0.002 | Dinh et al. 2009 (used by Guena et al.) | 1.04 |
| 0.009 | magnetic moment only | 1.03 |
| 0.044 | Flambaum and Tedesco, method B (superseded in the same paper) | 0.99 |
| 0.127 | method A, valence nucleon (superseded) | 0.92 |

The final published coefficients give 1.03 to 1.06. Flambaum and Tedesco say the calculation of the Cs value has no guaranteed high accuracy. Even the crudest listed value does not bring the bound back to 8.4e-17. A larger strange-quark content of the proton, s = 0.09 (standard result, source not opened), gives 1.09.

**STO numbers that use this bound** (factor 1.23 on the drift bound; 1.24 from the rounded numbers). N5 and N6 are hand arithmetic; N7 to N12 are taken from R316, not rerun here. N6's own inputs were not checked for the same alpha treatment. STO is not edited.

| Row | Printed | With 1.04e-16 |
|---|---|---|
| N6: repeat time of the Th/Sr ratio | about 3 years | about 2.4 years (factor 1/1.24) |
| N6: alpha floor below N5 | 38 times | 47 times |
| N6: Ooi et al. trends weaker than N5 | 2.9 and 1.3 times | 2.3 and 1.06 times |
| N6: fit by eye to Figure 4a | 3.9 times weaker | 3.2 times weaker |
| N7: largest shift, linear field | about 2e-6 (1.9e-6) | 2.3e-6 (factor 1.23) |
| N12: mass window, eV | 9.3e-30 to 5.1e-29 | 7.4e-30 to 5.1e-29 (lower edge divided by about 1.25; upper edge unchanged) |
| N12: quasar margin; drift at upper edge | 197; 0.22 | 128; 0.18 |

N8, N9 and N10 also move; see R316, F04. R316 found no conclusion reversed, with one near tie in N6 (the 1.06).

**For STO.** N5's clock entry should read 1.04e-16 per year instead of 8.4e-17. N5's arithmetic is right, but the published mass-ratio drift it starts from was corrected for drifts of alpha and of m_q/Lambda that STO's premises exclude or tie to v/Lambda_QCD. The order of magnitude does not change. Print 1.04, not 1.0: rounding down would tighten an upper bound.

**Outside the targets, hand arithmetic.** The same method on the gravitational-potential row of N5 gives 9.6e-7 instead of 1.0e-6 (from A/nu_E3 = -7(72)e-18 and Delta Phi/c^2 = 1.65e-10 in Lange et al.). No real change.

## Comparison with R302 and R316 (opened after F01 to F03 were worked out)

- R302 (1.04e-16, 9.7e-17) and R316 (the same, spread 1.04 to 1.11) are confirmed.
- R302 took -5.95 from memory. It is now sourced: Godun et al., A_E3 = -5.95.
- R316 wrote that the strange quark's part in the Cs g-factor is unnamed. Flambaum and Tedesco include it, assuming the same relative change as the light quarks. The radius term of Dinh et al. is given for light quarks only; that part stays open.
- R302 and R316 took s = 0.048 from STO's text. The same number appears in Flambaum and Tedesco and in Guena et al.

## What would change the verdict

A refit of the raw E3/Cs series with its own error model; a joint fit with other clock pairs (for example Sr/Cs) under one variable x, which may give a stronger bound than any single pair; or a newer E3/Cs series. No joint fit was done. A second review searched briefly and found no stronger published single limit: Sr/Cs (Schwarz et al. 2020, -4.2(3.3)e-17) gives 1.13e-16 and Yb/Cs with Sr/Cs (McGrew et al. 2019, -4.9(3.6)e-17) 1.27e-16. See [review-2](review-2.md). One article it could not obtain (JHEP11(2025)086) is an open lead.
