# R609: quark-mass response of the deuteron and the singlet scattering length from table II

E-565 · 2026-12-27 · not blind for the coordinator, worker blind by instruction.

## Verdict

| Power counting | K_D = d ln B_D / d ln m_q | K_as = d ln \|a_s\| / d ln m_q |
|---|---|---|
| Weinberg | -1.74 ± 0.30 | -3.24 ± 0.50 |
| KSW | -0.77 ± 0.58 | -7.06 ± 1.25 |

All four central values are negative. Heavier light quarks bind the deuteron less and make |a_s| smaller.
The two countings differ by much more than their errors for K_as (about 2.8 combined standard deviations, if independent).
For K_D they differ by about 1.5. KSW K_D is only 1.3 errors from zero.
The two countings are not averaged here. No claim of novelty or confirmation is made.

The paper's table II contains what is needed.

## Source and what was opened

arXiv:2611.07864v2 [hep-lat], dated in the text November 2026, Baryon Scattering Collaboration.

- The HTML address returned only a title stub (645 bytes). The PDF was used. SHA-256 of the PDF: `54f06d9264716fd7f0dd03e9c85243edab5b742e443247cc6e89b9f024bd4847`.
- The whole text of the PDF was extracted and read. The parts used are Eqs. (2) and (3), the pole-energy formula, table II with its caption, Fig. 3, table III, Appendices B and C with Eq. (C1), and table V. Pages 5 and 8 were also viewed as images.
- Also opened: ar5iv.arxiv.org/html/0704.1024, through a page summariser, for the np scattering length. It quotes -23.740(20) fm (Machleidt, Phys. Rev. C 63, 024001). The Machleidt paper itself was not opened.
- A search result listing (not the pages) showed individual N_f = 2+1 lattice values of l3-bar between 2.5 and 3.5 (FLAG 2021 table).
- A second search for the scattering length gave a result summary with values from -23.71 to -23.76 fm.
- No earlier lab result for these four numbers was opened or seen.

## Table II as printed

Derivatives are at the physical pion mass. M_pi* is the pion mass where 1/a0 = 0.

| Isospin | Scheme | da0^-1/dM_pi | dkappa/dM_pi | M_pi* / MeV |
|---|---|---|---|---|
| 0 | Weinberg | -0.35(09) | -0.56(10) | 213(13) |
| 0 | KSW | -0.16(11) | -0.24(19) | 228(13) |
| 1 | Weinberg | -0.39(06) | -0.35(05) | 108(06) |
| 1 | KSW | -0.85(15) | -0.77(14) | 127(02) |

The caption says dkappa/dM_pi is dimensionless, with kappa and M_pi in the same units.
It gives **no unit for da0^-1/dM_pi**. I read it as dimensionless too (a0^-1 and M_pi in the same natural units).
Two checks support this.

1. The effective-range pole condition at the physical point links the two columns. All four rows agree within the errors (see `check.py`).
2. The straight-line slope of a0^-1 from the physical point to M_pi* for isospin 1 is -0.30 (Weinberg) and -0.80 (KSW). The table has -0.39 and -0.85. A reading in fm^-1 per GeV would give -0.08 and -0.17.

## Conventions

- Effective-range expansion, Eq. (2): p cot(delta) = -1/a0 + r0 p^2/2 + P0 p^4. Here a0 is the scattering length, r0 the effective range and P0 the shape parameter.
- So a bound state has a0 > 0 and a virtual state has a0 < 0. The np singlet value is a_s = -23.7 fm (virtual).
- A pole solves p cot(delta) - ip = 0 with p = i kappa. kappa > 0 is a bound state. kappa < 0 is a virtual state.
- Pole energy: B = 2 M_N - 2 sqrt(M_N^2 - kappa^2). M_N is the nucleon mass.
- Isospin 0 is the deuteron channel (3S1-3D1). Isospin 1 is the 1S0 channel.
- Table III physical inputs: isospin 0 has a0 = +5.42(42) fm and kappa = +45.8(4.6) MeV. Isospin 1 has a0 = -22.1(1.7) fm and kappa = -8.44(62) MeV.

## Derivation

**Quark mass.** m_q is the average light quark mass. At leading order M_pi^2 is proportional to m_q. So d ln m_q = 2 d ln M_pi, and for any quantity X

d ln X / d ln m_q = (M_pi / 2) d ln X / dM_pi.

**Next order.** M_pi^2 gets the factor 1 - x l3, with x = M^2/(32 pi^2 F^2). M is the leading-order pion mass, l3 the constant l3-bar and F the chiral-limit pion decay constant.
Then d ln M_pi^2 / d ln m_q = 1 - x (l3 - 1), approximately.
With F = 86 MeV and l3 = 3 (F not opened here) this is 0.984. All four numbers would shrink in size by about 1.6 percent. It is not applied.

**Deuteron.** From the pole formula, B_D = 2 M_N - 2 s with s = sqrt(M_N^2 - kappa^2). So s = M_N - B_D/2 and kappa^2 = M_N B_D - B_D^2/4, giving kappa = 45.69 MeV. Differentiating,

dB_D/dM_pi = 2 (1 - M_N/s) dM_N/dM_pi + (2 kappa/s) dkappa/dM_pi

