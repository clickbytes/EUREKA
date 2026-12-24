# R323 notes: measurements for the cards that had none

2026-12-24. [Plan](PLAN.md) · [sources](sources.md) · [check](check.py) · [run](RUN-001.md).

A row counts only if the measured quantity is in the card's formula, objective or rows and has an independent expectation. "test" is kept for a statement STO itself makes (as in R314). "imported law only" checks a law at one value of the constants.

## F01: D1-04, D3-03, D3-05
D3-05 (second pass). Marlow and Bershader measured alpha_H = (4.61 +/- 0.07) a0^3 at 5870 A by shock-tube interferometry; the abstract quotes 4.66 +/- 0.01 from time-dependent perturbation theory. The static 9/2 a_mu^3 of the card is the zero-frequency limit of the same function and was not measured. Errors are statistical only. D1-04 not searched. D3-03 searched, none found.

## F02: D2-04, D7-01 to D7-05
D7-02. Rejected (see Corrections); 2.865(155) is context only.

D2-04, D7-01, D7-03, D7-04, D7-05: searched, none found.

## F03: D4-01, D4-02, D4-04, D5-02
D4-01. Dielectric-constant gas thermometry gets n from the permittivity of helium and ab initio polarizability, measures p, at the water triple point. It gives k = 1.3806482e-23 J/K (1.9 ppm). Johnson noise thermometry uses no gas and gives 1.3806497(37)e-23 J/K. So p/(n k_JNT T) = k_DCGT/k_JNT. This answers the R314 objection (no p or n measured). Limits: the gas value is extrapolated with virial terms, so it tests the dilute limit; T is the same definition in both.

D4-02. The ratio of two CO line intensities holds the Boltzmann ratio of two rotational levels. The fitted temperature agrees with calibrated thermistors. Limits: ab initio intensities and level energies are inputs; the populations are not read separately; k is taken as given.

D4-04, D5-02: no match.

## F04: D6-02, D6-03, D6-04, D8-01, D8-03, D8-05
D6-02 (second pass). Lattice pion masses are computation and were not used. Instead, pi pi phase shifts from K_e4 decay bound the next chiral term: more than 94 % of the pion mass comes from the condensate term. This is inferred through chiral perturbation theory and Roy equations, from preliminary E865 data. It bounds the correction to the formula, not the formula to better than that.

D8-03: searched, none found. D6-03, D6-04, D8-01, D8-05: not searched (first-pass reasoning only: B_d fixes the neutron mass; tau_mu fixes G_F).

## F05: D9-02, D9-04, D9-05
D9-02. Rejected (see Corrections).

D9-05. Aluminium gives the weak-coupling ratio. Weak coupling is judged without the gap: T_c of Al (1.2 K) is far below its Debye temperature (428 K); standard values, not opened. The quantity is in the card's objective and rows, not in its displayed formula. Only low-resistance junctions gave consistent results; Zn, 3.53(6), in the same abstract agrees. Context only, not the verdict: the mercury Tc isotope exponent is 0.5 +/- 0.03 (cond-mat/9801222, Table 1, secondary), equal to 1/2; Ru and U in the same table are not 1/2, and arXiv:1102.1467 questions the Hg value (not assessed).

D9-04: searched, none found.

## Final table

