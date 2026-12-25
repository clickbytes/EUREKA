# R460: hostile reading of the proposed STO branch

E-415 · 2026-12-25. STO diff 1e99ddb..7769ac9, read only. Numbers: [check.py](check.py) (prints PASS R460).

**Verdict: merge after two small fixes.** No changed number is wrong. No bound changes.

## MUST

1. **FINDINGS.md:530.** STO-CORR-02 has no "why it matters" field, which AGENTS.md requires. Add:
   "Why it matters: a reader of `theory.md` saw no bound between today and the quasars, although `bridges.md` had two that are stronger than the quasar one, and several figures in `plan.md` still used the old clock bound."
2. **docs/theory.md:154.** "With the strange quark, estimates run from about 10⁻¹⁰ to 10⁻⁸" has no source in the chapter, in `bridges.md` or in `proofs/`. The upper end is also not a published estimate. EUREKA R438 has published models at (1 to 8) × 10⁻¹⁰; the 10⁻⁸ end is its own reading. Replace with:
   "with the strange quark, our reading of the literature (EUREKA R438, outside this repository; not computed here) is a range of about 10⁻¹⁰ to 10⁻⁸, with no rigorous upper limit."
   The tests still match after this change.

## SHOULD

- **theory.md:154.** Methanol also leaves out the strange quark (about 4.5 × 10⁻⁷ with it). Write "The clock, methanol and quasar numbers take ...". Add "(one sight line)" after "< 4.2 × 10⁻⁷".
- **theory.md:171.** "Each number is computed in `proofs/core_numbers.py`" is generous for Oklo, which is a published value typed in as a constant. Add "(the Oklo value is the authors' published summary)".
- **FINDINGS.md:532.** Give the follow-up its own id, for example "2026-12-25 · STO-CORR-02a". Say that it supersedes "the two new rows are not computed" and answers the "Next" question of STO-CORR-02.
- **plan.md:346.** The new note could add that 1.2·10⁻¹², 2.2·10⁻¹³ and their ratios still rest on the superseded K_q. With the new top, the unrecomputed figures would be about 10 to 15 months and 1.1 to 1.9.
- **tests/test_proofs.py:79.** `_printed` repeats `_sci` (line 293). Use `_sci(x, 1)` for 4.2 × 10⁻⁷ and 2.2 × 10⁻¹⁸, and `_sci(x, 0)` for 4 × 10⁻⁹ and 1 × 10⁻⁸.

## Holds

- Numbers: 4.2e-7; 4e-9; 2.2e-18 per year; 47; second solution 1.0e-8; single limits 2 to 7e-9; 5 to 7 %; 2.3 and 1.1; 2.4 years; 47; 3e-8 (3.3e-8); window 1.2e-12, 3.2, 2.2e-13, 18, 1.4e-13, 27.
- The text never says Oklo measures today's rate. "Between today and the quasars" is the right order. The "old clock bound" claims are right.
- Earlier text is kept. Corrections are dated. `docs/` files are sources and no generated file was edited by hand.
- No other file at head contradicts the change. `8.4e-17` remains only as labelled history. The figure `o6-bounds` does not draw the two new points; its caption is still true of what it draws.
- The EUREKA links (R347, R422, R438, R439, R444, R455) and the cited R445 and R451 reviews exist on EUREKA `origin/main`.
- String tests against `theory.md` can break on rewording, but the file already does this (`test_prose_numbers_match_the_proofs`). No unused constants.

## Runs

- `python -m pytest -q` on an export of 7769ac9: 220 passed, 2 skipped. Temporary environment from `requirements.txt`.
- `python3 proofs/core_numbers.py` prints both new lines correctly.
- Not run: the PDF and HTML build, and CI.
- The export left out most of `docs/material-time` (15 GB). A first full export filled `/tmp`; it was removed.
