# R427 · Second reading of the STO corrections, and P186

E-382. [plan](PLAN.md) · [check](check.py) · [numbers](recompute.py) · [STO edits](sto-edits.json) · [P186 edits](p186-edits.json). Read: the whole diff of the corrected STO tree against `27f8d868`. Applied later the same day, see [run](RUN-001.md). Line numbers are lines of the corrected tree. Outside papers were not reopened.

**Verdict.** The changed numbers are reproduced. The corrected text is not ready as it stands: one statement about "a free field" is false, and there are a few smaller contradictions. 21 replacements fix what was found.

## F01 · Reading, ranked

1. **"A free field" cannot carry the shift: false as written.** STO's own N12 has a free field with a quadratic coupling that carries 1 % (up to 5.7 % at the upper edge of its window) past the clock and quasar bounds. N7 holds for a linear coupling only. The bare claim is in `docs/summary.md:13`, `docs/correspondence.md:47`, `docs/theory.md:180` and `:183`, and three labels in `tools/figures.py`. Partly older text, but these lines were changed or regenerate the changed figure.
2. **`docs/theory.md:186`** says everything observable about time carried by matter is one field. The new paragraph under the postulates says a common change is visible to an orbit timed by atoms.
3. **`docs/decision-o5.md:5`**: "O5 in its global form ... gives it in two forms". The global form cannot have two forms.
4. **Text left from before the decision.** `decision-o5.md:42` ("not a decision") and `:46` ("If the global form is chosen"); `bridges.md:88` ("a fork it must settle"); `progress.json` IV2 still "owner".
5. **`theory.md:155` (N6)** says the trend-fit span scales as 1/|K_q|. The printed 7 to 13 months uses span^-1.5 for the slope error, so the span goes as |K_q|^(-2/3).
6. **Unclear terms.** "The other two drifts" (theory.md:59); "more sensitive" with no comparison (summary.md:13); "a corrected gravity equation" (C5); "the same work" (N1 example).
7. **Not fixed by text, do when applying.** The committed figures were not redrawn: `o6-bounds` and `hypothesis-map` in the repository still show the old numbers and labels (the document workflow redraws them for releases but commits only the progress figure). No dated entry in STO's `FINDINGS.md`.
8. **Left to the author.** O4 "close to zero, not necessarily exactly" has no tolerance, so it can no longer fail (already noted in R350). The N5 potential row still rests on the processed input (already listed in R347).

The O2 sentence about T = 0 was not touched (another worker).

With the 21 replacements applied to a partial copy, `tests/test_proofs.py` and `tests/test_quadratic_field.py` gave 135 passed, 6 failed; the failures are missing modules and files of the partial copy (5 imports, 1 link test). The full suite was not run.

## F02 · Numbers

All recomputed from `proofs/core_numbers.py` and `proofs/quadratic_field.py`: N4, N5, N6, N7, N8, N9, N10, N11, N12 and the strange-quark note. Each agrees with the printed value at its printed precision. Run: `PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3 experiments/R427/recompute.py <STO tree>` (about 2 s).

Not reproducible from STO's programs, because they are quoted inputs: the Oklo, helium and methanol rows, the lunar Gdot figure, the K_alpha revision, the trend estimates from Ooi et al. (recomputed here only from the quoted standard errors), and the older span "8 to 15 months" that the new "7 to 13" rescales. H8's 0.42 % is unchanged and was not recomputed.

## F03 · P186

16 replacements. They keep the old quotations as quotations of `27f8d868`, so `R344/check.py` should still match them (quote count and pattern checked, the program itself not rerun on the edited text). They add the corrected wording, say that the corrections are on a separate branch made after this project's audit and not checked outside it, and make it revision 2. The PDF was not built (no LaTeX here). After applying: `sh tools/render.sh P186`, rerun `R344/check.py`, and add the branch commit hash once it exists.
