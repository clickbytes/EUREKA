# R352 · What measurement could test STO's mass model first? · notes

2026-12-25. [Plan](PLAN.md) · [sources](sources.md) · [check](check.py) · [run](RUN-001.md). STO at `27f8d868`, read only. No novelty claim. Corrected after [review](review.md) and [second review](review-2.md); the corrected text is not reviewed again.

## Summary

1. No thorium-229 drift limit over months or years was found in the sources opened; the frequency ratio to strontium is known to 1.06 × 10⁻¹², and its repeatability is about 10⁻¹³ over months.
2. The sensitivity of thorium to quark masses is not established: published estimates run from about 10⁴ to 1.5 × 10⁵, the sign depends on a sensitivity to α whose published value changed from −8200 to +5900, and a November 2026 study finds that its own model cannot reliably determine the enhancement.
3. STO's K_q = −1.19 × 10⁴ is quoted correctly but rests on a superseded input; a correction to N6 and O6 is proposed below, not applied.
4. With one unknown drift u, a thorium drift alone tests nothing unless its sensitivity is bounded; two ratios with calculable sensitivities (caesium/Sr and a molecular vibration/Sr, predicted ratio 2.00) give a cleaner test, but the molecular side is about 500 times too imprecise.
5. Any such test is a test of the known "only v/Λ_QCD moves" model, not of STO's own content.

## Premises

- P1. Two-origin model: Yukawas fixed, so m_q and m_e follow v. u = d ln(v/Λ_QCD)/dt, linear and slow.
- P2. α fixed (|u| < 1.04 × 10⁻¹⁶ per year, R346), or α moving as a = c u: c = +0.0024 portal, −0.0031 gluon (R348; bounds 1.02 and 1.07 × 10⁻¹⁶).
- P3. s = 0.048 (quark part of the proton mass). Caesium quark coefficient 0.002.
- P4. Λ is the low-energy strong scale. The strange-quark response of thorium is unknown; written K_s and set to 0 in numbers.

## Three different "quark sensitivities" (keep apart)

- **At fixed Λ:** K_q = ∂ln(f_Th/Λ)/∂ln m_q, u and d quarks only. This is what nuclear papers quote.
- **In m_q/Λ:** the same number, because f_Th/Λ is dimensionless, provided m_s/Λ and α are held. So d ln f_Th = (1 − K_q − K_s) d ln Λ + K_q d ln m_q + K_s d ln m_s at fixed α.
- **In v/Λ against an optical clock:** f_Sr ∝ m_e α^2.06, and m_e also follows v. So

  d ln(f_Th/f_Sr) = (K_q + K_s − 1) d ln(v/Λ) + (K_α − 2.06) d ln α.

  The "−1" is the electron mass. It is irrelevant at |K| ~ 10⁴ and decisive if K_q + K_s is near 1. In optical/optical ratios m_e cancels exactly (reduced-mass effects aside).

## F01 · Literature (only what was opened)

**Measurements of thorium-229.**

| Quantity | Value | Source | Depth |
|---|---|---|---|
| f_Th/f_Sr, CaF₂ at 150 K | 4.707072615078(5), about 1.06 × 10⁻¹²; systematics "explored in future studies" | Zhang et al., arXiv:2406.18719 | passages |
| Reproducibility at 195 K, two crystals, four months | 280 Hz (1.4 × 10⁻¹³); "no systematic drift" against Sr; no slope or limit quoted in the passages read | Ooi et al., arXiv:2507.01180 | passages |
| Same, journal version, seven months | 220 Hz (1.1 × 10⁻¹³) | Nature, by search summary only | **not opened**; not used |
| Drift of f_Th/f_Yb+ over about 23 h | (2 ± 4) × 10⁻¹⁴ per day | Toscani De Col et al., arXiv:2606.04997v2 | passages |

