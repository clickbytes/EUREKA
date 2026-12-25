# R474: published combined limits on the two couplings

2026-12-25. One literature worker, not yet reviewed. [Plan](PLAN.md), [check](check.py). No new physics claim, no novelty claim. **Reviewed once ([R479](../R479/review.md)): the source is read correctly, the translation is not sound. See the end.**

## Verdict

**The central claim below is withdrawn (R479); see the correction at the end.**

**Yes, partly.** One published analysis keeps the Sun's and the Earth's charges separate and leaves the common coupling free: Bernus, Minazzoli, Fienga, Hees et al., planetary ephemerides INPOP19a, Phys. Rev. D 105, 044057 (2022), arXiv:2301.01186. Translated (by us, not by the authors) it gives |d_h − d_g| ≲ 2×10⁻³, **β ≲ 1.5×10⁻³** (99.5 %, massless, linear). That excludes β = 0.02 by a factor of about 13. It is about 25 times weaker than R468's 6×10⁻⁵.

**No** published analysis found that does this with torsion balances, MICROSCOPE or lunar ranging. So the plan's "fails if no such combined limit is in print" is not triggered for excluding N4; the tighter 6×10⁻⁵ remains our own combination of published ingredients. This corrects the R468 "Not checked" item on a combined fit.

## Table

| Source | What is bounded | Source charge | Number | Usable for (d_g, d_h)? |
|---|---|---|---|---|
| Bernus et al., arXiv:2301.01186, Table V | α₀ (universal), α_T (rocky bodies), α_G (gaseous, incl. Sun) | by composition (Tables II, III; eqs. 33a, 33b) | 99.5 %: α₀ (1.01 ± 23.7)×10⁻⁵, α_T (0.00 ± 24.5)×10⁻⁶, α_G (−1.46 ± 12.0)×10⁻⁵ | **Yes**: β ≤ 1.5×10⁻³ (α_T), 1.8×10⁻³ (α_G) |
| Wagner et al., arXiv:1207.2442, sec. 4.1, fig. 7 | D_m̂ = d_g*(d_m̂ − d_g), D_e | one d_g* for Earth and Sun (fit mixes Eöt-Wash with Moscow, Sun) | 95 %: D_m̂ = (−0.3 ± 3.2)×10⁻¹⁰, D_e = (1.7 ± 10.3)×10⁻¹⁰ | No: vanishes if d_g* is tuned |
| Bergé et al., arXiv:1712.00483, eq. 11, figs. 3, 4 | D_m̃, D_e | Earth only, α_E ≃ d_g* | figures only | No |
| Bergé, review, HAL hal-04105176, eq. 100, fig. 13 | D_m̃, D_e (updated) | same | figure only | No |
| Touboul et al., arXiv:2209.15487, eq. 5 | η(Ti,Pt) = [−1.5 ± 2.3 ± 1.5]×10⁻¹⁵ | — | 1σ | input only |
| Hees et al., arXiv:1807.04512, fig. 3 | \|d_e\|, \|d_m̂ − d_g\|, \|d_me − d_g\|, one at a time | plotted curves: Earth and ²³⁸U only | read by eye, low mass, MICROSCOPE: \|d_m̂ − d_g\| ≈ 10⁻⁴·⁹, \|d_me − d_g\| ≈ 10⁻³, \|d_e\| ≈ 10⁻⁴; Be–Ti: 10⁻⁴·⁶ for d_m̂ − d_g. **No curve for d_g** | No: others set to zero |
| Damour–Donoghue, arXiv:1007.2790, eq. 31; 1007.2792, eqs. 95–97 | D_m̂ + 0.28 D_e; D_m̂ | α_E, α_Sun both ≃ d_g* | \|D_m̂ + 0.28 D_e\| ≤ 24.6×10⁻¹¹ (LLR); D_m̂ = ±0.87×10⁻⁹ (2σ) | No |
| Leefer et al., arXiv:1607.04956, tables I, II | scalar couplings to photon, electron, nucleon, one at a time | Sun, Earth, Moon by composition | different parametrisation (no gluon/quark split) | No |
| Dent, arXiv:0805.0318, eq. 26 | response of α, m_q/Λ, δ_q/Λ to the potential | assumed independent of the source | σ(k_q) = 0.9×10⁻⁹ | No |
| Viswanathan et al., arXiv:1710.09167, sec. 3.4.2 | Δ_ESM = (−3.8 ± 7.1)×10⁻¹⁴ | states that the Sun's composition may matter | no dilaton coupling limit | ingredient |
| Williams et al., arXiv:1203.2150 | Earth–Moon UFF | — | no dilaton section (keyword search) | ingredient |
| Dzuba, Flambaum, arXiv:1608.06050 | κ_α = (−5.3 ± 10)×10⁻⁸, c₀₀ = (−3.0 ± 5.7)×10⁻⁷ | — | no quark-mass coupling | No |
| Lange et al., arXiv:2010.06620, sec. on the Sun's potential | (c²/µ)dµ/dΦ = (7 ± 45)×10⁻⁸; (c²/X_q)dX_q/dΦ = (−21 ± 23)×10⁻⁷ | none assumed in the measurement | | Needs α_Sun from a charge model; X_q: β ≤ 1.1×10⁻² |
| Peil et al., arXiv:1301.6145, eq. 8 | k_q = (3.8 ± 4.9)×10⁻⁶ | none assumed | | same: β ≤ 1.6×10⁻² |

