# R483: review of the STO branch research/n4-solar-free-fall

2026-12-25. Independent hostile reviewer. Head `a068aa92`, base `2fd8b9ec`, read by `git diff` and `git show` only; no file of STO was written or copied. [Check](check.py) (ends `PASS R483`; run it from any directory, it needs the clone).

**Verdict: merge after fixes.** The physics, the code and the numbers in the notes hold. Four places still present the old picture without a note, and two statements in STO-CORR-04 need correcting.

## MUST

1. **docs/bridges.md:50** ("What bridge 2 decides") still says "the field that carries it must have a universal coupling tuned to zero ..." and "a cosmological one needs a switch-off and a tuning". Append: "*Noted (2026-12-25): a switch-off and a tuning are not sufficient; for a long-range unscreened field free fall toward the Sun excludes the tuned coupling (note at N4 in theory.md).*"
2. **docs/correspondence.md:47** ("and a decaying one can, within a window of lifetimes (N9)"). Append inside the same cell: "*Noted (2026-12-25): that window follows from drift and decay alone; for a shift of 10⁻² free fall toward the Sun excludes the coupling it needs, unless an unspecified hidden sector screens the field (note at N4 in theory.md).*"
3. **docs/plan.md:277 (item 4) and :11.** Item 4 says "the products are allowed if d > 0.026, and then N4 asks for a cancellation"; line 11 says "a window remains, at a stated price". Lines 288 and 315 got pointers, these did not. Append to each: "*Noted (2026-12-25): for a linear, long-range, unscreened field this window is closed by free fall toward the Sun (notes at N4 and N10 in theory.md).*"
4. **docs/plan.md:346** says "A frozen quadratic field gives the same shift at BBN and at recombination", the opposite of the new note at N12. Append: "*Noted (2026-12-25): it does not; electron-positron annihilation moves the field (note at N12 in theory.md).*"
5. **FINDINGS.md, STO-CORR-04, composition sentence.** "and a surface term about twice as large would cancel the Sun–Earth difference" is false as written: with the volume term unchanged, a doubled surface term leaves Q_Sun − Q_Earth = −0.022; even with the volume term halved it is −0.005 for the branch's compositions. The crossing needs both changes and the least favourable composition. Corrected: "multiplying the surface term by 1.7 with the volume term halved leaves 2.5 × 10³ for Be–Ti at the least favourable composition, and with the surface term doubled as well as the volume term halved the Sun–Earth difference can cross zero (EUREKA R481, review)". (The loose wording started in my R481 review, "near surface × 2"; read it with these conditions.)
6. **FINDINGS.md, STO-CORR-04, sources.** STO's AGENTS.md asks for an immutable source commit or manifest for transferred results. None is given, and R481 is not committed in EUREKA (the link to its NOTES.md would be dead). Commit and merge the EUREKA records first, then add "EUREKA commit <hash>" to the entry.

## SHOULD

1. docs/theory.md:155 (N4): the "Assumed:" list omits the compositions and the binding model. Add "round-number compositions of Sun, Earth and Moon and Damour and Donoghue's nuclear charges".
2. docs/theory.md:160 (N9): no pointer. Its drift statement stays true; add "*Noted: the coupling such a field needs is bounded by free fall (notes at N4 and N10).*"
3. docs/theory.md:163 (N12, nucleosynthesis): write "For 1 % at recombination (c = 0, C = 0.25)".
4. docs/theory.md:171: "these conditions are not sufficient" drops "linear coupling, α and Yukawa couplings fixed" and the hidden sector; write "under the premises of the note at N4".
5. docs/plan.md:288, :315: "cannot be paid" / "excluded" lack "α and Yukawa couplings fixed"; "see N4" covers it only weakly.
6. proofs/core_numbers.py:451 ("So the full price of a percent-level shift ... is ...") and proofs/quadratic_field.py:51 ("dv_BBN = dv_rec when the field is frozen") are now stale; add a dated line.
7. tests/test_proofs.py, factor-three test: every ratio is linear in `sun_factor`, so it passes whenever the base ratios exceed 3 × 10⁴. It failed under none of my mutations. It does not test compositions or binding. Vary the binding terms or compositions instead, or say in the name that it rescales one difference.
8. STO-CORR-04 says it corrects "N9/N10" although N9 has no note (SHOULD 2).

## Holds

