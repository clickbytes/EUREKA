# R481: compositions and charges from sources

2026-12-25. One worker, not reviewed. [Plan](PLAN.md), [check](check.py). Follows [R468](../R468/NOTES.md), reviewed in [R470](../R470/review.md). No new physics claim, no novelty claim. **Reviewed ([review](review.md)); corrections at the end.**

## Verdict

**The exclusion of R468 holds. The plan's "fails if" is not met for any physically consistent choice found in the sources.** At coupling 0.02 per reduced Planck mass, with one light-quark share for every nucleon and the nuclear binding scaled by 0.5 to 1.7:

- the strongest single test (Be-Ti) is exceeded by **at least 3.0×10⁴ in eta** (central 1.25×10⁵, largest 4.6×10⁵);
- the weakest single test at its weakest input (lunar ranging, Williams) is still exceeded by 1.2×10⁴;
- the maximum shift per unit excursion is **2.9×10⁻⁵ to 1.1×10⁻⁴** per reduced Planck mass (central about 6×10⁻⁵).

Smallest Be-Ti factor at: share 0.048, binding × 0.5, helium binding from the formula, hydrogen 65 % of the Sun, metals 2.1 % taken as Fe, Earth Fe 2 wt% low.

Two variants that are **not** sourced choices:

| Variant | Strongest test, smallest | Comment |
|---|---|---|
| No nuclear binding dependence at all (lambda = 0) | 63 (individual tests down to 27) | Contradicts the sources; still excluded |
| H and He given a light-quark share different from the 0.048 inside the heavy-nucleus formula | 1.7 (individual down to 0.7) | **Inconsistent**: the share is a property of the nucleon, the same in a proton in the Sun and in iron. Recorded because the task's wording ("for hydrogen use 0.035 to 0.065") allows it if applied to H alone. It needs share 0.065 in H, 0.048 in Earth, binding × 0.5 |

## Sources

| Source | Used for | Read |
|---|---|---|
| Asplund, Amarsi, Grevesse, arXiv:2105.01661 | solar X, Y, Z | part: abstract, He passage, the comparison table of X, Y, Z (near the end of Sect. 5), table 2 |
| Wang, Lineweaver, Ireland, arXiv:1708.08718 | Earth | part: abstract, tables 1 and 2 |
| Sossi, Nakajima, Khan, arXiv:2408.16840 | Moon Fe and core | part: abstract, caption of fig. 4, passages |
| Viswanathan et al., arXiv:1903.07205 | lunar core mass | part: core-mass passage |
| Damour, Donoghue, arXiv:1007.2792 | charges | part: sec. 2.2, 4 to 7.2, passages of 7 and 8, appendix on the strange quark |
| Berengut et al., arXiv:1301.1738 | He-4 quark-mass sensitivity | part: eqs. 3.14, 5.1 to 5.3 |
| FLAG, arXiv:2411.04268 | strange share | not reopened; taken from [R458](../R458/NOTES.md) |
| McDonough and Sun 1995; McDonough 2003; Lodders 2021 | alternatives | not obtained |
| Limits (Wagner 2012, Williams 2012, Viswanathan 2018) | factors | not reopened; taken from R468 and R470 |

### Printed composition numbers

- **Sun** (AAG21): photosphere X = 0.7438 ± 0.0054, Y = 0.2423 ± 0.0054, Z = 0.0139 ± 0.0006. Protosolar X = 0.7121, Y = 0.2725, Z = 0.0154 (comparison table; its Lodders 2019 row gives 0.7061, 0.2766, 0.0173). Helioseismic surface Y = 0.2485 ± 0.0034.
- **Earth** (Wang et al., table 1, bulk, wt%): Fe 31.2 ± 1.0, O 30.8 ± 0.7, Si 16.0 ± 0.8, Mg 15.1 ± 0.2, Ni 1.77, Ca 1.67, Al 1.54, S 0.61. Core mass fraction 32.5 ± 0.3 wt%.
- **Moon**: bulk Fe about 7.5 wt% (Sossi et al.); core 1.59 to 1.77 % of the mass (Viswanathan et al.); Sossi fig. 4 spans 0.46 to 1.74 % for a 330 km core.

**Our arithmetic.** The Sun as a source is its whole mass, and the core has burned hydrogen. Nominal luminosity times 4.6 Gyr over 0.007 c² is about 0.044 solar masses, so the present bulk X is about 0.668 (not a printed number). Range used: X = 0.65 to 0.75, Z = 0.0139 to 0.021, metals taken as all O or all Fe. Moon: Fe 5 to 12 wt%, rest SiO2 or MgO.

## Charges

Damour-Donoghue eq. 73, as printed:

Q_mhat = F_A [0.093 − 0.036/A^(1/3) − 0.020 (A−2Z)²/A² − 1.4×10⁻⁴ Z(Z−1)/A^(4/3)],

with eqs. 74 (0.0017 (A−2Z)/A) and 75 (5.5×10⁻⁴ Z/A); F_A = A m_amu/m_A, within about 10⁻³ of 1 "all over the periodic table". Inside 0.093: 0.048 is the nucleon light-quark share (sigma = 45 MeV, eq. 64) and 0.045 the volume binding (eq. 50).

