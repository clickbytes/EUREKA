# R493: the O6 figure and the N12 program in STO

E-448 · 2026-12-25 · [Plan](PLAN.md). Not blind. Worker notes, not reviewed. No new physics claim and no novelty claim. STO branch `research/n12-computed` from aecfff17, not committed when these notes were written.

## Verdict

**Figure redrawn. N12 numbers computed and tested in STO, except that two printed upper ends are not reproduced.** The plan's fail test triggers for those two. The printed numbers were not changed.

## Changes in STO

- `tools/figures.py` (`o6_bounds`): the percent-level line now says a decaying field is not enough, since free fall toward the Sun excludes the coupling (linear, long-range, unscreened), and that the quadratic case is not covered. Only `o6-bounds.svg` and `.pdf` were regenerated; regeneration before the edit was byte-identical to the committed files. The PDF was rendered to PNG and viewed.
- `proofs/quadratic_medium.py`: adapted from R486; constants from `core_numbers.py` and `quadratic_field.py`; strange quark added (FLAG 2024 pairs, as read in R464).
- `tests/test_quadratic_medium.py`: 7 pass, 2 strict expected failures (the two numbers below).
- `docs/theory.md`: three dated notes (figure, and one after each N12 note). `README.md`: one table row. `FINDINGS.md`: STO-CORR-05.

## Computed against printed

| printed | computed | |
|---|---|---|
| f 0.048; 0.09 to 0.11 | 0.0479; 0.093, 0.109 | yes |
| c = 0: 2 % or less | 1.1 to 1.9 % | yes |
| c = 0 with strange: about 4 % or less | up to 3.6 and 4.2 % | yes |
| c = 2/7, C = 0.25: 7 to 12 % | 7.4 to 12.5 % | yes |
| c = 2/7, C = 1: 27 to 42 % | 26.7 to 41.9 % | yes |
| with strange, C = 0.25: 8 to 14 % | 8.4 to **14.6** % | upper end **no** |
| with strange, C = 1: 30 to 47 % | 29.8 to **47.5** % | upper end **no** |
| 1.1 to 1.3 times | 1.109, 1.323 | yes |
| 1.2σ; 1.4 to 1.7σ | 1.209; 1.397, 1.720 | yes |
| 0.73; 2.0 to 2.4σ | 0.733; 1.974, 2.408 | yes |

Cause of the two misses: R489's table already had 14.5 % (f = 0.109, Ω_b = 0.049), which the note's "14" rounds down (14.503 in this run). With `core_numbers.py`'s Ω_b = 0.0493 the values are 14.57 and 47.52. The note's ranges read as 8 to 15 % and 30 to 48 % would agree; that is a change of text for the coordinator to decide.

## Tests

`python3 -m pytest -q` on `test_quadratic_medium.py`, `test_quadratic_field.py`, `test_tables.py`, `test_proofs.py`: 154 passed, 2 xfailed, 1 failed (`test_every_relative_link_resolves`, links into `docs/material-time/`, absent from the sparse checkout). Program runtime about 1 s.

## Not done

No commit or push. Full test suite, document build and local CI not run. The SVG was not rendered separately (same drawing as the PDF). The figure's alternative text in `theory.md` keeps the old sentence, with dated notes under it. No independent review.

## After the joint result (coordinator, 2026-12-25)

The two printed numbers that were not reproduced (14 % and 47 %) are corrected to 15 % and 48 % in the dated reference, so the expected failures became ordinary tests. The module also computes the least coupling, the passing phases, the safe shifts and the least shift during nucleosynthesis (third note of N12).
