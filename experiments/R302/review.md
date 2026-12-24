# R302 · D5 · independent review

2026-12-24. [Plan](PLAN.md) · [notes](NOTES.md) · [cards](../../translation/D5.json) · [check](check.py).

I derived the five responses before opening the cards, notes and check. My derivation used the plan and the brief, and took the electron following v and the proton share fp as given. `check.py` prints `PASS R302`. `tools/translation.py` raised no ValueError; it reported a stale `translation/D1.md`.

## Own derivation

| Quantity | (v, Λ) |
|---|---|
| Rydberg energy, infinite nucleus | (1, 0) |
| Bohr radius, infinite nucleus | (−1, 0) |
| fine / gross structure | (0, 0) |
| H hyperfine / Rydberg | (1−fp+kg, −(1−fp)−kg) |
| m_e/m_p | (1−fp, −(1−fp)) |

These agree with the cards. The reduced-mass terms on the cards are correct. All sum rules hold.

## Findings

1. **ERROR, D5-05 status.** The card has a dimensionless row that moves (m_e/m_p, 1−fp). Under the status precedence this is RESPONDS, not REWRITTEN. Fix: `"status":"RESPONDS"`. Keep E3 and P1 in `why` as the restatement of the Compton relation.
2. **ERROR, D5-03 formula.** The formula is α⁴m_e/32. The response row and `check.py` use m_r. Fix: write `\frac{\alpha^4 m_r}{32}` and say m_r in the objective text and in F03 step 2.
3. **ERROR, D5-03 status.** S4 does not state the splitting or α²/16. It is a statement about masses aΛ+bv. The notes' own observation 1 says these mass statements do not carry over to spectral lines. Fix: `"status":"SILENT"`. In `why`: "The ratio to the gross structure is fixed because both scale with the reduced mass at fixed α. STO has no fine-structure law."
4. **GAP, all cards.** `silent_on` is missing. Add the texts in the verdict table.
5. **GAP, notes observation 3.** The papers have now been read. Replace it with the N5 text below.
6. **GAP, D5-04 and F04.** For heavy atoms kg is not only the g-factor. The nuclear radius also depends on quark masses. Dinh et al. 2009 (arXiv:0903.2090, Table II) give for Cs: g-factor 0.009, radius −0.007, total 0.002. Fix: define kg as the response of the whole nuclear factor (moment and size).
7. **OK.** D5-01, D5-02 and D5-04 are RESPONDS. D5-02 (a m_p) and D5-05 (m_e/m_p) are one observable, as the notes say.

## E7

STO E7 (theory.md): "every clock ratio drifts as (f_A − f_B) d ln(v/Λ_QCD)". S2 defines f as the Higgs-made fraction of a mass. The E7 proof in `proofs/correspondence.py` takes the clock ratio to be a mass ratio m_A/m_B. It therefore proves the claim for clocks that read a rest mass (Compton clocks, E6). It does not cover transition clocks. For H hyperfine against optical the coefficient is 1−fp+kg. The difference of the two atoms' mass fractions is not that number.

This is a result stated more widely than it is proved. The algebra is not wrong. The word "every" is wrong if f keeps its S2 meaning. A transition frequency is a difference of two masses. The formula holds again if f is the log-slope of that difference, K = ∂ln ν/∂ln v at fixed Λ. K need not be a mass fraction or lie in [0, 1].

The second half of E7 survives at fixed α and Yukawas. If v/Λ is frozen, every dimensionless ratio is constant. The converse needs one pair with different slopes, and such pairs exist.

Suggested transfer wording: "every ratio of rest masses drifts as (f_A − f_B) d ln(v/Λ); a ratio of clock frequencies drifts as (K_A − K_B) d ln(v/Λ), K the log-slope of the frequency." The same caution applies to the summary line "one difference, f_A − f_B" where it covers clock ratios and free fall together: the field is the same, the coefficient need not be.

## N5

**What STO computes** (`proofs/core_numbers.py`): bound = (|central| + 2σ)/(1 − 0.048).

- Drift: (8 + 2·36)·10⁻¹⁸ / 0.952 = 8.4·10⁻¹⁷ per year.
- Potential: (7 + 2·45)·10⁻⁸ / 0.952 = 1.02·10⁻⁶.

STO applies no Cs g-factor and no relativistic correction of its own. Its input is Lange et al.'s limit on μ = m_p/m_e, not the raw Yb⁺/Cs ratio.

**What Lange et al. did** (arXiv:2010.06620, opened). They measured d ln(ν_E3/ν_Cs) = −3.1(3.4)·10⁻¹⁷ per year. To get μ they removed the α part with their E3/E2 ratio. They also removed the Cs quark-mass part, κ_q d ln X_q = 0.14(9)·10⁻¹⁶ per year, taken from Guéna et al. 2012 (not opened here). So the g-factor is not forgotten. But it was subtracted with X_q = m_q/Λ treated as independent of μ.

**Why that matters here.** With fixed Yukawas, X_q and μ both follow v/Λ. One variable is left:

d ln(ν_E3/ν_Cs) = κ_α d ln α − (1 − fp + κ_Cs) d ln(v/Λ).

κ_Cs is 0.002 (Dinh et al. 2009) or 0.009 without the radius term (Flambaum and Tedesco 2006, nucl-th/0601050, opened). The sensitivity to α is κ_α = −8.78, from the −5.95 and 2.83 quoted in these papers and in Lange et al. (the −5.95 is memory).

| Input, two-origin model | Bound on drift, per year |
|---|---|
| STO N5 as it stands | 8.4·10⁻¹⁷ |
| α held fixed: (3.1 + 6.8)/(0.954) | 1.04·10⁻¹⁶ |
| α part removed with 1.0(1.1)·10⁻¹⁸: (2.22 + 7.07)/0.954 | 9.7·10⁻¹⁷ |

Using κ_Cs = 0.009 changes these by under 1 %. So the g-factor coefficient itself hardly matters. The difference comes from the subtraction of an independent X_q drift. N5 looks too strong by about 15 to 25 %. The order of magnitude is unchanged.

The potential bound changes little: κ_Cs times Lange's d ln X_q/dΦ is about −4·10⁻⁹, against an error of 45·10⁻⁸. L9 is therefore unaffected.

**Limits.** This is a hand recombination of published values, errors in quadrature, correlations ignored. It is not a refit. Numbers in N6, N7, N8 and N12 that use the drift bound would shift by a similar factor; I did not rerun them. A side check: Flambaum and Tedesco's proton exponents 0.037 + 0.011 add to the 0.048 used by STO.

## Verdicts

| Card | Final status | silent_on | Pass 1 | Pass 2 |
|---|---|---|---|---|
| D5-01 | RESPONDS | the Coulomb–Schrödinger level law and the value of ħ | accept after fix 4 | accept |
| D5-02 | RESPONDS | the quantum ground state that fixes a = 1/(αm_r) | accept after fix 4 | accept |
| D5-03 | SILENT | the Dirac fine-structure law and the factor α²/16 | accept after fixes 2, 3, 4 | accept after fix 2 |
| D5-04 | RESPONDS | the hyperfine law and the nuclear moment and size, with their dependence on quark masses and Λ | accept after fix 4 | accept after fix 6 |
| D5-05 | RESPONDS | the quantum rule that gives a rest mass the frequency mc²/ħ, the value of ħ, and Compton scattering | accept after fixes 1, 4 | accept |

The weakest step is D5-03: whether constancy of a ratio counts as a restatement. A coordinator who accepts S4 by analogy would keep REWRITTEN.