- **Note at theory.md:61 on c:** correct and well placed, after the paragraph on a change common to all masses; consistent with F3 and bridges.md:52. The solar exclusion does not depend on c (the Earth's charge is fitted freely).
- **L15 (theory.md:128):** no note needed now. Its "Higgs-only, d_g = 0" is consistent in Damour and Donoghue's low-energy couplings; it can wait for the owner's choice of c.
- **Notes at N4, N10, the O6 row, the figure, review.md, summary.md, bridges.md:36:** numbers and premises agree with R475's agreed text, R468, R470, R473, R478.
- **N12 numbers:** 1 to 2 %, 7 to 12 %, 27 to 42 % (R463); 1.1 to 1.3, 1.4 to 1.7σ, 2.0 to 2.4σ (R469, R471; rechecked arithmetic). The mass-squared formula is right.
- **Joint fit:** every η is linear in x = g d_q and y = α_Sun d_q; u = d_q² = (y − x)/(Q_Sun − Q_Earth) is a linear combination, hence Gaussian; with u ≥ 0 the threshold (u − û)² / var = 4 + min(û, 0)²/var is right. β = d_q/√2 is right. A brute-force profile gives the same.
- **Docstrings** are true. Small: hydrogen's −0.0017 and 5.5 × 10⁻⁴ could be `q_dm(1, 1)` and `q_me(1, 1)`. Measured values and compositions are typed in and declared.
- **Tables:** no row with a wrong number of cells in theory, plan, bridges, review, summary, correspondence, README, FINDINGS.

## Numbers

| | code | own |
|---|---|---|
| Q_Sun − Q_Earth | −0.02777 | −0.02777 |
| ratios Be-Ti, Be-Al, LLR | 1.28×10⁵, 8.82×10⁴, 1.40×10⁵ | the same |
| beta_hard; beta_joint | 5.34×10⁻⁵; 3.15×10⁻⁵ | the same |
| decaying shift max | 2.04×10⁻⁵ | 2.04×10⁻⁵ |
| N10 floor over beta_hard | 490 | 490 |

## Do the tests fail when a number changes?

The bodies of the new tests were run in memory on altered copies of the text and code (check.py). `test_solar_source_notes` failed for: N4 5→6×10⁻⁵, joint 3→2×10⁻⁵, N10 500→400, 2→3×10⁻⁵, the lunar limit × 1.3, Δχ² 4→9. It passed for: any change in the N12 notes (they are not computed here), the Be-Ti limit × 1.3 (lunar ranging sets beta_hard), solar hydrogen 0.735→0.70 (below the printed precision). Text and code are tied for N4 and N10 only; bridges.md, N12 and FINDINGS are not.

The full pytest suite and CI were not run: that needs a copy of the tree, which was out of bounds, and the EUREKA environment has no pytest.

## Recheck of afe2c769

2026-12-25. Same reviewer; `git diff a068aa92 afe2c769`, read only. Local CI (223 passed, 2 skipped, document built) is as reported by the coordinator, not rerun. check.py's calculations, mutations and table counts, pointed at afe2c769 with the renamed test, give the same results.

**Open MUST items: none. Recommendation: merge, after the EUREKA branch is on main.**

- MUST 1 to 6 are met. FINDINGS now cites EUREKA commit `d6b58fcc`. Its links point to `blob/main`, and that commit is so far only on `origin/research/R480-sto-notes`: the R481 link stays dead until EUREKA is merged.
- SHOULD 1 to 4, 6, 7 and 8 are met (7 by renaming the test and saying what it does not vary).
- No new STO sentence was found to be false or overstated.

Owner's files, SHOULD only:

1. WARIANTY-PL.md, c = 0, "Co zmienić": "nie ma czego dostrajać" can read as "no problem". Write "przy N4 i N10 napisać, że przy tym c nie da się już nic dostroić, więc swobodne spadanie wyklucza ten scenariusz".
2. WARIANTY-PL.md, c = 0, "Zysk": "zmieniają się o około 2 procent" lacks the comparison. Write "różnią się o najwyżej około 2 procent od tego, co STO liczy dziś".
3. PYTANIA-NA-POZNIEJ.md, question 1: "scenariusz jest wykluczony" drops two premises and the size of the change. Write "przy polu działającym liniowo, stałych α i sprzężeniach Yukawy i zmianie, o jakiej mówi N4, scenariusz jest wykluczony".
4. PYTANIA-NA-POZNIEJ.md, question 2: write "To jedyna znana nam luka dla pola, które się rozpada, przy pozostałych założeniach z punktu 1."

The coordinator's recommendation in WARIANTY-PL.md is labelled as such, and no sentence in it was found to be false.
