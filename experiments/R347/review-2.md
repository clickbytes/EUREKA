# R347 . second review: F03 numbers, the N12 prediction, readability of LIST

2026-12-24. STO at `27f8d868`, read only. Own standalone script (own H(z), onset and bisection; STO's code was read for formulas and inputs, not imported). Not blind: NOTES F03 was on screen before the script ran. STO's tests were not rerun. No git writes; only this file written in the repository.

## 1. Numbers, clock bound 8.4e-17 to 1.04e-16 per year

Verdict: **OK**. Every N6, N7, N8 and N12 entry in the NOTES table is reproduced.

| Item | 8.40e-17 | 1.038e-16 |
|---|---|---|
| N6 repeat, years; alpha floor below N5 | 3.00; 38 | 2.43; 47 |
| N6 Ooi trend bounds over N5 | 2.86, 1.31, 3.93 | 2.31, 1.06, 3.18 |
| N7 exact; two estimates | 1.89e-6; 2.17e-6, about 1.2e-6 | 2.34e-6; 2.68e-6, about 1.4e-6 |
| N8 needed p; attractor | 1.29; 2.4e-4 | 1.26; 3.0e-4 |
| N12 xi = 1.5, eV (decades) | 9.27e-30 to 5.08e-29 (0.74) | 7.40e-30 to 5.08e-29 (0.84) |
| N12 xi = 1; xi = 3 (decades) | 0.93; 0.41 | 1.02; 0.51 |
| drift at upper edge (1.5); quasar margin | 0.22; 197 | 0.18; 128 |
| no window from xi about | 6.9 | 8.55 |

## 2. The registered prediction

**Where and what.** SIRA `research/graph.json`, node M179, line 2157 (commit `4016394`, 2026-12-16 14:10, before the computation):

> "A window exists, narrower than one decade in m, with its lower edge set by the clock bound and its upper edge by onset after recombination; the energy condition forces C >= 0.1 (C of order one); at the clock edge the predicted drift is within a factor 3 of the N5 bound, so the window is testable. Kill: no window for any xi in [1, 3], or C needed below 0.1."

STO repeats it, shortened, at `proofs/quadratic_field.py:5-8`. Conditions, from the node's question (line 2156): dv = C phi^2/(2 M_Pl^2); onset xi H = m, **xi 1 to 3**; **dv_rec near 1 percent**; N5 **"8.4e-17 per year, today"** written in; quasar bound 5.3e-6; onset after recombination; field energy at most about 3 percent.

**Does it fail at xi = 1?** With the new bound the xi = 1 width is 1.021 decades, so yes for that row, at exactly 1 percent. Three limits on that statement:

- The kill conditions are **not** met. A window exists and C is about 0.11 or more. The width clause was never a kill condition.
- xi = 1 is a sudden-switch approximation. STO's own QF6 gives xi = 1.5 for the free field (0.84 decades), and N12 says 1 and 3 "only bracket it".
- The registration does not say "for each xi". The union over xi 1 to 3 was already 1.4 decades with the old input (now 1.50). "Held" was a per-xi reading; SIRA's own audit of 2026-12-16 says so (line 2159).

**Failed prediction, corrected input, or both?** Both, stated in order. The registered question fixed 8.4e-17, so the record "scored on its registered input" stays as written and is not edited. That input was wrong, so a dated rescore follows: with 1.04e-16 the width clause no longer holds at xi = 1. "The prediction was falsified" is too strong (a calculation changed, no measurement, no kill condition). "Only the input changed" is too weak (a written clause is now untrue for part of the registered range).

**How fragile is 1.02?** The excess over one decade is 0.021, a factor 1.05 in the bound or in dv. Width = 1 at a bound of 9.88e-17.

| Change | xi = 1 width, decades |
|---|---|
| bound 1.038 / 1.040 (rounding) | 1.021 / 1.022 |
| bound 1.03 / 1.06 (caesium coefficient, range as given to me; source not opened) | 1.018 / 1.031 |
| bound 1.09 / 1.11 (with strange quark) | 1.044 / 1.052 |
| bound 8.4 (old input) | 0.925 |
| dv 0.9 / 1.05 / 1.1 percent | 1.069 / 0.999 / 0.978 |
| z_rec 1060 instead of 1100 | 0.995 |
| clock bound at 1 sigma (6.8e-17) | 0.83 |

Rounding and caesium do not move the verdict. The meaning of "near 1 percent" and the choice of z_rec do. So **WORDING**: say "about one decade", not a clean failure.

NOTES summary item 4 and F03: **WORDING**. "one of its three switch models" miscounts (rows are xi = 1, 1.5, 2, 3, and 1.5 is not a switch model). Replace the last clause of summary item 4 with: "one clause of a registered prediction (the mass window is narrower than one decade) is now just untrue, at 1.02 decades, in the sudden-switch approximation xi = 1; it still holds for the free field, and the prediction's own failure conditions are not met."

`common.patch`, `proofs/quadratic_field.py` docstring (and the same New string in LIST A24), **WORDING**. Replace "With the clock bound of 1.04e-16 per year the xi = 1 window is 1.02 decades wide, so "narrower than one decade" holds for xi = 1.5, 2 and 3 only." with:

```
The prediction was registered with the clock bound 8.4e-17 per year as input. Rescored with the corrected 1.04e-16:
the free field (xi = 1.5) window is 0.84 decades; the sudden switch xi = 1 gives 1.02, so "narrower than one decade"
no longer holds there (by 0.02, at dv = 1 percent exactly); the union over xi is 1.5 decades, as before above one.
Neither kill condition is met.
```

LIST A25, **WORDING**: add after "It still holds for the free field (xi = 1.5).": "The prediction was made with the old limit as its input; this is a rescoring after a corrected input, and its own failure conditions are not met."

## 3. Left stale by the patches

- **ERROR.** `docs/decision-o5.md:45` still reads "window 9·10⁻³⁰ to 5·10⁻²⁹ eV" after common+global. New: "window 7·10⁻³⁰ to 5·10⁻²⁹ eV".
- **ERROR.** `docs/theory.md` N6 row and the O6 table (patched line 175 area) pair the new "2.4 years" with the old "about 8 to 15 months of span". The span scales as bound^(-2/3): new text "about 7 to 13 months of span" in both places. NOTES says it was left as printed; it should not be.
- **WORDING.** `docs/theory.md:159` "none for ξ ≥ 9" is true but loose; the cut is at 8.55. New: "none for ξ ≥ 8.6".
- **WORDING.** `tests/test_quadratic_field.py`: two names are now false. `test_window_is_under_a_decade_for_each_xi_but_not_for_their_union` to `test_window_width_by_xi_and_for_their_union`; `test_drift_inside_the_window_is_between_a_seventh_and_half_of_the_bound` to `test_drift_at_the_upper_edge_is_between_a_ninth_and_half_of_the_bound`.
- Not patched by design, worth one line under "left out": `docs/plan.md` (lines 259, 275, 342) keeps the old window; SIRA notes M180 and M182 keep drifts computed from 8.4e-17.

## 4. LIST.md read without physics training

**GAP.** I could accept A9, A19, A23 and A25 on the reason line, with effort. I could check A24 and the number swaps only as "a program says so". The rest I could not accept or reject:

| Items | Why not |
|---|---|
| all | No "what happens if I say no". Error and clarification are not defined. |
| A1 to A3 | "scale", "matter clocks", "change common to all masses" undefined. |
| A5 to A8 | "two corrections taken out that the model does not allow" names neither, nor why. "N5", "N12" unexplained. |
| A10, A11, A13 to A18, A20, A22 | The reason uses the terms it should explain (log-slope, trace, pole mass, closure). |
| A21 | Readable, but "flat", "open", "global form" undefined. |
| B-global, B-local | No reason line at all. Nowhere says what the two forms claim or cost. This is the biggest decision. |
| C2 to C9, Q1 | Symbols and no consequence; C5 gives numbers with no subject; C9 "a bet that data can lose" is private shorthand. |

Add under the introduction:

> "Error: the printed sentence or number is wrong; rejecting it leaves a false statement. Clarification: the sentence is not wrong for an expert but claims or hides something; rejecting it keeps the risk of being misread. Choice: both answers are defensible. 'Closure' is the theory's rule fixing the empty-space energy from all matter over the whole history of the universe. 'Clock limit' is how fast one mass ratio may be changing, as far as atomic clocks can tell."

Replacement reason lines (facts as in LIST and its evidence; I did not re-derive A10 to A23):

| Item | Replace with |
|---|---|
| A1 | "The text says a change shared by all matter can never be noticed. It can: timing the Moon's orbit with an atomic clock would show it. The new sentence limits the claim to the comparisons for which it is true." |
| A3 | "'Every clock' is too broad: an orbit is also a clock, and the rule does not hold for it. The new text says which clocks." |
| A4 | "The text says that finding a change would disprove the theory. The theory predicts that such a change is what one would find. The new text says what would really count against it." |
| A5 | "The printed limit used a processed figure that assumes two things the theory does not allow. Recomputed from the raw clock measurement it is weaker: 1.04 instead of 0.84 (in units of 10^-16 per year). If rejected, STO claims a tighter limit than the data give." |
| A6 to A8 | "Arithmetic only: these numbers are calculated from the limit in A5. Accept them together with A5 or not at all." (For A8 add: "One earlier forecast, that a certain range of particle masses spans less than a factor of ten, is now just over that in one approximation.") |
| A10 | "The text calls f a fraction, so a reader expects 0 to 1. It can be outside that range." |
| A11 | "The number for a black hole depends on a time unit the author picked; the text suggests the theory supplies it." |
| A13 | "For gas in a box the sentence counts the particles but not the box walls. It should say so." |
| A14 | "One constant of nature is held fixed for simplicity; in fact it would shift very slightly. The reader is told." |
| A17 | "The quoted mass of the top quark was measured in a way that differs from the quantity the formula needs. The difference is stated." |
| A20 | "The text claims a result for any matter but cites proofs for two cases. A short general argument is added. It is new and was checked by hand only." |
| A22 | "'No model has been found' is too strong: an artificial one can be constructed. What is missing is a natural one." |
| B | "Global form: the empty-space energy is fully fixed by history. It explains its value in principle, but requires a universe that is finite and will collapse; finding that space is open would disprove it. Local form: one free number stays. Harder to disprove, explains less. EUREKA recommends local; an AI note in STO recommends global." |
| C5 | "Two parts of STO use unit sizes that differ by 1.41. Either fix the words (numbers stay) or keep the words and change the numbers. Only the author knows which was meant." |

## Verdicts

- F03 numbers: **OK**. F03 completeness: **ERROR** twice (section 3).
- N12 prediction wording: **WORDING** (section 2).
- F01 list for a lay reader: **GAP** (section 4).
- Weakest step: the xi = 1 "failure" depends on a 5 percent margin in an approximation that STO itself calls only a bracket.
