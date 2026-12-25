# R508: hostile review of the singlet sign (R506, and R498's use of CH +2.3)

2026-12-25. Sources opened (PDF to text, relevant passages and figures, not whole papers): arXiv:2611.07864, arXiv:1301.1738, arXiv:2403.09325. Not opened: arXiv:2610.23332, the JHEP erratum of 2403.09325. No network run.

## Sign verdict

**The opposition is real physics, not a convention error.** All three use a_s(np) = -23.7 fm (negative = virtual, positive = bound), so K_as > 0 means the singlet gets more attractive as m_q grows. R498's +2.3 and the +6.15 conversion have the correct sign and enter the rate the right way (|a_s| up, virtual level shallower, n p -> d gamma faster).

| Paper | Convention, evidence | 1/a_s(1S0) as m_q grows |
|---|---|---|
| 2611.07864 | eq. 2: p cot d = -1/a0 + ...; "positive intercept ... virtual"; table III 1/a = -0.0452 (physical), -0.61(23) at 200, -1.29(38) at 280 MeV; kappa < 0 virtual; table II d(1/a)/dMpi = -0.39, -0.85 | falls: virtual state recedes |
| 1301.1738 | eq. 3.14: K = (da/a)/(dmq/mq) of signed a; fig. 4 physical 1/a_1S0 about -0.04; text: 1S0 "more attractive" with growing m_q; eq. 4.1 K = 2.3 (+1.9, -1.8) | rises at N2LO: towards binding |
| 2403.09325 | eq. 3.9: 1/a_s(phys) + 3.762e-3 x + ...; fig. 3a positive 1/a at heavy pion mass (bound) | rises: binds |

One point R506 lacks. **1301.1738's own NLO result has the new sign**: table VI, full NLO K_a,1S0 = -0.6 (+2.6, -0.2), N2LO +2.3; fig. 4 shows the NLO band of 1/a_1S0 falling and the N2LO band rising. The chiral EFT sign is therefore order dependent. Its eq. 4.5 (NPLQCD constraint) also allows K <= -4. The positive 2403.09325 value rests on heavy-pion data with bound two-nucleon states, which arXiv:2505.05547 disputes.

## Own arithmetic (table II)

G = 0.494, M_N = 938.9, Mpi = 138.1, B = 2.2246, K_N = 45/938.9.

- K_D = 2 G (Mpi/kappa) dkappa/dMpi - K_N, kappa = 45.70: Weinberg -1.72 +/- 0.30, KSW -0.76 +/- 0.57.
- K_as = -G Mpi (d(1/a)/dMpi) a / (hbar c), a = -23.7: Weinberg -3.20 +/- 0.49, KSW -6.96 +/- 1.23. With -22.1: -2.98, -6.49.

All reproduce R506.

## MUST

1. **R507 with he = 1 is internally inconsistent.** `experiments/R507/bbn.py` takes t, 3He, 4He from GROUPS["CH"] (-0.94, -0.94, -0.55). Those are built from K_as = +2.3 and K_D = -0.86 (1301.1738 eqs. 5.1 to 5.3: K3 = 0.12 K_as + 1.41 K_D, K4 = 0.037 K_as + 0.74 K_D). With the new pairs they are: Weinberg K3 = -2.8, K4 = -1.4; KSW K3 = -1.9, K4 = -0.8. Recompute, or label he = 1 as a deliberate mixed control and take no bound from it. (The coefficients are pionless EFT values quoted there, not rederived here.)
2. **Do not state a quantitative bound on v as established.** Only a conditional one: "if the response of 2611.07864 holds". Reasons:
   - The authors: one lattice spacing for the new ensembles with discretisation the principal outstanding systematic, more pion masses needed, more than 1 sigma tension between countings, Weinberg misses the 200 MeV singlet point, KSW misses r0 and has a poorly convergent expansion (chi2 24.7/15). Table II errors carry no discretisation error.
   - The derivative at 138 MeV is extrapolation shape, not data. Our secant from physical to 200 MeV is d(1/a)/dMpi = -1.8 (dimensionless) against fitted -0.39 and -0.85; for kappa it is about -1.1 against -0.56 and -0.24. The two countings do not bracket the model uncertainty.
   - What is fairly robust is the sign of the average change up to 200 MeV (1/a_s differs from physical by about 2.5 statistical errors there, 3.3 at 280). The local sign at 138 MeV further assumes monotonic behaviour.
   So no single 95 % range; print per-counting results as scenarios, beside CH N2LO (+2.3, -0.86).

## SHOULD

1. R506 verdict 3: add that the CH NLO value is -0.6, so "opposite" holds against the N2LO value used, not against chiral EFT as a whole. Its "how those two papers define their sign was not reopened" is now closed: same convention.
2. **The exponent of |a_s| in the reverse/forward rate is too large.** R498/R507 use rate ~ B^2.5 |a_s|^2 (1301.1738's B^2.5/epsilon_v). Our estimate for the M1 part, amplitude ~ a_s (1 + 1/(gamma |a_s|))/(1 + i k a_s): d ln sigma/d ln|a_s| = 1.7 at threshold, about 1.2, 0.7, 0.5 at E_cm = 0.025, 0.07, 0.1 MeV, and lower still once E1 is included. Not a derivation to publish; check against a pionless EFT rate or vary the exponent from 0.5 to 2. It matters for D/H with |K_as| up to 7, little for Yp.
3. R498's "LQ" and "CH" singlet runs are not wrong in sign; describe them as a different physical input, not as superseded by a correction.

## Holds

- Signs, K_D and K_as values and errors, conversion factor, convention reading of R506.
- Deuteron binds less with growing m_q in both countings (and in CH at both orders).
- R498's sign handling of +2.3 and +6.15.
- R506's warning on nonlinearity and unitarity below the physical pion mass.