The 23 h slope gives, by our arithmetic (|c| + 2σ), u < 4 × 10⁻¹⁵ per year at K = 10⁴ and 2 × 10⁻¹⁶ at K = 1.5 × 10⁵. It is not competitive unless K is at the top of the range. The authors name reproducibility as the limit for longer spans.

**Sensitivity to α (K_α).**

| K_α | Source | Note |
|---|---|---|
| −(0.82 ± 0.25) × 10⁴ | Fadeev, Berengut, Flambaum, arXiv:2007.00408 | assumes constant nuclear density |
| +5900 ± 2300 | Beeks et al., arXiv:2407.17300 | drops that assumption; says octupole shape still matters |
| typically 10⁴ to 10⁵ in size | Caputo et al., arXiv:2407.17526 | magnitude estimate |
| not reliably determinable in their model | Baruch et al., arXiv:2611.21807 (Nov 2026) | hexadecapole and surface terms unconstrained |

**Sensitivity to quark mass (K_q).**

| K_q | Source | Note |
|---|---|---|
| 1.5 × 10⁵ | Flambaum and Wiringa, arXiv:0807.4943 | extrapolated from light nuclei; quotes 0.4 and 0.7 × 10⁵ from earlier work; strange quark left out |
| K_q = 1.45 (K_α − 1) | Fadeev, Berengut, Flambaum, arXiv:2112.13195, using the binding-energy coefficient −1.45 | gives +8.6 × 10³ with K_α = 5900, and −1.19 × 10⁴ with −8200 |
| 10⁴ to 10⁵ | review arXiv:2606.26600 | citing others |

The spread is a factor of about 17 in size, the sign is not fixed, and no published lower bound on |K_q + K_s| was found. Caputo et al. judge an enhancement near one unlikely (fine tuning needed in their model) but say it cannot be ruled out. None of the K_q values includes the strange quark.

**STO's −1.19 × 10⁴** is in Table I of the paper STO cites (Fadeev, Berengut, Flambaum, arXiv:2112.13195; journal Phys. Rev. C 105, L051303, not opened): ²²⁹Th, 8 eV, ΔE_C = −67 keV, K_α = −0.82 × 10⁴, K_q = −1.19 × 10⁴, both with 13 % from the charge radius, and about 25 % for the constant-density ansatz. STO quotes it correctly. Its eq. (5) is K_q = 1.45 (K_α − 1), from f = ΔE_C + E_S and δE_S/E_S = −1.45 δm_q/m_q. The K_α used is from the same authors' arXiv:2007.00408 and has since been revised.

**How much that formula can bear.** It applies a whole-binding-energy coefficient to a small difference between two states, although arXiv:0807.4943 gives a different one for the spin-orbit part (−0.22). It also holds ΔE_C fixed when m_q moves, although the same paper gives δr/r ≈ 0.3 δm_q/m_q. Our estimate (suggested by review 1, not from a paper) with that radius term: K_q ≈ 1.15 K_α − 1.45, about −9 × 10³ or +7 × 10³.

**A source that should not be used as printed.** Flambaum and Mansour, arXiv:2508.07266, eq. (35), give δω/ω ≈ 0.6 × 10⁴ (δα/α − 7 δΛ/Λ + 1.5 δm_q/m_q). Dimensional analysis requires the Λ coefficient to be 1 − 1.5 × 0.6 × 10⁴, not −7 × 0.6 × 10⁴. Their eqs. (28) to (30) keep only the nucleon and pion mass terms, so eq. (30) adds to 6.4 instead of 1; this may be the reason (our reading).

**Not reached:** journal versions of Ooi et al. and of Fadeev et al. (2020, 2022); Zhang's later systematics; any multi-year Th series. Searches were a handful of web and arXiv queries, not a survey.

## F02 · Largest drift allowed today (per year)

Each row is (coefficient) × (bound on u). α term included.

