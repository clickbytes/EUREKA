# R468: N4 against free fall toward the Sun

2026-12-25. One worker, not yet reviewed. [Plan](PLAN.md), [check](check.py). STO read only, by `git show`/`grep` at `1e99ddb4889c7d97223ec4f6ae617697d73b9d93`. No new physics claim, no novelty claim. **Reviewed once by a hostile reader ([R470](../R470/review.md)): the exclusion holds; reading A below is withdrawn as unfair to the text. See the end.**

## Verdict

**(a)** For a linear, unscreened field with fixed charges and range of at least 1 AU, **N4's scenario (2 % shift over Δφ = 1) is excluded**, under either reading of the row. The field is STO's N1 mapping: all fermion masses follow v, α fixed.

| Reading | What it sets | Result |
|---|---|---|
| A, literal: \|d_g*\| < 8.7×10⁻¹¹, d_g* = d_g + 0.093 d_q (d_g = −0.093 d_q) | Earth's charge is then −3.4×10⁻⁴, not zero | MICROSCOPE itself: η(Ti,Pt) = 2.7×10⁻⁸, **3.9×10⁶ times** the limit used in N2 |
| B, charitable: "d_g*" means the Earth's full charge α_E (d_g = −0.081 d_q) | MICROSCOPE satisfied by construction | Toward the Sun (Eöt-Wash Be–Ti): η = 1.6×10⁻⁷ against 1.25×10⁻¹², **1.3×10⁵ in η, 360 in β** |

The sentence "N4 needs \|α\| below 8.7×10⁻¹¹" stays true as a *necessary* condition if α is the Earth's charge. It is not sufficient. The cancellation target "−0.093 (d_h − d_g) to 3.3×10⁻⁸" is wrong at that precision: the Earth's charge in the same paper's formulas is 0.081.

**Not applicable if:** the field's mass is above 1.3×10⁻¹⁸ eV (range below 1 AU; MICROSCOPE still applies below about 3×10⁻¹⁴ eV), the field is screened or its coupling depends on environment, or further couplings (α, separate fermion masses) are tuned. The last contradicts N1. N4 states none of these. It gives no mass or range.

**(b)** The text does not mention the Sun as a source of free fall, Eöt-Wash, or lunar ranging as an equivalence-principle test, in the places searched. N3 does use the Sun's *potential*, with the Earth-source rate. The bridge's N5 table has the Yb⁺/Cs coupling-to-potential bound, which is a Sun-potential test, but does not apply it to N4. Applied to reading B it already excludes N4 by 22 (5 in β).

**(c)** Proposed wording (ours):

> "**N4 (conditional; excluded for a long-range unscreened field).** A 2 % shift of v/Λ with Δφ = 1 requires, from MICROSCOPE, the Earth's charge α_E = d_g + Q_E (d_h − d_g), Q_E ≈ 0.081, to be below 8.7 × 10⁻¹¹. This is not enough: the Sun's charge is then about −0.03 (d_h − d_g), and torsion-balance free fall toward the Sun (Wagner et al. 2012) is violated by about 10⁵ in η. With fixed α and Yukawa couplings, and a range of at least 1 AU without screening, Δu/Δφ must be below about 6 × 10⁻⁵ per reduced Planck mass (N4 takes 2 × 10⁻²)."

N10 ("cancel to about 2×10⁻⁸") and N9 build on N4 and need the same note.

## Part 1: what N4 is

`docs/theory.md:153`, in full:

> "| N4 | A 2 % shift of v/Λ since recombination with a field excursion of one reduced Planck mass needs its universal coupling (Damour and Donoghue's d_g\*) below 8.7 × 10⁻¹¹, a cancellation to 3.3 × 10⁻⁸. | numerical, conditional |"

`docs/bridges.md:36`:

> "**N4 (computed, conditional).** If ln(v/Λ) moved by 0.02 since recombination (the size C-0011 of mass-confusion quotes) while the field moved by Δφ = 1 (reduced Planck units), the universal coupling must satisfy |d_g\*| < 8.7 × 10⁻¹¹: d_g must cancel −0.093 (d_h − d_g) to 3.3 × 10⁻⁸. For Δφ = 0.1, to 3.3 × 10⁻¹⁰. (Damour and Donoghue's dimensionless field is the canonical field divided by √2 reduced Planck masses; their couplings here are d_q = √2 Δ/Δφ.)"