## (a) Best directly citable bound

Bernus et al. (above). Their eqs. 33a, 33b with all fermion couplings equal to d_h and d_e = 0:

- α_T = −0.0117 (d_h − d_g), so |d_h − d_g| ≤ 2.1×10⁻³, β ≤ 1.5×10⁻³.
- α_G = −0.0520 (d_h − d_g), so |d_h − d_g| ≤ 2.6×10⁻³, β ≤ 1.8×10⁻³.

Limits of this use:

- The intervals are marginals of a three-parameter Monte Carlo fit (flat priors). Our case ties α_T to α_G, so the translation is an indication, not the authors' limit on β.
- About 163 of 288 000 samples survive the rejection step. The authors quote no d_h bound.
- Massless field. Data reach Saturn, so a range of 1 AU is **not** covered.
- Charges come from Damour–Donoghue eq. 73 applied also to hydrogen (R468 argues eq. 64 should be used there); "gaseous" is an average over Sun and giant planets.
- Linear coupling only (the quadratic one was not constrained).

**The √2.** Damour–Donoghue eqs. 3 to 7 (arXiv:1007.2792): κ = √(4πG), φ_DD = κφ_canonical, α_A = ∂ln m/∂φ_DD. With M = 1/√(8πG), κ = 1/(√2 M), so φ_DD = φ_canonical/(√2 M) and **β per reduced Planck mass = (d_h − d_g)/√2**. The factor is correct. R468 used it consistently: its `check.py` sets `dq = sqrt(2)*beta` with beta = 0.02 and reports `beta_max = beta/sqrt(ratio)`, so "6×10⁻⁵ per reduced Planck mass" is β; in Damour–Donoghue units it is d_h − d_g ≲ 8.5×10⁻⁵.

**Finite range (correction for R468).** At λ = 1 AU exactly, the force toward the Sun is multiplied by (1 + r/λ)e^(−r/λ) = 0.74, so β_max is 1.17 times weaker (Be–Ti: 6.5×10⁻⁵, not 5.6×10⁻⁵). "About 6×10⁻⁵" holds for λ well above 1 AU.

**Quadratic coupling (other row).** Hees et al. give figures only (fig. 4), one coupling at a time, Earth-source free fall plus clocks, assuming the field is the dark matter. No number is quoted in the text. By eye, the static MICROSCOPE upper limit on d_m̂⁽²⁾ − d_g⁽²⁾ is of order 1 to 10 at 10⁻²⁴ eV and rises about linearly with mass (uncertain by at least a factor 10). Negative couplings have a separate lower-limit panel. Do not quote these without digitising the figure.

## (b) Is the two-source argument in print?

The principle and the ingredients are; the numerical result for this case was not found.

- Wagner et al., sec. 1: two different test-body dipoles toward two different attractors are needed "to avoid accidental cancellations of the charges of the test body dipole or the attractor".
- Same paper, fig. 6 (right): for an infinite-range **vector** charge q̃/µ = (Z/µ)cos ψ̃ + (N/µ)sin ψ̃ (eq. 6), Earth plus Sun leaves no hole. Weakest point, read from the figure: |α̃| ≈ 5×10⁻¹⁰ near ψ̃ ≈ 47° (95 %), against about 1.5×10⁻¹¹ at best. Fig. 6 (left), only for q̃ = B − L: |α̃| ≈ 1.7×10⁻¹¹ for λ above about 10⁸ m. No worst-angle number at finite range ≥ 1 AU is given. **This cannot be cited for the dilaton**: the dilaton charges carry nuclear-binding terms (A^(−1/3)) and a universal mass coupling, which are not in the (Z, N) plane.
- Damour–Donoghue 1007.2792, footnote 16: the Earth and Sun charges differ and setting both to d_g* is an approximation. Footnote 19: d_g* is d_g + c d_q with c ≈ 0.1 depending on the source composition.
- Viswanathan et al. sec. 3.4.2, and Minazzoli et al. arXiv:1705.05244 sec. 3: the acceleration depends on the source's composition; the latter notes it matters when the coupling is the same in every sector.
- Bernus et al.: the composition-resolved fit itself (ephemerides only). They state that in their approximation (Moon charges = Earth charges) the lunar combination vanishes identically, so lunar ranging is not in their bound.