| Ratio | α fixed | Portal | Gluon |
|---|---|---|---|
| Th/Sr, \|K\| = 8.6 × 10³ | 8.9 × 10⁻¹³ | 8.7 × 10⁻¹³ | 9.1 × 10⁻¹³ |
| Th/Sr, \|K\| = 1.19 × 10⁴ | 1.24 × 10⁻¹² | 1.22 × 10⁻¹² | 1.27 × 10⁻¹² |
| Th/Sr, \|K\| = 1.5 × 10⁵ | 1.6 × 10⁻¹¹ | 1.5 × 10⁻¹¹ | 1.6 × 10⁻¹¹ |
| Cs/Sr: 0.954 u + 2.77 a | 9.9 × 10⁻¹⁷ | 9.8 × 10⁻¹⁷ | 1.01 × 10⁻¹⁶ |
| vibration/Sr: 0.476 u − 0.06 a | 5.0 × 10⁻¹⁷ | 4.9 × 10⁻¹⁷ | 5.1 × 10⁻¹⁷ |

Vibration: ω ∝ m_e α² (m_e/M)^½, harmonic approximation, M counted like a proton mass. These are ceilings, not predictions of a nonzero drift. If K_q + K_s is near 1, the Th/Sr ceiling is only the α term, (K_α − 2.06)|c| u, and zero with α fixed.

## F03 · Break-even

Central value zero, 2σ. To beat u = 1.04 × 10⁻¹⁶ the 1σ drift error of Th/Sr must be below |K| × 5.2 × 10⁻¹⁷ per year, K = K_q + K_s − 1 (α fixed). This compares upper bounds, not precision: the present bound includes a central value, and its 1σ in u is 3.5 × 10⁻¹⁷. To match that precision the thorium 1σ must be below |K| × 3.5 × 10⁻¹⁷ per year, and the times below become 1.5 times longer. Time column: two separate points with 1.4 × 10⁻¹³ each, σ = √2 × 1.4 × 10⁻¹³ / T.

| \|K\| | needed σ per year | T |
|---|---|---|
| 1.5 × 10⁵ | 7.8 × 10⁻¹² | about 10 days |
| 1.19 × 10⁴ | 6.2 × 10⁻¹³ | 4 months |
| 8.6 × 10³ | 4.5 × 10⁻¹³ | 5 months |
| 100 (partial cancellation) | 5.2 × 10⁻¹⁵ | 38 years |
| 1 | 5.2 × 10⁻¹⁷ | not reachable this way |

- The times are an optimistic illustration, not a forecast: two separate points, each with the full quoted error taken as the whole error. A trend fitted over one span is weaker. STO's N6 gives 2.4 × 10⁻¹⁶ per year for the existing four months at |K| = 1.19 × 10⁴, which does not reach the bound. No systematic budget is published in what we read, and the feedback-loop clock reports about 5 × 10⁻¹³ between runs on different days in its own setup.
- With |K| = 1.5 × 10⁵ the existing data might already beat the clock bound. No drift fit is published, so this is **not** a result.
- With α moving, the Th/Sr α term must be subtracted using E3/E2 (1.8(2.5) × 10⁻¹⁹ per year, R348). At |K_α| ~ 6000 that adds about 4 × 10⁻¹⁵ per year of noise, negligible unless |K| ≲ 100.

## F04 · Can the model fail?

**The simplest test needs one ratio: two optical clocks.** For them s = 0 and m_e cancels. With α fixed their ratio cannot drift; in the portal or gluon examples α drifts as a = c u, and the ratio must follow it. A detected drift therefore contradicts P1 and P2 with no unknown and no second clock. The E3/E2 result, 1.8(2.5) × 10⁻¹⁹ per year, is such a test and is passed. A single drift in Th/Sr or Cs/Sr above the F02 ceiling conflicts with the earlier caesium data, not by itself with the model.