| Card | Observable | Measured | Expected | Level | Source (depth) | Verdict |
|---|---|---|---|---|---|---|
| D1-04 | proton phase per electronic tick | none opened for the action | - | - | - | no match |
| D3-03 | quanta per cycle | no free-space rate number found | - | - | arXiv:1609.08761 (grep: cavity-modified cooling; no value taken) | no match |
| D3-05 | alpha_pol of atomic H at 5870 A | (4.61 +/- 0.07) a0^3, statistical only | 4.66 +/- 0.01 a0^3 (time-dependent perturbation theory, same wavelength); static 9/2 a_mu^3 not tested | 0.7 sigma; deviation 1.1 %, statistical error 1.5 % | Marlow and Bershader 1964, abstract (OpenAlex) | imported law only |
| D2-04 | (omega T)^2/(r/a_B)^3 | searched: S2 and planetary Kepler tests named; no number with independent mass read | - | - | gr-qc/0501038, hep-ph/0307284 (passages) | no match |
| D7-01 | N_star | searched: largest white dwarf near 1.33 solar masses is an inequality, not the limit | - | - | search snippets | no match |
| D7-02 | exponent of L against mass, 7 to 31 solar masses (context only) | 2.865(155) | 3; rejected: band chosen after seeing the fit | - | arXiv:1807.02568, Table 4 | no match |
| D7-03 | T_H | searched: no detection, limits only | - | - | search snippets | no match |
| D7-04 | L_E, t_E | searched: super-Eddington sources exist; no measurement of the limit itself found | - | - | search snippets | no match |
| D7-05 | M_max/m_p | searched: 2.14 solar masses is a lower bound, C_n unknown | - | - | search snippets | no match |
| D4-01 | p/(nkT), k from Johnson noise | k_DCGT/k_JNT = 1 - (1.1 +/- 3.3)e-6 | 1 in the dilute limit | 0.3 sigma, correlations ignored | Gaiser 2017 and Qu 2017, abstracts | imported law only |
| D4-02 | temperature from CO rotational line-intensity ratios | 296.000(24) K; thermistors 296.00(3) K | equal temperatures if the Boltzmann weight holds; ab initio intensities and level energies are inputs | difference 0.000(38) K | Phys. Rev. Lett. 135, 103201 (2025), text | imported law only |
| D4-04 | W/Q_h | none | - | - | not searched | no match |
| D5-02 | a_H m | none | - | - | not searched | no match |
| D6-02 | share of the pion mass from the quark-condensate (GMOR) term | more than 94 %, from a00 = 0.221 +/- 0.026 (95 %) through chiral perturbation theory and Roy equations | leading term dominates; quark masses, condensate and m_pi/f_pi not measured | bound only, no central value or sigma; preliminary E865 | hep-ph/0103063, text | imported law only |
| D6-03 | B_d/m_p | no independent expectation | - | - | not searched | no match |
| D6-04 | m_mu tau_mu | no independent G_F opened | - | - | not searched | no match |
| D8-01 | H/m_e | none | - | - | not searched | no match |
| D8-03 | T_rec/B | searched: z of about 1090 is inferred through the recombination model itself | - | - | search snippets | no match |
| D8-05 | Lambda/m_e^2 | none | - | - | not searched | no match |
| D9-02 | c_s ratio, 13C against 12C diamond (context only) | <100> velocities fall 4-5 %; same abstract: <111> nearly constant, bulk modulus +17 % | -3.9 %; rejected: disputed data set | - | J. Appl. Phys. 76, 7726 (1994), abstract | no match |
| D9-04 | cavity/optical clock | searched: short campaigns only; long drift is put down to the cavity, no usable value | 0 | - | search snippets | no match |
| D9-05 | 2 Delta(0)/(k T_c), Al film tunnel junctions | 3.55(4) and 3.53(4) | 3.528, weak-coupling BCS; applies because T_c is far below the phonon frequencies; gap formula and isotope exponent not tested | about 1 % | Chubov 1979, OSTI 5685020, abstract (read by the reviewer) | imported law only |

## Observations
- No "test": none of these measurements varies a scale ratio that STO predicts to move.
- D6-02 is a bound that rests on theory; it is the weakest accepted row.
- No row supports STO over ordinary physics.

Search status of no match. Searched, none found: D2-04, D3-03, D7-01, D7-03, D7-04, D7-05, D8-03, D9-04. Not searched: D1-04, D4-04, D5-02, D6-03, D6-04, D8-01, D8-05. Found and rejected: D7-02, D9-02. Total: 5 imported law only, 17 no match, 0 tests.

## Corrections

2026-12-24, after [review](review.md). Earlier claim of 7 rows is replaced by 5.

- D7-02, accepted by the author, rejected: the band was picked after seeing six exponents (2.0 to 5.7). Its edges are data break points, not a regime set by the card. Radiation pressure is about 0.2 of the total at 31 solar masses (reviewer's estimate), against the ideal-gas premise. The exponent does not touch m_p or M.
- D9-02, rejected: the source's <111> and c12 results (bulk modulus +17 %) conflict with Brillouin scattering (0.5 % or less). Taking only the <100> numbers picks part of a disputed data set.
- D9-02, possible replacement, not adopted, needs a second check: Ramdas et al., Phys. Rev. Lett. 71, 189 (1993), 13C moduli about 0.5 % above natural diamond, no uncertainty in the abstract; fall of c_s about 3.7 % against 3.9 % (reviewer's reading and arithmetic).
- D3-05: deviation is 1.1 % (1.5 % is the statistical error). Against the static 4.50 the data sit 1.6 sigma away, so they hardly separate the two.
- D4-01: "1 sigma" was wrong; it is 0.3 sigma.
- D4-02: "1 sigma" was wrong; difference 0.000(38) K. The test is of intensity times Boltzmann weight; intensity uncertainties came from theory-experiment differences, enlarged for two lines after the fact.
- D6-02: kept as a bound only, because the analysis could have gone against leading-term dominance.
- D9-05: added the weak-coupling criterion; the earlier "chosen because weakly coupled" was circular.
