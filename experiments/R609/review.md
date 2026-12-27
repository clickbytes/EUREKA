# R609 review (2026-12-27)

Referee did not write R609 or R506. Own scripts were kept outside the repository (session scratchpad, `review-a/kd.py`).

## MUST

None.

## SHOULD

1. State that K_D and K_as are light-quark slopes at fixed Lambda_QCD and fixed strange mass. R506 says so; R609 does not mention the strange quark. The paper says it neglects strange-quark effects, and its two ensembles lie on different strange-mass trajectories (the latter taken from R506, not rechecked).
2. "About 2.8 combined standard deviations, if independent": the two countings are two fits to the same data, so they are not independent. Give the difference without a significance, or say it is only a scale.
3. Several "negative controls" in `check.py` are algebraic identities (flip the sign of a, double the factor) and cannot fail. The four headline lines are regression checks, as the notes admit. The useful tests are the effective-range link and the unit test.
4. The nucleon-mass slope uses the KSW posterior g = 11.2 for both countings, as App. C of the paper says. The Weinberg fit uses g near 13.26. With that value the slope would be about 0.49 instead of 0.59 and K_D would move by less than 0.01. Worth one line.
5. B_D is from memory and a_s comes from a secondary quotation. Neither matters at the stated precision, but say the primary source was not checked.

## Holds

Recomputed or read by me.

- PDF of arXiv:2611.07864v2: SHA-256 `54f06d92...4847`, identical to the one in NOTES.md.
- Table II: all twelve values and errors match, with the same isospin and scheme rows. The caption gives a unit statement only for dkappa/dM_pi.
- App. C, Eq. (C1), table V posteriors (M0 = 0.8919, c1 = -0.780, g = 11.2), App. B inputs and the table III physical row match. App. C says the mass fit is used for table II in both schemes.
- Unit of d(1/a0)/dM_pi: dimensionless is justified. From table III, the secant from 138.1 to 200 MeV is -1.80 in natural units. The straight line to M_pi* = 108 MeV is -0.30, against the fitted -0.39. A reading in fm^-1 per GeV would make these entries about five times smaller than that.
- Effective-range sign: kappa - r kappa^2/2 + P0 kappa^4 gives -0.0452 (I=1) and 0.185 fm^-1 (I=0), as in table III. So a < 0 with kappa < 0 is the virtual state.
- My values (finite differences of the exact pole formula and of ln|a|):

| | K_D | K_as |
|---|---|---|
| Weinberg | -1.737 +/- 0.303 | -3.240 +/- 0.501 |
| KSW | -0.769 +/- 0.574 | -7.061 +/- 1.250 |

- dM_N/dM_pi = 0.5925 +/- 0.114; M_N(138.1) = 939.0 MeV; implied sigma term 41 MeV. K_as with a = -22.1 fm: -3.02 and -6.57.

### Comparison with R506

| Number | R609 | R506 | R609 - R506 | over R506 error |
|---|---|---|---|---|
| K_D, W | -1.737 | -1.72 +/- 0.30 | -0.017 | 0.06 |
| K_as, W | -3.240 | -3.20 +/- 0.49 | -0.040 | 0.08 |
| K_D, KSW | -0.769 | -0.76 +/- 0.57 | -0.009 | 0.02 |
| K_as, KSW | -7.061 | -6.96 +/- 1.23 | -0.101 | 0.08 |

### Source of the differences

- d ln M_pi / d ln m_q: 0.5 (R609) against 0.494 (R506). This is almost the whole difference. With 0.494 my numbers are -1.716, -3.201, -0.760, -6.976.
- K_D, nucleon mass: R609 uses the paper's mass fit (contribution -0.044), R506 a sigma term of 45 MeV (-0.048).
- a_s: -23.74 against -23.7 (0.17 per cent in K_as).
- The exact and non-relativistic pole formulas differ by 0.001 in K_D.

### Shared conventions that could make both wrong

- m_q against M_pi: not silently shared (0.5 against 0.494). The next-order factor 1 - x(l3 - 1) gives 0.984 for l3 = 3, F = 86 MeV. These constants I did not check at source.
- B = kappa^2/M_N: the paper prints B = 2M_N - 2 sqrt(M_N^2 - kappa^2). Table III's kappa = 45.8 MeV reproduces the deuteron. Holds.
- Sign of K_as for a virtual state: table III's 1/a goes -0.045, -0.61, -1.29 fm^-1 as M_pi rises, so |a| falls. Holds as a trend. The local slope at 138 MeV still rests on the EFT fit.
- **Shared and not testable from table II:** the derivative was fitted to the isospin-averaged singlet (-22.1 fm), and both studies carry d(1/a)/dM_pi over to the np value -23.7 fm. Carrying over d ln|a| instead gives K_as 7 per cent smaller in size. Both studies report this.
- Also shared: one analysis, one EFT interpolation, and the strange quark left out.

### Could the worker see the old answer?

Absence cannot be proved. The arithmetic looks independent: a different m_q factor, a_s, nucleon-mass source and error digits. One sentence is nearly identical: R609 "KSW K_D is only 1.3 errors from zero", R506 "KSW is only 1.3 errors from zero". "Not averaged" also echoes R506. This could be common house style or a natural way to say it, but it should be on record. A text search of HANDOFF.md, FINDINGS, docs, README.md and HYPOTHESIS.md for the old values found no copy of them. So the files the worker was told to avoid (R506 onwards, and R498 and R499 for some values) appear to be the in-repository routes.

`check.py` reruns with PASS; its SHA-256 matches RUN-001.md.

## Fail condition

**Not met.** No sign differs. The largest difference is 0.08 of an R506 error.

## Not checked

- arXiv:0704.1024 and the Machleidt value; l3 and F.
- The EFT fits, table IV, the lattice data and any correlation between table II entries.
- Table III entries other than the physical row and the singlet and triplet values used above.