**Condition (proved here from P1) for ratios with s ≠ 0.** D_i = s_i u + t_i a for each ratio. With α fixed, n ratios give n − 1 conditions D_i/s_i = D_j/s_j. With a free, three ratios give one: det[s, t, D] = 0. Here s = (K_q + K_s − 1, 0.954, 0.476) and t = (K_α − 2.06, 2.77, −0.06).

- **One thorium drift and an unknown K is no test.** K absorbs it.
- **Th against Cs needs K.** Contradiction at n σ: |D_Th − K u| > n √(σ_Th² + K²σ_u² + u²σ_K²).
- **One formula, used in the text and in the check.** u is the value from the other ratio, and the error of K acts on the prediction K u: √(σ_Th² + K²σ_u² + u²σ_K²). K is the central value.
- **Required knowledge of K.** With f = σ_K/|K|, a null thorium drift can contradict a u found elsewhere at n σ only if n f < 1. K_α = 5900 ± 2300 alone has f = 0.39, so it can never do so at 3σ; 5σ needs f < 0.2. A large thorium drift can still contradict a small u, because the error of K multiplies the small u. This linear treatment does not cover an unknown sign of K.
- **What one-sided bounds do.** An upper bound K_max lets a large Th drift contradict a null elsewhere. A lower bound K_min > 0 lets a null Th contradict a detected Cs/Sr drift. With cancellation allowed, K_min = 0.
- **Cleaner pair (proved here).** Cs/Sr ÷ vib/Sr = 2 (1 + κ/(1 − s)) = 2.004 at α fixed: no nuclear-clock input. It ranges from 1.97 (κ = −0.016) to 2.02 (κ = 0.009). With a ≠ 0, D_Cs − 2.004 D_vib = 2.89 a, fixed by E3/E2.

**Smallest detection that tests something.** A new result counts only if it differs from the value of u given by the other ratio by more than n combined errors: |D/K − u₀| > n √(σ_u² + f²u₀² + σ_D²/K²). Against today's E3/Cs, u₀ = 3.2 × 10⁻¹⁷ and σ_u = 3.5 × 10⁻¹⁷ (R348, α fixed), with a perfect new measurement (σ_D = 0):

| n, f | D/K contradicts if below | or above |
|---|---|---|
| 3, 0 | −7.3 × 10⁻¹⁷ | 1.37 × 10⁻¹⁶ |
| 5, 0 | −1.4 × 10⁻¹⁶ | 2.1 × 10⁻¹⁶ |
| 3, 0.39 | −8.0 × 10⁻¹⁷ | 1.44 × 10⁻¹⁶ |
| 5, 0.15 | −1.4 × 10⁻¹⁶ | 2.1 × 10⁻¹⁶ |

At K = +8600 the first row reads: a Th/Sr drift below −6.3 × 10⁻¹³ or above +1.18 × 10⁻¹² per year (K taken as exact, which is not the case today).

- Two drifts both compatible with zero test nothing.
- A 5σ molecular measurement at the ceiling needs σ ≈ 1 × 10⁻¹⁷ per year. The best molecular limit opened is d ln(m_e/m_p)/dt = (0.30 ± 1.0) × 10⁻¹⁴ per year (KRb, arXiv:1908.08722). In u that is 1σ ≈ 1.05 × 10⁻¹⁴ against 2.1 × 10⁻¹⁷ needed: about 500 times short (about 200 against the 2σ break-even).
- A contradiction would refute P1 to P4 together (another constant moves, a Yukawa moves, the drift is not linear, or an input is wrong). It would not single out a premise.

**This is the known model.** "Only v/Λ moves" is the Standard Model with a drifting v; R348 gives field theories for it. E7 and S2 are how STO writes it. A failed test counts against that model and so against what STO assumes, not against a relation that is STO's own.

## F05 · For the author

**Proposed text for C10** (a proposal; four sentences):

