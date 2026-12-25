# R347 F01 . One list of corrections for STO

This is a list of proposed changes to the text of the Special Theory of Objectivity (STO), for its author to accept or reject one by one. Nothing has been changed in STO itself. The largest correction is that one printed limit, on how fast a certain ratio of particle masses may be changing, is about one quarter weaker than printed. The other changes mostly narrow sentences that said a little more than had been shown. Matters of taste, such as how the theory should describe itself, are listed separately as choices and are not in the common patch.

STO at commit `27f8d868ed16cc121bd908dd641cb5859611d6a4`. Line numbers are lines of that commit. "Old" and "New" are exact text, written as JSON strings. Evidence IDs are EUREKA IDs.

**Added 2026-12-25 (roadmap 9).** One new error, A26, with its own patch. The choices now have ready text, so nothing has to be written after a yes. C5 and Q1 now have a proposal. See [the additions](#added-on-2026-12-25).

## How to read and answer

Error: the printed sentence or number is wrong; refusing leaves a false statement. Clarification: the sentence is not wrong for an expert but claims or hides something; refusing keeps the risk of being misread. Choice: both answers are defensible. "Closure" is the rule of STO that fixes the energy of empty space from all matter over the whole history of the universe. "Clock limit" is how fast one ratio of mass scales may be changing, as far as atomic clocks can tell. N5, O6 and the like are row labels in STO's own tables.

You can answer in a few words:

1. "Yes to all errors" accepts A1, A3 to A8, A21 and A23 to A26 at once.
2. A20 is an error too, but it adds a new argument, so answer it separately.
3. Clarifications: A2, A9 to A19 and A22, one by one or all together.
4. Closure: "global", "local" or "leave open".
5. Choices C1 to C11 and the question Q1.

The files: accepting all of A gives `common.patch`. Refusing single items means leaving out their lines below.

## Errors: one "yes" accepts them all

### A1 . error . What can never be noticed

The text says a change shared by all matter can never be noticed. It can: timing the orbit of the Moon with an atomic clock would show it. The new sentence limits the claim to the comparisons for which it is true.

If you refuse: STO keeps a sentence that an example shows to be false. Evidence: E-297, E-299; wording of R344 decisions item 3.

- At `docs/theory.md:57`
  - Old: "Observability: time carried by matter can be seen only where scale is broken differently for different kinds of matter."
  - New: "Observability: in a model where only mass scales vary, comparing at one place clocks that do not run on gravity, and the fall of test bodies, reveals a change of scale only if it differs between kinds of matter."

### A3 . error . "Every clock"

"Every clock" is too broad: an orbit is also a clock, and the rule does not hold for it. The new text says which clocks are meant: those made of matter.

If you refuse: STO claims the rule for clocks it was never shown for. Evidence: E-257, E-258, E-261, E-283, E-297.

- At `docs/theory.md:111`
  - Old: "GR is the frozen sector. By S2 every clock ratio drifts as (f_A − f_B) d ln(v/Λ_QCD), so all clock ratios are constant exactly when v/Λ_QCD is frozen."
  - New: "GR is the frozen sector. By S2, with f read as the log-slope of a clock's frequency in v (fixed α and Yukawa couplings, clocks that do not run on gravity), every ratio of matter clocks drifts as (f_A − f_B) d ln(v/Λ_QCD), so all ratios of matter clocks are constant exactly when v/Λ_QCD is frozen."
- At `docs/correspondence.md:30`
  - Old: "then every clock ratio is constant (E7)."
  - New: "then every ratio of matter clocks is constant (E7)."
- At `docs/correspondence.md:38`
  - Old: "E7: then every clock ratio is constant,"
  - New: "E7: then every ratio of matter clocks is constant,"

### A4 . error . What would end the theory

The text says that finding a change would disprove the theory. The theory allows exactly such a change. The new text stops saying that, here and in the summary. It drops the old clause about "a recombination shift without the switch-off".

If you refuse: STO calls its own possible success a failure. Evidence: E-298, E-299 (decision 4).

- At `docs/theory.md:165`
  - Old: "A measurement above these numbers, or a recombination shift without the switch-off, ends O6 as stated."
  - New: "A measurement above these numbers would not by itself end O6: it would be the effect O6 describes, and would replace the bound."
- At `docs/summary.md:52`
  - Old: "- A composition-dependent drift of v/Λ_QCD above the bounds of N2 and N5 (or, once the nuclear clock has measured it, of N6) would rule out O6 as stated. So would a shift since recombination larger than N7 and N8 allow, unless the field that carries it decays."
  - New: "- A drift or a free-fall difference above the bounds of N2 and N5 would not end O6: it would be the effect O6 describes. N7 and N8 limit particular fields; a larger shift since recombination would count against those fields, not against O6."
- At `docs/theory.md:192`
  - Old: "What is refutable is O6 with its numbers (N2, N5)."
  - New: "What can be tested is O6: one number, ln(v/Λ_QCD), behind matter clocks and free fall (S2, S3); N2 and N5 bound it."
- At `docs/theory.md:167`
  - Old: "**O6, the falsifier in one table**"
  - New: "**O6, the bounds in one table**"
- At `proofs/absolute.py:29`
  - Old: "What is refutable is O6 with its numbers."
  - New: "What can be tested is O6, and its numbers bound it."
- At `docs/theory.md:165`
  - Old: "**O6 has a refutable form (N2, N5).**"
  - New: "**O6 has measured bounds (N2, N5).**"
- At `docs/bridges.md:47`
  - Old: "The core of the theory (O6) thus has its refutable form:"
  - New: "The core of the theory (O6) is thus bounded:"

### A5 . error . The clock limit

The printed limit used a processed figure from which two effects had been subtracted, one of the strength of electricity and one of quark masses inside the caesium atom. The theory does not allow either subtraction. Recomputed from the measured frequency ratio the limit is weaker: 1.04 instead of 0.84 (in units of 10^-16 per year).

If you refuse: STO claims a tighter limit than the data give under its own assumptions. Evidence: E-257, E-271, E-301.

- At `docs/theory.md:152`
  - Old: "clocks today < 8.4 × 10⁻¹⁷ per year, quasars"
  - New: "clocks today < 1.04 × 10⁻¹⁶ per year (from the Yb⁺/Cs frequency ratio at fixed α and Yukawa couplings), quasars"
- At `docs/theory.md:153`
  - Old: "far below N5 (8.4 × 10⁻¹⁷ per year)"
  - New: "far below N5 (1.04 × 10⁻¹⁶ per year)"
- At `docs/theory.md:165`
  - Old: "8.4 × 10⁻¹⁷ per year (clocks). The sharpest"
  - New: "1.04 × 10⁻¹⁶ per year (clocks). The sharpest"
- At `docs/theory.md:172`
  - Old: "| drift of ln(v/Λ_QCD) today | 8.4 × 10⁻¹⁷ per year | N5 |"
  - New: "| drift of ln(v/Λ_QCD) today | 1.04 × 10⁻¹⁶ per year | N5 |"
- At `docs/bridges.md:43`
  - Old: "| Yb⁺ against Cs clocks, drift today | < 8.4 × 10⁻¹⁷ per year | same |"
  - New: "| Yb⁺ against Cs clocks, drift today | < 1.04 × 10⁻¹⁶ per year | same; computed from the measured frequency ratio −3.1(3.4) × 10⁻¹⁷ per year at fixed α and Yukawa couplings |"
- At `docs/summary.md:13`
  - Old: "below 8.4 × 10⁻¹⁷ per year (N5)"
  - New: "below 1.04 × 10⁻¹⁶ per year (N5)"

### A6 . error . Numbers about the thorium clock

Arithmetic only: these numbers are calculated from the limit in A5. Accept them together with A5.

If you refuse: They no longer match the limit. Evidence: E-271, E-301.

- At `docs/theory.md:153`
  - Old: "A repeat of that measurement about 3 years later"
  - New: "A repeat of that measurement about 2.4 years later"
- At `docs/theory.md:153`
  - Old: "2.2 × 10⁻¹⁸ per year, 38 times below N5."
  - New: "2.2 × 10⁻¹⁸ per year, 47 times below N5."
- At `docs/theory.md:153`
  - Old: "2.9 and 1.3 times weaker than N5. N6"
  - New: "2.3 and about 1.1 times weaker than N5. N6"
- At `docs/theory.md:153`
  - Old: "3.9 times weaker than N5, and"
  - New: "3.2 times weaker than N5, and"
- At `docs/theory.md:173`
  - Old: "~3 years after the 2024"
  - New: "~2.4 years after the 2024"
- At `docs/theory.md:153`
  - Old: "about 8 to 15 months of span at that cadence"
  - New: "about 7 to 13 months of span (scaled to the new bound, not refitted) at that cadence"
- At `docs/theory.md:173`
  - Old: "about 8 to 15 months of span, see N6"
  - New: "about 7 to 13 months of span (scaled to the new bound, not refitted), see N6"

### A7 . error . Numbers about a simple field

Arithmetic only, from A5. The headline "about 2 millionths" becomes "about 2 to 3 millionths".

If you refuse: They no longer match the limit. Evidence: E-271.

- At `docs/theory.md:154`
  - Old: "cannot shift it by more than about 2 × 10⁻⁶ between"
  - New: "cannot shift it by more than about 2 to 3 × 10⁻⁶ between"
- At `docs/theory.md:154`
  - Old: "the bound is exact: ≤ 1.9 × 10⁻⁶ at"
  - New: "the bound is exact: ≤ 2.3 × 10⁻⁶ at"
- At `docs/theory.md:154`
  - Old: "the estimates are 2.2 × 10⁻⁶ and 1.2 × 10⁻⁶."
  - New: "the estimates are 2.7 × 10⁻⁶ and 1.4 × 10⁻⁶."
- At `docs/theory.md:155`
  - Old: "needs p ≥ 1.29."
  - New: "needs p ≥ 1.26."
- At `docs/theory.md:155`
  - Old: "allows Δ < 2.4 × 10⁻⁴"
  - New: "allows Δ < 3.0 × 10⁻⁴"
- At `docs/theory.md:156`
  - Old: "about 3.7 × 10⁵ and 8 × 10⁸ years"
  - New: "about 3.7 × 10⁵ and 8.2 × 10⁸ years"
- At `docs/theory.md:156`
  - Old: "at most 1.3 × 10⁻⁶"
  - New: "at most 1.4 × 10⁻⁶"
- At `docs/summary.md:13`
  - Old: "allows about 2 × 10⁻⁴"
  - New: "allows about 3 × 10⁻⁴"
- At `docs/theory.md:176`
  - Old: "| any free field | shift since recombination | about 2 × 10⁻⁶ | N7 |"
  - New: "| any free field | shift since recombination | about 2 to 3 × 10⁻⁶ | N7 |"
- At `docs/summary.md:13`
  - Old: "by more than about 2 × 10⁻⁶ since"
  - New: "by more than about 2 to 3 × 10⁻⁶ since"
- At `docs/correspondence.md:47`
  - Old: "above about 2 × 10⁻⁶ (N7)"
  - New: "above about 2 to 3 × 10⁻⁶ (N7)"

### A8 . error . A range of particle masses

Arithmetic only, from A5. One earlier forecast, that this range spans less than a factor of ten, is now just over that in one approximation (see A24).

If you refuse: The printed range no longer matches the limit. Evidence: E-271.

- At `docs/theory.md:159`
  - Old: "**9.3·10⁻³⁰ to 5.1·10⁻²⁹ eV** (a factor 5.5;"
  - New: "**7.4·10⁻³⁰ to 5.1·10⁻²⁹ eV** (a factor 6.9;"
- At `docs/theory.md:159`
  - Old: "(4.0·10⁻³⁰ to 3.4·10⁻²⁹) or ξ = 3 (3.9·10⁻²⁹ to 1.0·10⁻²⁸)"
  - New: "(3.2·10⁻³⁰ to 3.4·10⁻²⁹) or ξ = 3 (3.1·10⁻²⁹ to 1.0·10⁻²⁸)"
- At `docs/theory.md:159`
  - Old: "none for ξ ≥ 7."
  - New: "none for ξ ≥ 8.6."
- At `docs/theory.md:159`
  - Old: "is 0.22 of the bound at the upper edge; the quasar bound holds by a factor 197."
  - New: "is 0.18 of the bound at the upper edge; the quasar bound holds by a factor 128."
- At `docs/decision-o5.md:45`
  - Old: "window 9·10⁻³⁰ to 5·10⁻²⁹ eV"
  - New: "window 7·10⁻³⁰ to 5·10⁻²⁹ eV"

### A21 . error . What would disprove a closed universe

An exactly flat shape of space can never be established by measurement. Among shapes of space only an open one can disprove the claim.

If you refuse: STO names a test that cannot be carried out. Evidence: E-295.

- At `docs/theory.md:185`
  - Old: "Refutable: a measurement establishing flat or open spatial geometry, would end O5 in its global form."
  - New: "Refutable: a secure measurement that the whole space is open (Ω_K > 0) would end O5 in its global form; a flat value can only be approached."
- At `docs/theory.md:195`
  - Old: "Its consequences are refutable: a measured Ω_K ≥ 0,"
  - New: "Its consequences are refutable: a measured Ω_K > 0 (open space),"
- At `docs/correspondence.md:48`
  - Old: "a measured Ω_K ≥ 0 or"
  - New: "a measured Ω_K > 0 (open space) or"

### A23 . error . What today's dark-energy data test

A note says present data on dark energy test the theory. They do not, because the predicted change may come later.

If you refuse: The note claims a test that does not exist. Evidence: E-294, E-295.

- At `docs/decision-o5.md:23`
  - Old: "Both are open to measurement now (Ω_K, w(z))."
  - New: "Only the first is open to measurement now (Ω_K); today's w(z) does not test the second, since the closure allows the change to come later."
- At `docs/decision-o5.md:40`
  - Old: "the w(z) data lean toward the transient"
  - New: "the w(z) data are compatible with the transient but do not test it"

### A24 . error . The programs

The programs that compute the numbers get the corrected input. A dated rescoring of the old forecast is added; the original forecast and its score are not edited.

If you refuse: Text and programs disagree. Evidence: E-301.

Code added beyond the lines below: `CLOCK_E3_CS_DRIFT`, `KAPPA_Q_CS = 0.002` and `drift_bound()` in `proofs/core_numbers.py`, used by `proofs/quadratic_field.py`.

- At `proofs/core_numbers.py:144`
  - Old: "CLOCK_MU_DRIFT = (-8e-18, 36e-18)"
  - New: "CLOCK_E3_CS_DRIFT = (-3.1e-17, 3.4e-17)"
- At `proofs/quadratic_field.py:8`
  - Old: "for any xi in [1, 3], or C needed below 0.1. The result is in QF5 and in the tests."
  - New: "for any xi in [1, 3], or C needed below 0.1. The result is in QF5 and in the tests. The prediction was registered with the clock bound 8.4e-17 per year as input, and its score on that input\nstays. Rescored on 2026-12-24 with the corrected 1.04e-16: the free field (xi = 1.5) window is 0.84 decades; the\nsudden switch xi = 1 gives 1.02, so \"narrower than one decade\" no longer holds there (by 0.02, at dv = 1 percent\nexactly); the union over xi is 1.5 decades, as before above one. Neither kill condition is met."
- At `proofs/quadratic_field.py:30`
  - Old: "by a margin of about 80 or more."
  - New: "by a margin of about 50 or more."
- At `proofs/quadratic_field.py:209`
  - Old: "(top shift 0.070/xi), none for xi = 8.\"\"\""
  - New: "(top shift 0.085/xi), none for xi = 9.\"\"\""
- At `proofs/quadratic_field.py:209`
  - Old: "\"\"\"A window exists for xi up to about 7"
  - New: "\"\"\"A window exists for xi up to about 8.5"
- At `proofs/quadratic_field.py:210`
  - Old: "window(8.0) is None"
  - New: "window(9.0) is None"
- At `proofs/quadratic_field.py:221`
  - Old: "for xi in (1.0, XI_FREE, 2.0, 3.0, 5.0, 7.0):"
  - New: "for xi in (1.0, XI_FREE, 2.0, 3.0, 5.0, 8.0):"
- At `proofs/core_numbers.py:179`
  - Old: "N6's \"about 3 years\""
  - New: "N6's \"about 2.4 years\""
- At `proofs/core_numbers.py:210`
  - Old: "# Three regimes, with the drift bound of N5 (8.4e-17 per year):"
  - New: "# Three regimes, with the drift bound of N5 (1.04e-16 per year):"
- At `proofs/core_numbers.py:211`
  - Old: "at most 1.9e-6\n"
  - New: "at most 2.3e-6\n"
- At `proofs/core_numbers.py:215`
  - Old: "so Delta < 2.2e-6 (an estimate)."
  - New: "so Delta < 2.7e-6 (an estimate)."
- At `proofs/core_numbers.py:216`
  - Old: "so Delta < ~1.2e-6 (an estimate)."
  - New: "so Delta < ~1.4e-6 (an estimate)."
- At `proofs/core_numbers.py:217`
  - Old: "above about 2e-6. A shift of order 1e-2"
  - New: "above about 3e-6. A shift of order 1e-2"
- At `proofs/core_numbers.py:243`
  - Old: "A shift of 1e-2 with motion today on the Hubble time (omega_0 = H0) needs p >= 1.29"
  - New: "A shift of 1e-2 with motion today on the Hubble time (omega_0 = H0) needs p >= 1.26"
- At `proofs/core_numbers.py:244`
  - Old: "faster than a^(-1.29)"
  - New: "faster than a^(-1.26)"
- At `proofs/core_numbers.py:248`
  - Old: "Delta < 2.4e-4: fails"
  - New: "Delta < 3.0e-4: fails"
- At `proofs/core_numbers.py:282`
  - Old: "8.0e8 years; the quasar epoch (z = 2 to 4.2) then sees at most\n# 1.3e-6"
  - New: "8.2e8 years; the quasar epoch (z = 2 to 4.2) then sees at most\n# 1.4e-6"

### A25 . error . The automatic tests

The tests check the old numbers, so they change with them.

If you refuse: Seven tests fail. Evidence: E-301.

- At `tests/test_quadratic_field.py:18`
  - Old: "approx(8.4e-17, rel=0.01)"
  - New: "approx(1.04e-16, rel=0.01)"
- At `tests/test_quadratic_field.py:22`
  - Old: "[(1.0, 4.0e-30, 3.38e-29), (2.0, 1.68e-29, 6.77e-29), (3.0, 3.93e-29, 1.02e-28)]"
  - New: "[(1.0, 3.22e-30, 3.38e-29), (2.0, 1.34e-29, 6.77e-29), (3.0, 3.12e-29, 1.02e-28)]"
- At `tests/test_quadratic_field.py:30`
  - Old: "    # the registered prediction said \"narrower than one decade\": true for each onset factor, not for the union\n    widths = [math.log10(qf.window(x)[1] / qf.window(x)[0]) for x in (1.0, 2.0, 3.0)]\n    assert all(w < 1.0 for w in widths)"
  - New: "    # the registered prediction said \"narrower than one decade\". It was registered with 8.4e-17; rescored with 1.04e-16 it holds for the free\n    # field (xi = 1.5) and for xi = 2 and 3, but not for the sudden switch at xi = 1 (1.02 decades), nor the union\n    widths = [math.log10(qf.window(x)[1] / qf.window(x)[0]) for x in (qf.XI_FREE, 2.0, 3.0)]\n    assert all(w < 1.0 for w in widths)\n    assert 1.0 < math.log10(qf.window(1.0)[1] / qf.window(1.0)[0]) < 1.05"
- At `tests/test_quadratic_field.py:34`
  - Old: "assert 1.3 < union < 1.5"
  - New: "assert 1.4 < union < 1.6"
- At `tests/test_quadratic_field.py:40`
  - Old: "((1.0, 0.145), (2.0, 0.289), (3.0, 0.434))"
  - New: "((1.0, 0.117), (2.0, 0.234), (3.0, 0.351))"
- At `tests/test_quadratic_field.py:45`
  - Old: "assert 1 / 7 < d_hi < 0.5"
  - New: "assert 1 / 9 < d_hi < 0.5"
- At `tests/test_quadratic_field.py:77`
  - Old: "the low edge 4.0e-30 eV is below the free field's 9.3e-30"
  - New: "the low edge 3.2e-30 eV is below the free field's 7.4e-30"
- At `tests/test_quadratic_field.py:68`
  - Old: "# V185 F1: independent root-finder gives 9.265e-30 and 5.077e-29 eV; top shift 0.046; C_min 0.25"
  - New: "# V185 F1: an independent root-finder gave 9.265e-30 eV at the old clock bound; at 1.04e-16 the lower edge is\n    # 7.40e-30 (not re-checked by V185); upper edge 5.077e-29 eV; top shift 0.057; C_min 0.25"
- At `tests/test_quadratic_field.py:70`
  - Old: "approx(9.27e-30, rel=0.02)"
  - New: "approx(7.40e-30, rel=0.02)"
- At `tests/test_quadratic_field.py:72`
  - Old: "approx(0.0461, rel=0.02)"
  - New: "approx(0.0569, rel=0.02)"
- At `tests/test_proofs.py:206`
  - Old: "assert 2.9 < cn.n6_drift_bound(eps, 1.0) / n5 < 3.1        # a repeat ~3 years later reaches N5"
  - New: "assert 2.3 < cn.n6_drift_bound(eps, 1.0) / n5 < 2.5        # a repeat ~2.4 years later reaches N5"
- At `tests/test_proofs.py:208`
  - Old: "assert 35 < n5 / floor < 41                                          # alpha-limited: ~38 times below N5"
  - New: "assert 45 < n5 / floor < 49                                          # alpha-limited: ~47 times below N5"
- At `tests/test_proofs.py:226`
  - Old: "assert 2.3e-4 < attractor < 2.5e-4 "
  - New: "assert 2.9e-4 < attractor < 3.1e-4 "
- At `tests/test_proofs.py:262`
  - Old: "'8.4 × 10⁻¹⁷' (digits"
  - New: "'1.0 × 10⁻¹⁶' (digits"
- At `tests/test_proofs.py:282`
  - Old: "_sci(drift) + \" per year\": (summary, readme),"
  - New: "_sci(drift, 2) + \" per year\": (summary, readme),"
- At `tests/test_proofs.py:216`
  - Old: "assert 1.8e-6 < cn.n7_max_shift(n5, h_rec) < 2.0e-6 "
  - New: "assert 2.2e-6 < cn.n7_max_shift(n5, h_rec) < 2.4e-6 "
- At `tests/test_quadratic_field.py:29`
  - Old: "def test_window_is_under_a_decade_for_each_xi_but_not_for_their_union"
  - New: "def test_window_width_by_xi_and_for_their_union"
- At `tests/test_quadratic_field.py:37`
  - Old: "def test_drift_inside_the_window_is_between_a_seventh_and_half_of_the_bound"
  - New: "def test_drift_at_the_upper_edge_is_between_a_ninth_and_half_of_the_bound"
- At `tests/test_proofs.py:283`
  - Old: "\"about %s since recombination\" % _sci(cn.n7_max_shift(drift, cn.n7_h_rec()), 0): (summary,),   # N7"
  - New: "\"about 2 to %s since recombination\" % _sci(drift / (cn.H0_PER_YEAR * math.sqrt(cn.OMEGA_M)), 0): (summary,),   # N7"
- At `tests/test_proofs.py:293`
  - Old: "expected[\"above about %s (N7)\" % _sci(cn.n7_max_shift(drift, cn.n7_h_rec()), 0)] = (corresp,)"
  - New: "expected[\"above about 2 to %s (N7)\" % _sci(drift / (cn.H0_PER_YEAR * math.sqrt(cn.OMEGA_M)), 0)] = (corresp,)"

## The one error to judge separately

### A20 . error . Why space must be closed

The text claims a result for any kind of matter but cites proofs for two cases only. A short general argument is added. It is not among STO's programs; it was checked by hand (R340 review-sto, R347 review) and by one symbolic check in EUREKA.

If you refuse: The claim stays wider than its cited proofs. Evidence: E-294, E-295; [R340 review](../R340/review-sto.md).

- At `docs/theory.md:185`
  - Old: "**Space must be closed, now for every ordinary fluid (H1 to H6).** Flat and open self-consistent histories do not exist for any −1 < w < 1/3 (H5 exact for flat, H6 numerical for open dust)."
  - New: "**Space must be closed (H1 to H6).** In a uniform universe no finite history that starts expanding, ends contracting and satisfies the closure can be flat or open, for any matter. This follows from an identity that is not among the programs in `proofs/`: from R = 6(ä/a + ȧ²/a² + k/a²), ∫a³R dt = 6[a²ȧ](end minus start) + 6∫a(k − ȧ²) dt, which is negative when k ≤ 0 (at a singularity or a cut the end values are taken as limits), so ⟨R⟩ = 0 is impossible. H5 gives the exact ratio for flat constant-w fluids, H6 the numerical value for open dust."

## Clarifications

### A2 . clarification . What the corrected sentence leaves out

A short note says which change the sentence in A1 does not cover.

If you refuse: A reader may think no such change can ever be seen. Evidence: E-297.

- At `docs/theory.md:58`
  - Old: "\n## What is proved in this repository"
  - New: "\nO6 speaks of differences between kinds of matter. A change common to all masses, measured against the Planck mass, is not a change of units: comparisons between matter clocks cannot see it, but an orbit timed by atomic clocks can.\n\n## What is proved in this repository"

### A9 . clarification . One ignored ingredient

A factor used in the numbers ignores the strange quark. The reader is told how much that matters; the printed numbers are not changed.

If you refuse: Readers do not learn that the limits may be a few per cent weaker. Evidence: E-258, E-271.

- At `docs/bridges.md:37`
  - Old: "(the proton's quark-mass fraction 0.048, DD eq. 64):"
  - New: "(the proton's quark-mass fraction 0.048, DD eq. 64; this counts only the u and d quarks, and with the strange quark, FLAG 2024 fractions 0.093 to 0.109, the factor is about 0.91 to 0.89 and the bounds from clocks and quasars weaken by 5 to 7 %, not included below):"

### A10 . clarification . A "fraction" outside 0 to 1

The text calls f a fraction, so a reader expects 0 to 1. It can lie outside that range.

If you refuse: Risk of being misread. Evidence: E-258, E-261.

- At `docs/theory.md:68`
  - Old: "f the Higgs-made fraction of the mass. One number"
  - New: "f the Higgs-made fraction of the mass (in general the log-slope d ln m/d ln v, which can lie outside 0 to 1). One number"

### A11 . clarification . The time unit of a black hole

The number for a black hole uses a time unit the author picked; the text suggests the theory supplies it.

If you refuse: Risk of being misread. Evidence: E-259.

- At `docs/theory.md:104`
  - Old: "about 8 × 10¹⁵⁵ for a solar mass. |"
  - New: "about 8 × 10¹⁵⁵ for a solar mass. The hole's tick is a chosen reference frequency: O2 does not supply it, since a vacuum hole has zero trace outside the singularity. |"

### A12 . clarification . A missing condition

Two statements are shown only when one particular ratio of mass scales is constant.

If you refuse: The condition stays unstated. Evidence: E-255.

- At `docs/theory.md:116`
  - Old: "For a static perfect fluid d ln N"
  - New: "For a static perfect fluid at constant v/Λ_QCD, d ln N"
- At `docs/theory.md:117`
  - Old: "For a cold star of one species,"
  - New: "For a cold star of one species at constant v/Λ_QCD,"

### A13 . clarification . Gas in a box

For gas in a box the sentence counts the particles but not the box walls. It now says so.

If you refuse: A reader may think two rows of STO disagree. Evidence: E-263.

- At `docs/theory.md:143`
  - Old: "the total number of Compton ticks times h, independent of coordinates. |"
  - New: "the total number of Compton ticks times h, independent of coordinates. For a gas held in a box (flat space, no self-gravity) this counts the particles only: their space integral of −T is E_gas − 3pV, and the walls carry the remaining 3pV beyond their own energy, so the closed box reads its whole energy (E6). |"

### A14 . clarification . A constant held fixed

One constant of nature is held fixed for simplicity; in fact it would shift very slightly.

If you refuse: The premise looks exact when it is not. Evidence: E-256.

- At `docs/theory.md:148`
  - Old: "(their Table 1 reproduced to 0.2 %). |"
  - New: "(their Table 1 reproduced to 0.2 %). At fixed high-energy couplings α would itself move by about 1.9 × 10⁻³ of the relative change of v (one loop, good to some tens of per cent), so fixed α is a good but not an exact premise. |"

### A15 . clarification . Radiation

Radiation is treated in a simplified way that another row of STO says is not exact. The size of the effect was not computed.

If you refuse: The two rows stay in tension without a word. Evidence: E-260.

- At `docs/theory.md:89`
  - Old: "The closed self-consistent history is insensitive to radiation. |"
  - New: "The closed self-consistent history is insensitive to radiation. Radiation is taken as traceless here and in C3; by A3 an interacting plasma has a trace, and its effect is not computed. |"

### A16 . clarification . Duration without matter

Read as a claim about all duration, including that of orbits and black holes, the sentence is a definition, or else doubtful.

If you refuse: A reader may take it as a proved result. Evidence: E-283, E-285.

- At `docs/theory.md:53`
  - Old: "Open for fields in a quantum state |"
  - New: "Open for fields in a quantum state. If \"objective duration\" is meant for all duration, gravity's included, it is a definition, or else doubtful, and not a result |"

### A17 . clarification . The top quark mass

The quoted mass of the heaviest quark was measured in a way that differs from the quantity the formula needs.

If you refuse: A comparison looks more direct than it is. Evidence: E-300.

- At `docs/theory.md:78`
  - Old: "at the measured 172.57 GeV, λ(M_Pl) = −0.0103."
  - New: "at 172.57 GeV (the average of direct measurements, which is not the same quantity as the pole mass; the pole mass from cross sections is 172.4 ± 0.7 GeV), λ(M_Pl) = −0.0103."

### A18 . clarification . A missing condition on a sign

A statement about a plus or minus sign was shown only for matter whose pressure is not too high.

If you refuse: It is claimed for more than was shown. Evidence: E-295.

- At `docs/theory.md:42`
  - Old: "the residual Λ is negative for fluids (C3, H7)"
  - New: "the residual Λ is negative for fluids with p ≤ ρ/3 (C3, H7)"
- At `docs/theory.md:184`
  - Old: "It is negative for fluids. With a light scalar"
  - New: "It is negative for fluids with p ≤ ρ/3. With a light scalar"
- At `docs/decision-o5.md:15`
  - Old: "negative for fluids (C3, Avelino 2014)"
  - New: "negative for fluids with p ≤ ρ/3 (C3, Avelino 2014)"
- At `docs/theory.md:183`
  - Old: "Fluids give a negative residual (Avelino; H7)."
  - New: "Fluids with p ≤ ρ/3 give a negative residual (Avelino; H7)."

### A19 . clarification . Tests nobody can finish

Two ways of disproving the theory are logical but no finite observation can complete them.

If you refuse: They look like present-day tests. Evidence: E-295, E-299.

- At `docs/theory.md:184`
  - Old: "would refute the global form.\n"
  - New: "would refute the global form, although no present observation can show this.\n"
- At `docs/decision-o5.md:17`
  - Old: "a universe that does not recollapse |"
  - New: "a universe that does not recollapse (the last two cannot be shown by any finite record) |"

### A22 . clarification . "No model has been found"

That is too strong: an artificial model can be constructed. What is missing is a natural one.

If you refuse: STO understates what is known. Evidence: E-290, E-291.

- At `docs/theory.md:196`
  - Old: "No model of today's acceleration that satisfies the global version has been found. H10's scalar is not one:"
  - New: "No natural model of today's acceleration that satisfies the global version has been found. A history with one ordinary scalar field that satisfies it and matches today can be written down, but its potential is read off from that history (EUREKA R336, not in this repository); a straight-line potential cannot do it in a uniform closed universe with radiation, dust and that one non-interacting field, today's measured matter share and curvature of at most 0.0031 (EUREKA R335; Ferreira and Avelino reported this first). H10's scalar is not such a model:"

## The closure: pick one (a choice)

Global form: the energy of empty space is fully fixed by history. It explains the value in principle, but needs a universe that is finite and will collapse; finding that space is open would disprove it. Local form: one free number stays. It is harder to disprove and explains less. EUREKA recommends local; an AI note in STO (`docs/decision-o5.md`, marked there as not the author's) recommends global. Apply `global.patch` or `local.patch` after `common.patch`. If you refuse both, STO stays undecided, which is what it says today. Evidence: E-293, E-295, E-299 (decision 2).

### B-global . choice (`global.patch`)

- At `docs/theory.md:42`
  - Old: "Which of the two the theory takes is the open choice of O5. With the global one, space must be closed"
  - New: "The theory takes the global one as its O5, a choice of principle and not a result of data. With it, space must be closed"
- At `docs/theory.md:56`
  - Old: "| O5 | Closure: the vacuum curvature is fixed by the history of matter, Λ = κ⟨T⟩/4. |"
  - New: "| O5 | Closure (global form): the vacuum curvature is fixed by the history of matter, Λ = κ⟨T⟩/4. |"
- At `docs/theory.md:195`
  - Old: "The global choice is proposed to the author, not adopted (C5)."
  - New: "The theory adopts the global form (C5)."
- At `docs/theory.md:199`
  - Old: "global or local. Laid out for the author in [decision-o5.md](decision-o5.md); not decided."
  - New: "global. The local form is not part of the theory; both are laid out in [decision-o5.md](decision-o5.md)."
- At `docs/summary.md:14`
  - Old: "- **One open choice (O5).**"
  - New: "- **The closure (O5): global form.**"
- At `docs/summary.md:14`
  - Old: "The choice is laid out in [decision-o5.md](decision-o5.md) and belongs to the author."
  - New: "The theory takes the global form, as a choice of principle; both forms are laid out in [decision-o5.md](decision-o5.md)."
- At `docs/summary.md:34`
  - Old: "The closure, with its one open choice, ΔΛ = 0 (global) or free (local) (C5):"
  - New: "The closure, in the global form ΔΛ = 0 (the local form has ΔΛ free) (C5):"
- At `docs/decision-o5.md:3`
  - Old: "**For the author. Nothing in the repository adopts either form until the author chooses.**"
  - New: "**Status: the theory takes the global form. The comparison below is kept as its record.**"
- At `README.md:35`
  - Old: "It has one open choice, the form of the closure for Λ ([O5](docs/decision-o5.md))."
  - New: "Its closure for Λ is taken in the global form ([O5](docs/decision-o5.md))."
- At `README.md:58`
  - Old: "| ⚖ open choice (O5) | C5, E4 |"
  - New: "| global form taken (O5) | C5, E4 |"
- At `README.md:118`
  - Old: "the principle, what follows, the open choice, how it can fail"
  - New: "the principle, what follows, the form of the closure, how it can fail"
- At `README.md:122`
  - Old: "the one open choice, global or local, laid out for the author"
  - New: "the form of the closure, global or local"
- At `README.md:203`
  - Old: "5  the one open choice"
  - New: "5  the form of the closure"
- At `docs/correspondence.md:27`
  - Old: "the choice of form is **open**"
  - New: "the theory takes the global form"
- At `docs/correspondence.md:63`
  - Old: "which holds is **open** |"
  - New: "the theory takes the global form, which excludes them; whether the world is like that is not shown |"
- At `README.md:78`
  - Old: "| open (the author's choice) |"
  - New: "| global form taken |"
- At `docs/decision-o5.md:56`
  - Old: "The decision is the author's. Until it is made, the theory keeps both forms and marks every result that depends on the global one."
  - New: "Status: global form taken (see the top)."
- At `docs/decision-o5.md:40`
  - Old: " The fork remains the author's."
  - New: ""
- At `docs/bridges.md:88`
  - Old: "So the principle does not decide, and the choice is recorded as open."
  - New: "So the principle does not decide; the theory takes the global form as a choice (status of 2026-12-24)."

### B-local . choice (`local.patch`)

- At `docs/theory.md:42`
  - Old: "Which of the two the theory takes is the open choice of O5. With the global one, space must be closed"
  - New: "The theory takes the local one as its base, and keeps the global one (ΔΛ = 0) as a named optional hypothesis; the local form does not explain the value of Λ. Under the optional hypothesis, space must be closed"
- At `docs/theory.md:56`
  - Old: "| O5 | Closure: the vacuum curvature is fixed by the history of matter, Λ = κ⟨T⟩/4. |"
  - New: "| O5 | Closure (local form): Λ = κ⟨T⟩/4 + ΔΛ with ΔΛ a free constant. Optional hypothesis: ΔΛ = 0, the vacuum curvature fixed by the history of matter. |"
- At `docs/theory.md:195`
  - Old: "The global choice is proposed to the author, not adopted (C5)."
  - New: "The theory takes the local form; the global one is its optional hypothesis (C5), with one test today: the whole space is not open."
- At `docs/theory.md:199`
  - Old: "global or local. Laid out for the author in [decision-o5.md](decision-o5.md); not decided."
  - New: "local as the base, global as a named option. Both are laid out in [decision-o5.md](decision-o5.md)."
- At `docs/summary.md:14`
  - Old: "- **One open choice (O5).**"
  - New: "- **The closure (O5): local form, global form optional.**"
- At `docs/summary.md:14`
  - Old: "The choice is laid out in [decision-o5.md](decision-o5.md) and belongs to the author."
  - New: "The theory takes the local form as its base and keeps ΔΛ = 0 as a named optional hypothesis; both are laid out in [decision-o5.md](decision-o5.md)."
- At `docs/summary.md:34`
  - Old: "The closure, with its one open choice, ΔΛ = 0 (global) or free (local) (C5):"
  - New: "The closure, with ΔΛ free (local, the base) or ΔΛ = 0 (global, optional) (C5):"
- At `docs/decision-o5.md:3`
  - Old: "**For the author. Nothing in the repository adopts either form until the author chooses.**"
  - New: "**Status: the theory takes the local form as its base and keeps the global form as a named optional hypothesis. The comparison below is kept as its record; its recommendation was not followed.**"
- At `README.md:35`
  - Old: "It has one open choice, the form of the closure for Λ ([O5](docs/decision-o5.md))."
  - New: "Its closure for Λ is taken in the local form, with the global form as an optional hypothesis ([O5](docs/decision-o5.md))."
- At `README.md:58`
  - Old: "| ⚖ open choice (O5) | C5, E4 |"
  - New: "| local form taken; global optional (O5) | C5, E4 |"
- At `README.md:118`
  - Old: "the principle, what follows, the open choice, how it can fail"
  - New: "the principle, what follows, the form of the closure, how it can fail"
- At `README.md:122`
  - Old: "the one open choice, global or local, laid out for the author"
  - New: "the form of the closure, local with an optional global form"
- At `README.md:203`
  - Old: "5  the one open choice"
  - New: "5  the form of the closure"
- At `docs/correspondence.md:27`
  - Old: "the choice of form is **open**"
  - New: "the theory takes the local form; the global one is optional"
- At `docs/correspondence.md:63`
  - Old: "which holds is **open** |"
  - New: "the theory takes the local form, which allows them; whether the world is like that is not shown |"
- At `README.md:78`
  - Old: "| open (the author's choice) |"
  - New: "| local form taken; global optional |"
- At `docs/decision-o5.md:56`
  - Old: "The decision is the author's. Until it is made, the theory keeps both forms and marks every result that depends on the global one."
  - New: "Status: local form taken (see the top); results that depend on the global one stay marked."
- At `docs/decision-o5.md:40`
  - Old: " The fork remains the author's."
  - New: ""
- At `docs/theory.md:56`
  - Old: "**derived under global sequestering**"
  - New: "For the optional hypothesis: **derived under global sequestering**"
- At `docs/theory.md:185`
  - Old: "would end O5 in its global form"
  - New: "would end the optional hypothesis ΔΛ = 0"
- At `docs/bridges.md:88`
  - Old: "So the principle does not decide, and the choice is recorded as open."
  - New: "So the principle does not decide; the theory takes the local form as its base and the global one as an optional hypothesis (status of 2026-12-24)."

## Choices, not in the common patch

Nothing changes if you leave a choice unanswered. Exact text for each recommended answer is in [choices.patch](../R350/choices.patch), explained in [R350](../R350/NOTES.md). Where that text differs from the table, the patch wins, because it was reviewed later.

| ID | Place in STO | The question in plain words | What changes with your answer | Evidence |
|---|---|---|---|---|
| C1 | `docs/theory.md:6` | How should STO describe itself? | Recommended: "a way of putting known physics together, plus one extra hypothesis you can leave out". It sounds smaller than "a theory". | E-298, E-299 (decision 1) |
| C2 | `docs/theory.md:54` (O3) | Where does the size of things come from? | Recommended: "from the masses written into the equations, and from the way force strengths change with energy, which includes the strong nuclear force". Keeping "two sources" is a simplification. | E-298, E-299 (decision 5) |
| C3 | `docs/theory.md:46` | One constant (the strength of electricity) is kept fixed although STO's own rule dislikes fixed things. Say so? | Recommended: say that this is an open point. (Corrected 2026-12-25: "applied only to ratios of masses" was too wide. The rule is applied only to two ratios of mass scales, v/M_Pl and Lambda_QCD/M_Pl; the Yukawa couplings are ratios of masses too and are held fixed.) The other way is to let it vary. | E-299 (decision 6) |
| C4 | `docs/theory.md:81` | Does matter that fell into a black hole still count in the closure? | Recommended: write "not decided". "No" fits STO's way of counting time best. | E-293, E-299 (decision 7) |
| C5 | `docs/theory.md:151` (N4), `docs/bridges.md:36` | Two parts of STO use unit sizes that differ by about 1.41. Which was meant? | Recommended since 2026-12-25: keep the words and print 8.7 x 10^-11 and 3.3 x 10^-8. N10 becomes about 2 x 10^-8 in any case: its own two formulas use different units, so this is a slip in a number and not a matter of memory. Patch: [c5.patch](../R350/c5.patch). | E-253, E-271, E-305 |
| C6 | `docs/bridges.md:37` | Add three more measurements to the table of limits? | Methanol in a distant galaxy, a natural nuclear reactor (Oklo), and the helium made after the Big Bang (conditional; it allows changes between about -0.35 % and +0.7 % at about 2 standard deviations). | E-264, E-270 |
| C7 | `docs/theory.md:55` (O4) | A condition on the Higgs particle: must both halves hold exactly at the highest energy, only near it, or only the first half? | The exact reading disagrees with today's data; the others are about 2 standard deviations off. | E-300 |
| C8 | `docs/theory.md:58` | Print the number from tracking the Moon, (-2.5 +- 4.8) x 10^-15 per year, with its assumptions? | Readers see how well the shared change of A1 is limited. It restates a known limit. | E-297 |
| C9 | postulates | Add an extra assumption that data could prove wrong? | Recommended: add none. | E-300 |
| C10 | `docs/theory.md:165` | Say what WOULD count against the two-origin mass model? Proposed text: "What would count against the two-origin model is a set of detected clock drifts or free-fall differences that one d ln(v/Λ_QCD), with the log-slopes of E7 and the differences of S2 and S3, cannot explain. A drift of α would break the premise of the model." | Without it STO names no result of this kind. With it, the author names one. | E-299 (decision 4) |
| C11 | `docs/theory.md`, after N1 | Should STO name a field theory as an example of its two-origin model? | Recommended: name it only as an example, not part of STO: "Example, not part of STO: a light scalar coupled to the Higgs mass term (Piazza and Pospelov 2010) gives this model up to a shift of alpha of about 0.24 % of that of v/Lambda_QCD (from Dent, Stern and Wetterich 2008); a gluon-coupled scalar gives a shift of similar size and opposite sign. For the Higgs-coupled case, a drift visible to present clocks needs fine-tuning." Leaving it out is also defensible. It would change N1's "alpha fixed" to "fixed up to about 0.2-0.3 %", and it gives no new test of STO. | E-303 |

## One question to the author

| ID | Place | Question | Evidence |
|---|---|---|---|
| Q1 | `docs/theory.md:137` (H12) | In a model where the universe bounces, two forms of the closure rule stop being the same. Which is meant: zero average curvature, or Lambda = kappa<T>/4? Proposed since 2026-12-25: Lambda = kappa<T>/4, if the bounce belongs to gravity and depends on neither of the two global quantities of the source theory, and if matter loops give a small part of the Planck mass. That premise is assumed. Text in [R349](../R349/NOTES.md), F05. | E-295, E-304 |

## Where notes conflict, and which wording wins

| Subject | Earlier | Wins |
|---|---|---|
| O6 sentence | R342 F05 and R343: "among clocks and bodies made of matter ..." (false, the Moon is matter) | decisions.md item 3 (A1) |
| Clock limit | T00: about 1.0, or 1.1 x 10^-16 with the strange quark | R346: 1.04 x 10^-16 with STO's factor 0.048 (A5). With the strange quark, 1.09 to 1.11 (R316); told in A9, not printed as the limit |
| "A measurement above the bounds ends O6" | T03: it would show what O6 describes | T03 with decision 4 (A4) |
| Global closure | T00: a straight-line potential "does not seem to fit"; a worked history is needed first | T02: it fails, and a history exists (A22) |
| Which closure | decision-o5.md in STO: global | no winner here: two patches. EUREKA recommends local (T02, decision 2) |
| Least lifetime of a closed universe | T00: 2900 billion years at curvature 0.001 | T02: 22,000 billion at 0.0031 (other premises). Neither is patched into STO |
| Helium | first T00 text: "several standard deviations" | corrected T00: at least 3, conditional (C6) |
| Largest shift seen at quasar epoch (N9) | 1.3 x 10^-6 | 1.4 x 10^-6 at the new limit (A7) |

## Proposals left out on purpose

- A sharper H8 (R340): nobody has checked the step.
- Offered results (link between v and Lambda, root u*, gas clock, map of limits, drift ceiling), the independence premise and the missing-law list: additions, not corrections.
- Figures (`docs/figures/*.svg`) are not patched; rerun `tools/figures.py` after accepting A5. STO's dated logs (`docs/plan.md`, `docs/review.md`) are not rewritten.
- N5's potential row becomes 9.6 x 10^-7 instead of 1.0 x 10^-6 by the same method (hand arithmetic, outside R346's targets); not patched.
- Note T00: that Kaloper and Padilla conclude after their eq. 47 that a large old universe needs closed space. STO's text near line 185 already speaks of their conclusion.
- Note T00: that the limit of H8 does not apply to a straight-line potential. H8 already states its assumption.
- Note T01: whether matter clocks and gravity clocks keep the same time. A research question, not a correction.
- `docs/plan.md` (lines 259, 275, 342) keeps the old mass window, and SIRA notes M180 and M182 keep drifts computed from the old limit. They are dated records.

## Added on 2026-12-25

### A26 . error (superseded input) . The thorium clock

STO says that a thorium clock is about ten thousand times more sensitive to its one drift than an atomic clock, and gives times and limits based on that. It quoted its source correctly. One input of that source has since been revised, even in sign, and a study of November 2026 could not determine it reliably in its model. The size and the sign of the sensitivity are therefore not established today.

If you refuse: STO keeps a waiting time and a limit that rest on an outdated number. Evidence: E-307. Old and new sentences: [R352](../R352/NOTES.md). Patch: [a26.patch](../R352/a26.patch), applied last.

### What the author no longer has to remember

- C5: answered for N10, proposed for N4.
- Q1: proposed, under a named premise.

### Order of the patches

**Superseded on 2026-12-25 (E-377).** The order below works only for the local closure. Use one of the single patches in [R422](../R422/NOTES.md).

`common.patch`, then `global.patch` or `local.patch`, then [c5.patch](../R350/c5.patch), [choices.patch](../R350/choices.patch) and [a26.patch](../R352/a26.patch) (after `global.patch`: [a26-global.patch](../R352/a26-global.patch); after `common.patch` alone: [a26-common.patch](../R352/a26-common.patch)). None of them is applied to STO.

### The price of "global" (decision on the closure)

The global form needs a history of finite 4-volume. In the simple uniform models we checked this means a beginning and an end. A bounce that replaces every end makes the history repeat, and the rule is then not defined. The one exception found is time closed into a circle. Kaloper and Padilla already required a finite history. The local form does not need this, but it has a free constant and so does not predict Lambda. Evidence: E-308, [R353](../R353/NOTES.md).
