# R323 review

2026-12-24. Independent reviewer. [Plan](PLAN.md) · [notes](NOTES.md) · [sources](sources.md) · [check](check.py). Cards read in `translation/`. Strictness as in [R314](../R314/review.md).

## Sources reopened

| Row | Source and depth | Result |
|---|---|---|
| D3-05 | Marlow and Bershader, abstract (OpenAlex) | 4.61(7) a0^3 at 5870 A, statistical; theory 4.66(1): confirmed |
| D4-01 | Gaiser 2017 and Qu 2017, abstracts (OpenAlex) | 1.3806482e-23 (1.9 ppm), 1.3806497(37)e-23: confirmed |
| D4-02 | PRL 135, 103201, text | 296.000(24) K, thermistors 296.00(3) K: confirmed |
| D6-02 | hep-ph/0103063, text | a00 = 0.221(26) at 95 %, preliminary E865, "more than 94 %": confirmed |
| D7-02 | arXiv:1807.02568, Table 4 and text | 2.865(155) for 7-31 solar masses, other bands 2.0-5.7: confirmed (the text also prints 2.868) |
| D9-02 | J. Appl. Phys. 76, 7726, abstract | numbers confirmed, but the abstract also reports c12 nearly doubling and bulk modulus +17 % |
| D9-02, new | Ramdas et al., PRL 71, 189 (1993) and Vogelgesang et al., PRB 54, 3989 (1996), abstracts (OpenAlex) | Brillouin: 13C moduli about 0.5 % above natural diamond (1993); predicted bulk difference 0.1 %, below Brillouin sensitivity (1996) |
| D9-05 | OSTI 5685020, page abstract (read directly) | Al 3.55(4), 3.53(4); also Tl 3.54(4), Zn 3.53(6): confirmed |
| D9-05 context | cond-mat/9801222, Table 1 | Hg 0.5 ± 0.03, Ru 0.0, U -2: confirmed |

## Findings

**D3-05, accept with changes.** The formula n - 1 = 2 pi N alpha is in the measurement: alpha is read from the fringe shift with N from the shock state. The comparison is with the dynamic value. The card's 9/2 is static: 4.61 is 1.6 statistical sigma from 4.50, so the data do not separate the two well. The deviation from 4.66 is 1.1 %; 1.5 % is the statistical error.

**D4-01, accept with changes.** The gas value assumes p = nkT with virial terms, with n from the permittivity and ab initio polarizability; the noise value uses no gas. So the ratio touches the card. The difference is 1.1e-6 against a combined 3.3e-6, that is 0.3 sigma, not "1 sigma". Correlations ignored.

**D4-02, accept with changes.** The reference line ratio is calculated with the Boltzmann factor, so a match with thermistors tests intensity times weight. The difference is 0.000(38) K, not "1 sigma". Line intensity uncertainties were set from theory-experiment differences, and enlarged for two lines after the fact (paper text).

**D6-02, accept with changes.** Neither quark masses nor the condensate is measured. The measured quantity is a00 from K_e4; chiral perturbation theory and the Roy equations turn it into a bound on the next term. It is kept because the analysis could have come out against leading-term dominance (a small condensate gives a larger a00). It is a bound, with no central value and no sigma, and it must not be read as a measurement of m_pi/f_pi.

**D7-02, reject.** The band was chosen after seeing six exponents (2.0 to 5.7), one of which is near 3. Its edges are the source's data break points, not a regime fixed by the card's premises. Radiation pressure is not small at the top: Eddington's quartic gives roughly 0.2 of the total at 31 solar masses (reviewer's estimate), against the card's ideal-gas premise. The card's response concerns m_p and M, which this exponent does not touch. Keep as context only.

**D9-02, reject as submitted.** The source is not reliable for this use. Its own <111> and c12 results (bulk modulus +17 %) conflict with Brillouin scattering (0.5 % or less). Keeping its <100> numbers and reporting "mixed" picks part of a disputed data set, and the mixed verdict rests on the disputed part. A Brillouin row could replace it (below). It is my addition from two abstracts, without a quoted uncertainty, and needs a second check before use.

