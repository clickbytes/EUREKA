# R352 review 3: section A26

2026-12-25. Final check. Read: corrected NOTES, STO `27f8d868` (the quoted lines and `proofs/core_numbers.py`). External papers not opened.

## The scaling claim: OK

`n6_alpha_floor` is |K_α| a / |K_q| with a = |1.0| + 2 × 1.1 = 3.2 × 10⁻¹⁸ per year (Lange et al. 2021), which gives 2.2 × 10⁻¹⁸. So it scales as |K_α/K_q|. Exactly it is |K_α - 2.06| a / |K_q + K_s - 1|, which is the same for large coefficients.

## Findings

**1. ERROR (E3/E2 sentence).** The α limit used above is 3.2 × 10⁻¹⁸. The number 2.2 × 10⁻¹⁸ is the converted limit on v/Λ_QCD. The new limit 1.8(2.5) × 10⁻¹⁹ is 6.8 × 10⁻¹⁹ at 2σ, about 5 times below, not 10. New text:

> about 5 times below the α limit used above (6.8 × 10⁻¹⁹ against 3.2 × 10⁻¹⁸ per year at 2σ); the converted limit on v/Λ_QCD scales as |K_α/K_q| and stays below N5 unless |K_q| is much smaller than |K_α|

**2. GAP (N6, second change).** The next sentence of N6 ("8 to 15 months of span") also rests on the old K_q and is not covered. New text:

> With the superseded value, a repeat of that measurement about 3 years later would reach N5's drift bound, provided its systematic uncertainty, which the authors have not yet given, stays at that level; this time and the span for a trend fit given next scale as 1/|K_q| and are not established.

**3. GAP (follow-up prefix).** "N6's expectation of a longer baseline stands" holds only for the old K_q. New text:

> All trend bounds and ratios to N5 in the follow-up below use the superseded K_q and scale as 1/|K_q|, and whether a longer baseline is needed depends on it. **Follow-up 2026-12-16 (SIRA B108, corrected the same day):**

**4. WORDING (10⁻¹⁵ sentence).** The α term is the limit only if |K_α| is large (well above a few hundred at three years). New text:

> At 10⁻¹⁵, if |K_α| is of order 10³ or more, the limit is set by the present bound on the drift of α times |K_α/K_q|; neither coefficient is established, so no figure is given (the superseded pair gave 2.2 × 10⁻¹⁸ per year).

**5. WORDING (N6, first change).** The listed estimates reach 1.5 × 10⁵. Replace "run from about 10⁴ to 10⁵" with "run from about 10⁴ to 1.5 × 10⁵".

## OK

"Different" (line 31), O6, the falsifier table row, `summary.md` line 13, and the handling of dated records and code. "Expected to be much more sensitive" is not too strong: it does not claim an established factor.

## Verdict

A26 can be offered after fix 1; fixes 2 to 5 are recommended. It stays a proposal and is not applied.