## (c) What a careful author would cite

1. Damour and Donoghue 2010 (charges, field normalisation, the source caveat).
2. Bernus et al. 2022 for "excluded even without assuming d_g dominates", saying that the β translation is ours and that it assumes a massless field.
3. For the tighter number: Wagner et al. 2012 table 3 (Sun) and a lunar-ranging result, with Touboul et al. 2022, presented as **our** combination (R468), with its assumptions.
4. Not Wagner fig. 7, Bergé 2018, or Hees 2018 as joint bounds: each assumes a common d_g* or varies one coupling at a time.

## How sources were read

PDFs from arxiv.org (one from hal.science), text by `pdftotext`, figures rendered where stated. Downloads deleted.

| Source | Read |
|---|---|
| Bernus 2301.01186 | in part (sec. II, III tables I–IV and eqs. 27, 31–33, results table V, conclusion, appendix eqs. A32–A38) |
| Fienga et al. 2211.04881 | passage (table 4; its newer column uses BepiColombo simulations and is not used) |
| Bergé et al. 1712.00483 | in part (main text pages 1–5, supplement opening; figs. 3, 4 seen) |
| Bergé review, HAL hal-04105176 | in part (secs. 6.2, 6.3) |
| Hees 1807.04512 | in part (secs. II, III, V, VI, VII, appendix B; figs. 3, 4 seen) |
| Damour–Donoghue 1007.2790 | in full |
| Damour–Donoghue 1007.2792 | in part (eqs. 3–7, 7.3–7.5, footnotes 16, 19) |
| Wagner 1207.2442 | in part (tables 1–3, secs. 1 (eq. 6 passage), 4; figs. 6, 7 seen) |
| Touboul 2209.15487 | passage (eq. 5) |
| Viswanathan 1710.09167 | in part (sec. 3.4) |
| Williams 1203.2150 | keyword search only here (in part in R468) |
| Lange 2010.06620 | in part (Sun-potential section); upgrades R468's abstract-only reading |
| Peil 1301.6145 | in part (results, eqs. 7, 8) |
| Dzuba–Flambaum 1608.06050 | in part (abstract, introduction, results) |
| Leefer 1607.04956 | in part (text, tables I, II partly) |
| Dent 0805.0318 | in full |
| Minazzoli et al. 1705.05244 | in full |
| Uzan review 2410.07281 | passage (dilaton section) |

## Not read

- Nordtvedt's lunar-ranging dilaton work; Ashby et al. clock analyses: not obtained.
- Hees and Minazzoli 1512.05233 and Minazzoli and Hees 2016: not read (1512.05233 keyword search only).
- Journal versions (arXiv or HAL text used); later ephemeris dilaton fits (for example with INPOP22a or newer) were not searched systematically.
- Papers citing Bernus et al. were not checked for a d_h-type reanalysis. The search was not exhaustive.

## Correction after review (coordinator, 2026-12-25)

**Withdrawn (2026-12-25, after [R479](../R479/review.md)):** the statement that the published planetary-ephemeris fit excludes N4's coupling by 11 to 13 is wrong. The paper's intervals are marginals of a three-parameter fit and cannot be converted into a limit for the two-parameter case: the planetary signal depends on products of the couplings and vanishes when the Sun's total coupling is zero. A test point with the coupling 0.02 gives essentially no ephemeris signal. No printed combined limit for this case was found.

What stays: the paper exists as cited (arXiv:2301.01186, Table V read correctly), the factor √2 between the field normalisations is right, and the other sources are read as stated. The plan's "fails if" is triggered: the two-source argument of [R468](../R468/NOTES.md) is our own combination of published limits, and that is how it must be cited.

**Citation wording in force.** Bernus et al. (Phys. Rev. D 105, 044057, 2022; arXiv:2301.01186) fitted a massless, linearly coupled dilaton to a planetary ephemeris, treating rocky and gaseous bodies (the Sun included) separately and leaving the universal coupling free. They state no limit for the two-parameter case considered here, and their marginal intervals should not be converted into one.