K_D = (M_pi / (2 B_D)) dB_D/dM_pi, using the **isospin 0** dkappa/dM_pi.

The first term is the nucleon-mass term. Weinberg: the kappa term is -0.0546, the mass term -0.0014, and the prefactor 31.04.

**Singlet.** ln|a_s| = -ln|a_s^-1|, so d ln|a_s|/dM_pi = -a_s d(a_s^-1)/dM_pi. Therefore

K_as = -(M_pi a_s / (2 hbar c)) da0^-1/dM_pi = 8.307 x da0^-1/dM_pi, using the **isospin 1** row.

The nucleon mass does not enter K_as.

## Inputs

| Input | Value | Source |
|---|---|---|
| M_pi | 138.1(2.0) MeV | paper, App. B |
| M_N | 938.9(0.7) MeV | paper, App. B |
| B_D | 2.224566(2) MeV | standard value, from memory, no source opened |
| a_s | -23.74(2) fm | Machleidt value as quoted in arXiv:0704.1024 |
| hbar c | 197.3269804 MeV fm | exact SI value |
| dM_N/dM_pi | 0.593 ± 0.114 | paper, Eq. (C1) with table V |

**Nucleon mass.** Eq. (C1) is M_N = M0 - 4 c1 M_pi^2 - 3 pi g^2 M_pi^3 / (32 pi^2 M0^2).
The posteriors are M0 = 0.8919(49) GeV, c1 = -0.780(91) GeV^-1 and g = g_piNN = 11.2(1.1).
It gives M_N = 939.0 MeV at the physical point and dM_N/dM_pi = 0.593.
The paper says this mass fit is used to determine table II, for both countings.
The error on the slope ignores the c1-g correlation, which is not published.
(Plain text extraction drops the pi in the numerator. The page image shows it.)

## Errors and correlations

- Errors are propagated linearly and added in quadrature. The table II derivative dominates.
- The paper says its fits account for correlations among the effective-range parameters. It neglects their correlations with M_N. It prints **no correlations** for table II or between those entries and the inputs. All were taken as independent.
- The 2.0 MeV on M_pi is included as a prefactor error only. It does not move the point where the derivative is taken.
- Within one counting, K_D and K_as come from the same fit and are probably correlated. No covariance is given.

## Sensitivity

| Change | Effect |
|---|---|
| Drop the nucleon-mass term | K_D becomes -1.69 (Weinberg) and -0.73 (KSW), a shift of +0.044 (2.5 and 6 percent). K_as unchanged |
| Use the paper's a0 = -22.1 fm for a_s | K_as becomes -3.02 (Weinberg) and -6.57 (KSW), 7 percent smaller in size |
| Next-order m_q(M_pi) | all four about 1.6 percent smaller in size |

## Limits and surprises

- This is one lattice analysis at one lattice spacing. The paper itself names discretisation effects as the main open systematic. Reading its table is not an independent calculation.
- The derivatives rest on EFT fits to the physical point plus two lattice pion masses (about 200 and 280 MeV).
- The paper reports tensions. Weinberg fails to describe the isospin 1 scattering length at 200 MeV. KSW cannot reproduce the large lattice r0, and its NLO/LO ratio is not small.
- The paper's isospin 1 physical point is an isospin average (-22.1 fm), not the np value. The derivative was fitted there, and K_as here combines it with the np value of a_s. This mismatch is the main convention choice.
- The unit of da0^-1/dM_pi is not printed. See the checks above.
- The paper says the lattice central values are virtual states in both channels at 200 MeV, while its fits put the deuteron transition near 220 MeV.
- A failure during the work: my first run of `check.py` failed its two K_D lines. The expected values in the script had been typed from a hand estimate with rounded errors. They were replaced by the computed values (-1.737 ± 0.304, -0.769 ± 0.575). The formulas did not change. These lines are therefore regression checks, not independent tests.

## After review (2026-12-27)

Added by the coordinator. [Review](review.md): no required change; the referee recomputed all four numbers (−1.737 ± 0.303, −3.240 ± 0.501, −0.769 ± 0.574, −7.061 ± 1.250) and read table II in the paper. This section is in force where it differs from the text above.

- **Comparison with the first conversion ([R506](../R506/NOTES.md)).** R506 has K_D = −1.72 ± 0.30 and −0.76 ± 0.57, K_as = −3.20 ± 0.49 and −6.96 ± 1.23. No sign differs. The largest difference is 0.08 of an R506 error. The plan's fail condition is not met.
- **How blind the worker was.** The referee found one sentence about the KSW value of K_D that is close to a sentence of R506. No copied number was found. Leakage cannot be ruled out; "blind by instruction" is all that is claimed.
- K_D and K_as are slopes in the light quark mass at fixed strong scale and fixed strange-quark mass. The paper neglects strange-quark effects.
- The two power countings are two fits to the same lattice data. Their difference is given without a significance.
- Several "negative controls" of the script are algebraic identities and cannot fail. The tests that can fail are the effective-range link between the two columns and the unit test.
- The deuteron binding energy was typed from memory and the scattering length was taken from a secondary quotation. Neither matters at the stated precision.