`proofs/core_numbers.py`, `n4_tuning`:

```
D, _ = n2_bound_on_Dq()
d_q = math.sqrt(2) * delta / delta_phi
g_star_max = D / d_q
cancellation = g_star_max / (0.093 * d_q)       # d_g must equal -0.093 d_q to this relative precision
```

- Large coupling: d_q = d_h − d_g = √2 × 0.02 = 0.028 (β = du/d(φ/M) = 0.02, u = ln v/Λ).
- What must be small: d_g*, standing in for the source charge α_E in η = α_E(α_B − α_C). The code takes `alpha_E ~ d_g*` (DD eq. 86).
- What forces it: N2, i.e. MICROSCOPE η(Ti,Pt) (Earth source): |d_q α_E| < 2.47×10⁻¹². Not a clock test.
- Range, mass, screening: not stated in the row. DD's framework is a massless, linear field. N7 to N12 discuss masses near H_rec (about 3×10⁻²⁹ eV) and below, all far longer range than 1 AU.

## Part 2: charges

DD (arXiv:1007.2792), with F_A = A m_amu/m_A ≈ 1:

- (71), (72): α_A = d_g + [(d_m̂ − d_g)Q_m̂ + (d_δm − d_g)Q_δm + (d_me − d_g)Q_me + d_e Q_e]_A
- (73): Q_m̂ = F_A[0.093 − 0.036/A^(1/3) − 0.020 (A−2Z)²/A² − 1.4×10⁻⁴ Z(Z−1)/A^(4/3)]
- (74), (75): Q_δm = F_A 0.0017 (A−2Z)/A; Q_me = F_A 5.5×10⁻⁴ Z/A
- (85) to (87): α_A ≃ d_g* + (d_m̂ − d_g)Q′_m̂ + d_e Q′_e, d_g* = d_g + 0.093(d_m̂ − d_g) + 0.00027 d_e, Q′_m̂ = −0.036/A^(1/3) − 1.4×10⁻⁴ Z(Z−1)/A^(4/3)
- (89): Δa/a = (α_B − α_C) α_E

So α_E = d_g* + d_q Q′_E with Q′_E ≈ −0.011. DD's footnote to eq. 95 drops Q′ in the source ("both are close to the composition-independent part d_g*"). That is fine generically and fails when d_g* is tuned to 10⁻¹⁰. This is where reading A comes from.

With all d_m equal to d_h: α_X = d_g + d_q Q_X, Q = eq. 73 + 74 + 75.