**Validity.** No range in A is stated for eq. 73 in the passages read. It rests on the semi-empirical mass formula; the text speaks of "the binding of heavy nuclei" and later of the variation "between Li and Pt". Printed uncertainty: d eta_S/d ln m = −0.35 ± 0.10 (eq. 49), about ±29 % of the binding term. Appendix: strange intermediate states could raise the A^(−1/3) coefficient by 20 to 30 % ("clearly a crude estimate"). We scale all binding terms by lambda = 0.5 to 1.7.

Our arithmetic, share 0.048, lambda = 1 (H from eq. 64):

| H | He | Be | O | Mg | Al | Si | Ti | Fe | Pt |
|---|---|---|---|---|---|---|---|---|---|
| 0.0469 | 0.0706 | 0.0758 | 0.0788 | 0.0806 | 0.0810 | 0.0811 | 0.0830 | 0.0834 | 0.0858 |

- **Hydrogen:** share 0.035 to 0.065 gives Q_H = 0.034 to 0.064.
- **Helium:** binding part 0 (no dependence) up to lambda × 0.022 (formula). Berengut et al. print K(4He, m_q) = −0.55 ± 0.42 (eq. 5.3) and quote −0.32 from a lattice calculation, K being d ln B / d ln m_q. Our arithmetic, Q_bind = −K B/m with B = 28.30 MeV: **0.0010 to 0.0074**, 3 to 20 times below the formula. All of these are in the grid.

| Body | central (share 0.048, lambda 1) | range, share 0.048 | range, share 0.035 to 0.065 |
|---|---|---|---|
| Sun | 0.054 | 0.047 to 0.061 | 0.034 to 0.078 |
| Earth | 0.081 | 0.065 to 0.104 | 0.052 to 0.121 |
| Moon | 0.080 | 0.064 to 0.103 | 0.051 to 0.120 |
| Sun − Earth | −0.027 | **−0.056 to −0.013** | the same: the share cancels |

## Propagation

d_g is set so that the Earth's charge is zero; d_q = d_h − d_g = 0.028.

| Test | central | smallest over sourced inputs |
|---|---|---|
| Be-Ti toward the Sun | 1.25×10⁵ | 3.0×10⁴ |
| Be-Al toward the Sun | 8.7×10⁴ | 2.1×10⁴ |
| Lunar ranging, Williams | 6.2×10⁴ | 1.2×10⁴ |
| Lunar ranging, Viswanathan | 1.2×10⁵ | 2.3×10⁴ |

**Strange quark, rest mass.** If m_s follows v, a share of 0.044(9) to 0.048(7) (FLAG, via R458) adds to every nucleon. It adds the same to Sun, Earth, Moon and test bodies, up to the small composition dependence of nucleons per unit mass, and tuning d_g absorbs it. **It cancels in the differences** (Damour and Donoghue's appendix says the same).

**Strange part of binding: unknown.** Sign and size are not fixed (R458, R464). It does not cancel between hydrogen and iron, or between Be and Ti.

## What would have to be true for the exclusion to fail

Any one of these:

1. The field is screened, has a range below 1 AU, or its coupling depends on environment (outside this calculation, as in R468).
2. Further couplings (alpha, separate Yukawas) are tuned, contrary to the fixed-alpha, common-v mapping.
3. The binding dependence on all quark masses together, light and strange, nearly cancels. Removing the light-quark part alone is not enough: the d-u mass and electron terms still give 63. With both factors of eta shrinking together, |Q_Sun − Q_Earth| would have to be about 2×10⁻⁴ instead of 0.027, a cancellation to about 1 % in the source and in the test pair alike. The one estimate read (appendix) has the strange part adding, not cancelling.

## Not checked

- McDonough's Earth compositions and Lodders's solar table.
- A printed present-day bulk solar X from a solar model; ours is an energy-budget estimate.
- Damour and Donoghue's refs. [21, 22, 24] behind eq. 49; any later recomputation of the dilaton charges for light nuclei (Be, Al, He).
- The method behind Berengut's He sensitivities, and whether they carry over to the Damour-Donoghue definition beyond the light-quark mass.
- Electron-mass and d-u contributions to binding; strange binding.
- Limits were not reread. Compositions of the torsion-balance source (the Sun only here) and the test-body alloys (pure elements assumed).

## After review (coordinator, 2026-12-25)

The [review](review.md) reproduced every charge and factor. The exclusion holds. Three corrections:

1. **The variant with a different light-quark share for hydrogen has no lower bound**; 1.7 and 0.7 were grid points. Q_Sun − Q_Earth changes sign at a hydrogen share of 0.0616. The variant is inconsistent, because the share is a property of the nucleon. Written consistently it means a volume binding term about five times smaller than Damour and Donoghue's.
2. **The minimum 3.0 × 10⁴ assumes that all binding terms scale by one common factor** (0.5 to 1.7, our own widening, not a sourced range). With the volume term halved and the surface term raised by 1.7 the Be–Ti factor is 2.5 × 10³. With the volume term halved and the surface term about doubled, the Sun–Earth difference can cross zero; with the volume term unchanged it does not.
3. **For the exclusion to fail**, add to the list: the coupling is not linear. The sentence that the strange part "adds" is replaced by: a surface coefficient 25 % larger lowers the Sun–Earth difference by 5 % and raises the Be–Ti difference by 26 %; the net factor does not fall.