> What would count against the two-origin mass model is a set of detected clock drifts or free-fall differences that no single d ln(v/Λ_QCD) explains, using E7, S2 and S3 and each clock's calculated nuclear sensitivities. A detected drift of α would count against the premise that α is fixed. One thorium-229 drift by itself tests nothing while the sign and size of its nuclear sensitivity are not established. This tests the known assumption that only v/Λ_QCD moves, not anything particular to this theory.

For the author, outside the C10 text: a variant with a Higgs-portal or gluon coupling (R348) allows a very small α drift, about 0.002 to 0.003 of u. The second sentence is about STO's premise (N1), not about every field theory behind it.

## Proposed correction A26 (superseded input)

Not applied. STO at `27f8d868`, read only. STO quotes Fadeev et al. correctly; their K_q was computed from a K_α that has since been revised. The new text gives no new firm value. check.py verifies that each old passage occurs exactly once at the pinned commit. Changed after [review 3](review-3.md).

**Patches** (not applied). The passages below quote the pinned text. The patches carry the same changes on the text after common.patch, which already moved "3 years" to 2.4, "38 times" to 47 and the N5 limit to 1.04 × 10⁻¹⁶.

- [a26.patch](a26.patch): applies after common, local, c5 and choices.
- [a26-common.patch](a26-common.patch): applies after common alone. One patch cannot do both, because c5.patch changes other words in the same two long lines (theory.md O6, summary.md "One new observable").

### docs/theory.md, "Different" (line 31)

Old:
> at equal fractional precision the ²²⁹Th nuclear clock is about 10⁴ times more sensitive to it than an atomic clock

New:
> the ²²⁹Th nuclear clock is expected to be much more sensitive to it than an atomic clock at equal fractional precision, by a factor not yet established

### docs/theory.md, N6 (line 153)

Old:
> responds to v/Λ_QCD with K_q = −1.19 × 10⁴.

New:
> responds to v/Λ_QCD with a coefficient K_q whose sign and size are not established. The value used below, K_q = −1.19 × 10⁴ (Fadeev, Berengut and Flambaum, arXiv:2112.13195, Table I), was computed from K_α = −0.82 × 10⁴, since revised (Beeks et al., arXiv:2407.17300: 5900(2300); Baruch et al., arXiv:2611.21807: not reliably determined in their model); published estimates of |K_q| run from about 10⁴ to 1.5 × 10⁵, without the strange quark.

Old:
> A repeat of that measurement about 3 years later reaches N5's drift bound, provided its systematic uncertainty, which the authors have not yet given, stays at that level.

New:
> With the superseded value, a repeat of that measurement about 3 years later would reach N5's drift bound, provided its systematic uncertainty, which the authors have not yet given, stays at that level; this time and the span for a trend fit given next scale as 1/|K_q| and are not established.

Old:
> At 10⁻¹⁵ the limit is the present bound on the drift of α (K_α = −0.82 × 10⁴): 2.2 × 10⁻¹⁸ per year, 38 times below N5.

New:
> At 10⁻¹⁵, if |K_α| is of order 10³ or more, the limit is set by the present bound on the drift of α times |K_α/K_q|; neither coefficient is established, so no figure is given (the superseded pair gave 2.2 × 10⁻¹⁸ per year).

Old:
> **Follow-up 2026-12-16 (SIRA B108, corrected the same day):**

New:
> All trend bounds and ratios to N5 in the follow-up below use the superseded K_q and scale as 1/|K_q|, and whether a longer baseline is needed depends on it. **Follow-up 2026-12-16 (SIRA B108, corrected the same day):**

Old:
> about 10 times below the 2.2 × 10⁻¹⁸ per year used above; this does not change any bound, since it stays far below N5

New:
> about 5 times below the α limit used above (6.8 × 10⁻¹⁹ against 3.2 × 10⁻¹⁸ per year at 2σ); the converted limit on v/Λ_QCD scales as |K_α/K_q| and stays below N5 unless |K_q| is much smaller than |K_α|

