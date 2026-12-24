# R312 review

2026-12-24. Independent reviewer. [Plan](PLAN.md) · [notes](NOTES.md) · [sources](sources.md) · [check](check.py). `check.py` run: PASS.

I fixed the kind of measurement for each card from D1.json and D3.json before opening the notes. This was done in my head and not saved as a separate file.

| Card | What would touch an observable of this card |
|---|---|
| D1-01 | composition dependence of free fall (gradient term), or an acceleration or momentum ratio of two species |
| D1-02 | total or rest energy against mass times c², or against momentum |
| D1-03 | clock rate against speed |
| D1-04 | constancy of a Compton phase rate per electronic clock tick (the proton row moves: m_p/m_e) |
| D1-05 | frequency ratio against β and θ |
| D3-01 | distance dependence of F r² (the exponent), or α |
| D3-02 | light speed against the limit speed of matter |
| D3-03 | radiated power or quanta per cycle |
| D3-04 | scattering cross-section against m² |
| D3-05 | n − 1 or polarizability of atomic hydrogen |

## Sources reopened

| Source | Result |
|---|---|
| arXiv:2209.15487 abstract | η(Ti,Pt) numbers confirmed (tool summary) |
| PubMed 16371997 (NCBI efetch) | (−1.4 ± 4.4)·10⁻⁷, Si and S: confirmed |
| arXiv:1812.04130 text | h/m(Cs), δa = −0.88(36)·10⁻¹², "2.5σ": confirmed |
| arXiv:1409.7951 text | β = 0.338, (1.5 ± 2.3)·10⁻⁹, 2.0·10⁻⁸: confirmed |
| arXiv:0904.2031 abstract | interval and energies confirmed |
| arXiv:0809.1003 passage | λ > 2·10⁷ m, μ ≲ 10⁻¹⁴ eV: confirmed |
| Phys. Rev. Lett. 26, 721 abstract | q = (2.7 ± 3.1)·10⁻¹⁶ in r^−(2+q); μ² = (1.04 ± 1.2)·10⁻¹⁹ cm⁻². The author did not open it |
| arXiv:2405.06847 text, conclusion | only "close correspondence"; no number with uncertainty found |
| Phys. Rev. 112, 1267 abstract | H 0.94 ± 0.16, Li, C, Al: confirmed |
| arXiv:2304.14308 passage, ref. [58] | 0.5172544(10), 0.51725408(5), Gaiser and Fellmuth 2018: confirmed |
| theory.md O1, S3, N2 at 27f8d868 | rows read; consistent with the notes |

## Findings

**ERROR 1, D1-04.** The verdict rests on δa. The electron anomaly is not in the card's formula, objective or rows. It tests QED and α. h/m(Cs) alone is the reciprocal of a Compton frequency of caesium. It is a determination, per a hyperfine clock, for a species that is not in the rows. One value compares nothing. The recoil phase is also a kinetic phase, not the rest phase mτ. Fix: set D1-04 to **no match**, and keep Parker as a related determination. Alternative that would pass: use one opened limit on the change of m_p/m_e from R309 (for example the row used by STO, Lange et al. 2021) as **imported law only** for the card's proton row. It bounds STO's free coupling and cannot contradict P1. Note: a later Rb recoil result (Morel et al. 2020) disagrees with this Cs α (standard result, source not opened). If δa stays anywhere, say this.

**ERROR 2, D3-05.** The card's objective and rows are for atomic hydrogen, with b = m_e/m_p, and the b = 0 heavy-nucleus row. The source gives the polarizability of helium. That is neither α_pol(H) nor a row of the card. The leading law n − 1 ≃ 2πNα_pol is also not compared: no index and no density was measured against it in the quoted numbers. Fix: set D3-05 to **no match**, and keep helium as a related check of the atomic theory.

**GAP 3, D3-01.** The card has r⁻². The opened original gives the exponent directly. Fix the table row to: "exponent in r^−(2+q) | q = (2.7 ± 3.1)·10⁻¹⁶ | direct null test, laboratory | Phys. Rev. Lett. 26, 721, abstract | imported law only". Keep the photon mass as the model reading (μ ≲ 10⁻¹⁴ eV, no confidence level, via arXiv:0809.1003). Replace "A photon mass is the deviation from the inverse square they test" by "The review quotes the result as a photon-mass limit; that is one model of a deviation." Delete "The often quoted exponent number was not found" and, in RUN-001, "no Coulomb exponent number was found". Add the PRL abstract to sources.md as opened, noting that the reviewer found it. Add to check.py: `assert abs(2.7e-16) < 3.1e-16`.

**WORDING 4.** The notes do not say in one place that nothing supports STO. Add under the count: "No passed test or imported-law check in this run supports STO over ordinary physics. The one test (D3-02) is shared with special relativity."

**WORDING 5, D1-01.** Say that the match is with the two-kinds gradient sentence in the card's objective, not with a response row, and that it assumes the Earth is the source of ∂ ln(v/Λ) (as in N2).

**WORDING 6, D3-04.** In the table write "differential σ at 124° over Thomson (proton)". The card's formula is the total σ; the link uses the lowest-order angular law, which is imported.

**WORDING 7, D3-02.** "c_light against c_lim" is inferred inside the SME from two non-observations. The notes say this. Keep "indirect".

**GAP 8, minor.** D3-03: a single-electron cyclotron damping time or a synchrotron energy-loss measurement may give a number. Neither was searched by me. Keep "no match" and list this under "Not checked".

**OK.** D1-02, D1-03, D1-05 numbers, level and what was measured. D1-03 and D1-05 are correctly counted as one measurement. D3-02 as "test" of the one-causal-structure assumption, with the pass shared with special relativity. D3-03 "no match".

After fixes 1 and 2 the count is 1 test, 6 imported law only, 3 no match. Update the final table, the count line, the RUN-001 rows F01 and F05, and the assert in check.py to `[1, 6, 3]`. With the alternative in fix 1 it is `[1, 7, 2]`.

## Verdict for pass 3

| Card | Verdict |
|---|---|
| D1-01 | accept (with wording 5) |
| D1-02 | accept |
| D1-03 | accept |
| D1-04 | reject as written; no comparison unless replaced as in fix 1 |
| D1-05 | accept (same data as D1-03) |
| D3-01 | accept after fix 3 |
| D3-02 | accept |
| D3-03 | reject (no match) |
| D3-04 | accept (with wording 6) |
| D3-05 | reject (helium, not the card's observable) |

Accepted: D1-01, D1-02, D1-03, D1-05, D3-01, D3-02, D3-04.