| Body | Q | Note |
|---|---|---|
| H atom | 0.0469 | eq. 64: 0.048 rest mass, −0.0017 (δm), +0.00055 (electron). No binding; eq. 73 must **not** be used at A = 1 |
| He-4 | 0.0706 (0.0483 without binding) | eqs. 73–75; the semi-empirical binding formula is doubtful for A = 4, so both are carried |
| Be | 0.0758 | |
| Al | 0.0810 | |
| Ti | 0.0830 | |
| Fe-56 | 0.0834 | |
| Pt | 0.0858 | |
| SiO₂ / MgO | 0.0799 / 0.0799 | mass-weighted |
| Earth | 0.0810 | 32 % Fe, 68 % SiO₂ (DD's approximation) |
| Moon | 0.0799 | silicate |
| Sun | 0.0533 (0.0477) | H 73.5 %, He 25 %, 1.5 % as O |

Gate: Q_m̂ reproduces Wagner et al. 2012, table 1 (Be, Al, Ti, Pt) to 2×10⁻⁴. The strange quark, if it also follows v, adds nearly the same amount to every nucleon and cancels in differences (not computed for binding).

With α_E = 0: α_X = d_q (Q_X − Q_E). For β = 0.02: α_Sun = −7.9×10⁻⁴, α_Moon = −3.2×10⁻⁵, α_Ti − α_Pt = −8.0×10⁻⁵, α_Be − α_Ti = −2.0×10⁻⁴.

## Part 3: published limits

| Test | Source of gravity | Quoted value (1σ) | Where | Limit used (\|c\| + 2σ) |
|---|---|---|---|---|
| Eöt-Wash Be–Ti | Earth | η = (0.3 ± 1.8)×10⁻¹³ | Schlamminger 2008, arXiv:0712.0607 | — |
| Eöt-Wash Be–Ti | Sun | Δa = (−1.8 ± 2.8)×10⁻¹⁵ m/s², η = (−3.1 ± 4.7)×10⁻¹³ | Wagner 2012, arXiv:1207.2442, table 3 | 1.25×10⁻¹² |
| Eöt-Wash Be–Al | Sun | Δa = (−3.1 ± 2.4)×10⁻¹⁵, η = (−5.2 ± 4.0)×10⁻¹³ | same | 1.32×10⁻¹² |
| Eöt-Wash Be–Ti, Be–Al | galactic dark matter | η = (−4.2 ± 6.2), (−2.4 ± 5.2) ×10⁻⁵ | same | not used (source charge unknown) |
| LLR Earth–Moon | Sun | (−0.8 ± 1.3)×10⁻¹³ | Williams, Turyshev, Boggs, arXiv:1203.2150 | 3.4×10⁻¹³ |
| LLR Earth–Moon | Sun | (−3.8 ± 7.1)×10⁻¹⁴ | Viswanathan et al., arXiv:1710.09167, eq. 5 | 1.8×10⁻¹³ |
| MICROSCOPE Ti–Pt | Earth only | (−1.5 ± 2.3 ± 1.5)×10⁻¹⁵ | Touboul et al., arXiv:2209.15487, eq. 5 | 7.0×10⁻¹⁵ |
| Yb⁺/Cs clocks | Sun's potential | (c²/μ) dμ/dΦ = (7 ± 45)×10⁻⁸ | Lange et al., arXiv:2010.06620 | 9.7×10⁻⁷ |

The solar numbers are in Wagner 2012, not in Schlamminger 2008 (which gives Earth, galactic and space-fixed only; the task's attribution was off). Solar acceleration used by the authors: 5.9×10⁻³ m/s².

## Part 4: comparison (reading B, β = 0.02)

| Test | Predicted | Over the limit, in η | in β | β_max |
|---|---|---|---|---|
| Be–Ti toward Sun: d_q²(Q_Sun − Q_E)(Q_Be − Q_Ti) | +1.6×10⁻⁷ | 1.3×10⁵ | 360 | 5.6×10⁻⁵ |
| Be–Al toward Sun | +1.2×10⁻⁷ | 8.8×10⁴ | 300 | 6.7×10⁻⁵ |
| LLR: −α_Sun α_Moon (Williams) | −2.5×10⁻⁸ | 7.4×10⁴ | 270 | 7.4×10⁻⁵ |
| LLR (Viswanathan) | −2.5×10⁻⁸ | 1.4×10⁵ | 370 | 5.4×10⁻⁵ |
| Clocks, Sun potential: 0.952 d_q α_Sun | −2.1×10⁻⁵ | 22 | 4.7 | 4.3×10⁻³ |

- Helium choice: Be–Ti factor 360 to 390 in β. MgO instead of SiO₂ mantle: no change at the digits shown.
- N4 would need Δφ ≳ 360 M (not 1) for the same 2 % shift.
- Freeing d_g does not help: MICROSCOPE fixes d_g to −Q_E d_q within 8.7×10⁻¹¹, and then the Sun's charge is fixed.

Assumptions: canonical field, linear coupling, range ≥ 1 AU, no screening, same β locally and cosmologically, α and Yukawas fixed, DD charges, composition as above. Self-gravity (Nordtvedt) terms in LLR neglected: the tuned universal coupling is about 3×10⁻⁴.

## Sources and how they were read

| Source | Read |
|---|---|
| STO theory.md rows N2–N4, L15, line 59; bridges.md section 3; core_numbers.py; trace_coupling.py head; plan.md:260–268 | in part (passages) |
| DD arXiv:1007.2792 | in part (PDF text: sections 4, 5 to 7.4, table 1) |
| Schlamminger arXiv:0712.0607 | in part (abstract, results, searched for solar values) |
| Wagner arXiv:1207.2442 | in part (tables 1, 3, section 4) |
| Williams arXiv:1203.2150 | in part (abstract, table 2 and result) |
| Viswanathan arXiv:1710.09167 | in part (section 3) |
| Touboul arXiv:2209.15487 | passage (result) |
| Lange arXiv:2010.06620 | abstract only, through a fetch tool that paraphrased it; numbers match those in core_numbers.py |
| Hofmann and Müller 2018 | not obtained |

## Not checked

- Earth and Sun compositions against a source; DD's fractions and standard solar values are assumed.
- DD's binding coefficients (their nuclear-matter model), and their validity for Be and He.
- Binding terms from the strange quark.
- A dedicated dilaton fit that combines the data sets (for example by Hees, Minazzoli and others); none opened. No prior-art search.
- Short-range or screened versions of N4. N12's quadratic coupling (a different row).
- STO files outside those listed; "not mentioned" rests on keyword searches of theory, bridges, plan, review, summary, correspondence, theory-space, decision-o5, README, FINDINGS and proofs.

## After review (coordinator, 2026-12-25)

The [hostile review](../R470/review.md) tried to break the claim and could not: charges, limits and the Damour–Donoghue equations check out, and the margin (about 10⁵ in η) survives a factor 3 error in the Sun's charge and even the removal of all nuclear-binding dependence (margin still 31 to 150). Confidence: high. Changes that must be made:

1. **Reading A is withdrawn.** STO's own text (`docs/theory.md` L15, `proofs/trace_coupling.py`) already defines the Earth's charge as α_E = d_g + (d_h − d_g)Q_E and treats d_g* as an approximation. So "MICROSCOPE itself is violated" is not a fair reading of the text. What remains from it: the cancellation target should be −Q_E ≈ −0.081, not −0.093.
2. **The finding concerns a coupling linear in the field only.** It does not touch N12's quadratic coupling.

**What N4 is in STO's words:** a necessary condition ("needs its universal coupling … below 8.7 × 10⁻¹¹, a cancellation to 3.3 × 10⁻⁸ | numerical, conditional"). That sentence stays logically true. What the finding contradicts are the places that treat the price as payable: `docs/theory.md` line 181 ("allowed for lifetimes 0.37 Myr to 0.8 Gyr") and line 159 (N10, "the full price of a percent-level shift"). STO applies no free-fall test with the Sun as source anywhere we searched.

**Statement in force.** For a coupling linear in the field, with α and Yukawa couplings fixed, a range of at least the Earth–Sun distance and no screening: tuning the Earth's charge to zero leaves the Sun's charge at about −0.03 (d_h − d_g), because the Sun is hydrogen and helium. Free fall toward the Sun (torsion balance, Wagner et al. 2012; lunar laser ranging) is then exceeded by about 10⁵ in η. The shift per unit field excursion must be below about 6 × 10⁻⁵ per reduced Planck mass, against the 0.02 of N4. N10's floor is excluded by 2 × 10⁵ whatever the excursion. The range escape is closed for STO's own linear cases (N9 and N10 take a mass of H at recombination).

**Not new physics.** Damour and Donoghue's footnote 16 already says the charges of the Earth and the Sun differ.

**Residual doubt.** An environment-dependent effective mass from the unspecified hidden sector of N9 to N11. The binding coefficients are a model; the compositions of the Sun and the Earth were assumed.

**Correction (2026-12-25, session 69).** A newer Be–Al limit toward the Sun (Ross et al. 2026, arXiv:2602.02815) tightens the largest shift per unit excursion to 3.3 × 10⁻⁵ (single limit) and 3.1 × 10⁻⁵ (joint fit). The exclusion is stronger; see [R485](../R485/NOTES.md). Checked in [R489](../R489/review.md).