### docs/theory.md, O6 (line 165)

Old:
> its frequency responds to v/Λ_QCD with K_q = −1.19 × 10⁴ (Fadeev, Berengut and Flambaum 2021, read), so at equal precision it is about 10⁴ times more sensitive than an atomic clock, mixed with α through K_α = −0.82 × 10⁴.

New:
> its frequency is expected to respond to v/Λ_QCD far more strongly than an atomic clock's, mixed with α; the sign and size of both coefficients are not established (K_q = −1.19 × 10⁴ of Fadeev, Berengut and Flambaum 2021 rests on a K_α since revised).

### docs/theory.md, falsifier table (line 173)

Old:
> reaches N5 with a single-point repeat ~3 years after the 2024 measurement (a trend fit to a series needs about 8 to 15 months of span, see N6); at 10⁻¹⁵, limited by α to 2.2 × 10⁻¹⁸ per year

New:
> time to reach N5 not established: it scales as 1/abs(K_q), and the sign and size of K_q are not established (see N6)

### docs/summary.md, "One new observable" (line 13)

Old:
> The ²²⁹Th nuclear clock is about 10⁴ times more sensitive (N6).

New:
> The ²²⁹Th nuclear clock is expected to be much more sensitive, by a factor not yet established (N6).

### Other places

- docs/summary.md line 52, README.md line 35, docs/bridges.md line 150, docs/correspondence.md: no coefficient, no change.
- docs/plan.md (lines 260 to 273) and docs/review.md: dated records. Do not rewrite; add one dated line saying that the K_α behind the recorded K_q has been revised.
- proofs/core_numbers.py, TH_KQ and TH_KALPHA, and the two N6 assertions in tests/test_proofs.py: keep the arithmetic, mark the inputs "superseded; sign and size not established".

**One question for a clock or nuclear physicist.** Is there any measurement or calculation that fixes the sign of the quark-mass sensitivity of the thorium-229 transition and bounds |K_q + K_s| away from zero, independently of the drift one wants to test, and which observable would do it?

## Corrected after review

- **Source of K_q = −1.19 × 10⁴.** The first version said it was not found in the cited paper. Wrong paper was searched: it is in Table I of arXiv:2112.13195 (opened again here, confirmed with eq. 5). arXiv:2007.00408 is the α-only paper.
- **Time column.** It was presented without saying that it compares bounds, not precision, and that a trend fit is much weaker than two points.
- **Error of K.** The text's formula and the code differed (the code put the error on the new value). Both now use the formula above; the rows with f > 0 changed.
- **Molecules.** "About a thousand times short" mixed μ with the vibration ratio; it is about 500.
- **Missing test.** Two optical clocks test the model alone (zero drift with α fixed).
- **C10.** It relied on E7, S2 and S3 without nuclear sensitivities and pointed to "field-theory examples" that are not STO's.
- **Smaller.** The November 2026 finding is limited to its model; Caputo et al.'s remark added; the model behind eq. (5) questioned; κ range goes up to 2.02; a check.py assertion tested the wrong condition.
- **Not accepted:** review 1's figures "about 3 × 10⁻¹⁸ per year and 27 times" for N6's α floor. The floor is |K_α| × (α limit) / |K_q|, so a smaller |K_α| cannot raise it. With 5900 and the same relation (K_q = 8.6 × 10³) it stays 2.2 × 10⁻¹⁸; with K_q held at 1.19 × 10⁴ it falls to 1.6 × 10⁻¹⁸. No figure is proposed for STO.

## Weakest steps

1. K_q = 1.45 (K_α − 1) is one model (a single bulk binding-energy coefficient, no spin-orbit part, no strange quark); it is used only to show where STO's number comes from and how the sign follows K_α.
2. The literature search was short. A lower bound on |K| may exist in work not opened.
3. The time estimates in F03.