**D9-05, accept with changes.** An independent expectation exists in principle: the weak-coupling ratio applies when Tc is tiny against the phonon frequencies, which is known for Al from Tc (1.2 K) and the Debye temperature (428 K) without the gap (standard values, not opened). State that criterion; "chosen because weakly coupled" is otherwise circular. The quantity 2 Delta/(k Tc) is in the card's objective and rows, not in its displayed formula: neither Delta = 2 hbar omega_D exp(-1/lambda) nor the isotope exponent bi is tested. The films are thin-film junctions, and the abstract says only low-resistance ones gave consistent results. Zn (3.53(6)) is in the same abstract and agrees.

**Bookkeeping.** Notes and check.py need: D7-02 and D9-02 to "no match", 5 accepted and 17 no match (6 and 16 if the Brillouin row is adopted after a second check); sigma wording of D4-01 and D4-02; the D9-02 observations.

## Verdict

| Card | Decision | Level |
|---|---|---|
| D3-05 | accept with changes | imported law only |
| D4-01 | accept with changes | imported law only |
| D4-02 | accept with changes | imported law only |
| D6-02 | accept with changes | imported law only (bound) |
| D7-02 | reject | no match |
| D9-02 | reject | no match |
| D9-05 | accept with changes | imported law only |

The rows marked "no match" in the notes were not rechecked. No row is a test, and none supports STO over ordinary physics.

## Card text for accepted rows

**D3-05**
- measurement: Polarizability of atomic H at 5870 A from shock-tube interferometry, (4.61 ± 0.07) a0^3, statistical error only (Marlow and Bershader 1964, Phys. Rev. 133, A629; abstract).
- expected: 4.66 ± 0.01 a0^3 from time-dependent perturbation theory at the same wavelength (0.7 sigma); the card's static 9/2 a_mu^3 is not tested.

**D4-01**
- measurement: k from helium permittivity against pressure, 1.3806482e-23 J/K (1.9 ppm; Gaiser et al. 2017), against k from Johnson noise with no gas, 1.3806497(37)e-23 J/K (Qu et al. 2017); abstracts.
- expected: p/(n k T) = 1 in the dilute limit; the two k values give a ratio 1 - (1.1 ± 3.3)e-6.

**D4-02**
- measurement: Temperature from CO rotational-line intensity ratios, 296.000(24) K, against calibrated thermistors, 296.00(3) K (Lisak et al. 2025, Phys. Rev. Lett. 135, 103201).
- expected: Equal temperatures if the Boltzmann weight holds, with ab initio line intensities and level energies as inputs; difference 0.000(38) K.

**D6-02**
- measurement: pi pi scattering length a00 = 0.221 ± 0.026 (95 %) from preliminary E865 K_e4 data, turned by chiral perturbation theory and Roy equations into: more than 94 % of the pion mass comes from the quark-condensate term (Colangelo, Gasser, Leutwyler, hep-ph/0103063).
- expected: The leading Gell-Mann, Oakes, Renner term dominates; this bounds the correction through theory and does not measure the quark masses, the condensate or m_pi/f_pi.

**D9-05**
- measurement: 2 Delta(0)/(k Tc) of aluminium films from tunnel junctions, 3.55 ± 0.04 and 3.53 ± 0.04 (Chubov 1979, OSTI 5685020; abstract).
- expected: 3.528, the weak-coupling BCS ratio, applicable because Tc of Al is far below its phonon frequencies; the isotope exponent and the gap formula itself are not tested.

**D9-02, optional replacement, not yet accepted**
- measurement: Brillouin scattering gives elastic moduli of 13C diamond about 0.5 % above natural diamond (Ramdas et al. 1993, Phys. Rev. Lett. 71, 189; abstract; no uncertainty quoted there).
- expected: Equal moduli, so c_s falls by 3.9 % with the atomic mass; with the quoted moduli the fall is about 3.7 % (reviewer's arithmetic, sqrt(1.005 x 12.011/13.003) - 1).
