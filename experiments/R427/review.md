# R427 final review before publication

2026-12-25. Read: whole STO diff (tree stob), summary, decision-o5, README, theory.md changes and closing parts, P186 diff and all 8 PDF pages. tests/test_proofs.py and test_quadratic_field.py: 140 passed, 1 failed (link test; files missing from the partial tree). Full suite not run. Outside papers not reopened.

**Verdict.** No wrong number found in the main results. Fix the MUST items first. Exact old/new text: [review-edits.json](review-edits.json) (13 replacements, each old text occurs once).

## MUST, ranked
1. P186, `paper.tex`, "STO's second postulate says that ... where $T=0$ there is no duration" and point 1 "STO's postulate on duration, which adds that". The corrected STO no longer says this. Make both past tense and state the new postulate.
2. P186 p. 1: does not say who wrote the corrections, on what authority, or that they are not in STO's main line. New: "the project's AI workers wrote corrections ... under authority delegated by the repository's owner. They are not part of STO's main line and have not been checked from outside the project."
3. P186 "Other": "STO also postulates ... close to zero" is the corrected text. New: "The corrected STO also postulates".
4. `tools/figures.py`, N7 label: "shift since recombination is below 2.3e-6". The text says 2 to 3e-6 (2.7e-6 for a later start). New: add "oscillating since recombination".
5. `docs/summary.md`: "With ΔΛ free, the theory is exactly general relativity for cosmology" is false when v/Λ_QCD varies (O6). New: "the closure adds nothing to general relativity's cosmology".
6. `docs/summary.md`, `docs/theory.md`: "Every test of GR is passed wherever N2 and N5 hold". A universal scale field escapes N2 and N5 (E8b). Add "and any universal scale field is within E8b".
7. `docs/theory.md`, "space must be closed ... for any matter": needs Einstein's equation (O5 row, H12). Add it.
8. `docs/bridges.md` (e): O2 "unproved beyond dust" contradicts the O2 row. New: "shown only for classical stresses and point matter".
9. `docs/theory.md`, "O4 predicts less": "F1 can be met and F2 cannot" contradicts L11 and the O4 row ("can be met"). Add "one at a time (L11 meets both with two)".

## SHOULD
10. `tools/figures.py` hypothesis map: edge `("O2", "O5")` and label "O2 ... (P1 to P3)"; `theory-space.md` now says O5 does not use O2. Drop the edge.
11. `docs/bridges.md` section 8: "the reading through O2" -> "the reading through P2" (as in `proofs/selfconsistency.py`).
12. `proofs/duration.py` docstring: "light carries no duration" -> "a massless particle adds nothing to the trace".
13. `docs/decision-o5.md`: "the global form loses" -> "the minimal global form loses" (crossing is excluded only for that version).
14. `docs/theory.md` N6: "if |K_α| is of order 10³ or more" -> "of order 10⁴". At 10³ the α term only equals the clock term.
15. `docs/plan.md` (R12 and fork entries) still says the decision waits on the author; add a dated line "local form taken".
16. `tools/figures.py` title prints "10.4 × 10⁻¹⁷"; use "1.04 × 10⁻¹⁶".
17. `docs/theory.md`, "What is not proved", "P1 to P3 prove it": say "give it particle by particle".
18. P186 layout: page 6 holds only the "Where to check" table, cut off from its heading on page 5. Put `\clearpage` before that heading. Add the branch commit hash once it exists (STO changes are still uncommitted).

## Checked and found sound
N7/N12 text keeps linear and quadratic couplings apart (only the figure label, item 4). O2 row, summary and theory-space agree. O5 local base / global optional agrees across README, summary, theory, decision-o5, correspondence. Thorium: no live "10⁴ times" claim left. The closed-space identity is correct. P186 quotations are marked as old text at 27f8d868; p. 8 formulas match the text.
