# R429 · Notes

E-384 · 2026-12-25 · STO `0d916c3` (`research/eureka-corrections-2026-12-25`). Not blind. Local stand-in for GitHub Actions.

**Result: do not release.** Tests and build pass, but the corrected N6 row is cut off in the built document (the plan's "broken" condition).

## Tests

- 218 collected: **216 passed, 0 failed, 2 skipped**. Both skips are `tests/test_closed_fit.py` lines 136 and 146: "set CLOSED_FIT_DATA=..." (external data).
- Same counts in three runs: six parallel parts on `/usr/bin/python3` 3.13.5 (numpy 2.2.4, scipy 1.15.3, sympy 1.13.3, pytest 8.3.5, matplotlib 3.10.1); the same six parts on a venv with Python 3.12.16 and current PyPI packages (numpy 2.5.5, scipy 1.18.1, sympy 1.14.0, pytest 9.2.0, matplotlib 3.11.2); and one single-process `pytest -q` on that venv (48.67 s).
- `requirements.txt` pins no versions (numpy, scipy, sympy, pytest, matplotlib).
- Command per part, with `MPLBACKEND=Agg OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1`: `python -m pytest -q -rs -p no:cacheprovider <node ids>`. Parts: `test_proofs.py` in four, the material-time tests, the rest. Their union was asserted equal to `--collect-only`.

## Data

- Work clone: `git clone --shared --no-checkout`, sparse checkout of everything except `docs/material-time/mg-rel-05/`, plus the 182 files there that `README.md` and `docs/*.md` link to. All real files, no placeholders.
- The other mg-rel-05 files (about 398 600) were absent. Submodules under `related/` were not initialised, as in CI.
- A Python audit hook saw 28 JSON and 13 Python files opened under `docs/material-time/`, all at its top level, none in mg-rel-05. The hook does not see existence checks; the link test passed with the 182 real files.

## Build

`tools/figures.py`; `tools/build_document.py` (svg, pdf, url; `--tests 216`); pandoc 3.1.11.1 with the workflow's options; `tectonic --keep-logs objectivity.tex` in place of two `xelatex` passes. All succeeded. PDF: 63 pages, 597114 bytes. HTML: 1286021 bytes, 10 inline SVG, no dangling internal anchors. Copies are in the session scratchpad, `sto-doc/`.

- `1.04 × 10⁻¹⁶` is in HTML and PDF. `8.4 × 10⁻¹⁷` occurs once, in the plan's "expected outcome, written before reading (kept as written)" (PDF page 50).
- Figures: every committed figure renders pixel-identical (PDF at 90 dpi) under matplotlib 3.10.1 or 3.11.2; the SVG are byte-identical under the same one. `hypothesis-map`, `o6-bounds`, `theory-space-flow` and `thesis-progress` were committed from 3.10.1, the others from 3.11.2, so CI will redraw some with layout differences. `thesis-progress.txt` is unchanged.
- All pages were viewed at 40 dpi; selected figure and table pages at 80 dpi.

## Defects

1. **New in `0d916c3`, blocks release.** `docs/theory.md` line 155 (N6), PDF page 13: the unescaped bars in `|K_q|` split the table row into 21 cells instead of 3. The statement stops at "published estimates of", the Kind column shows `K_q` instead of `numerical`, and about 2450 of 2940 characters are missing from PDF and HTML. GitHub tables follow the same rule (not viewed there). Fix: write `\|K_q\|`.
2. Already at base `27f8d86`, same kind: `docs/theory.md` line 161 (N12), PDF page 14. `|sin 2θ|` cuts the row; Kind shows `sin 2θ`.
3. Older or cosmetic: `☉` is missing from DejaVu Serif, so "M☉" prints as "M" (pages 11 and 23); a code line in the plan is clipped at the right margin (page 44); a list in `docs/decision-o5.md` runs into one paragraph (page 33); box text in figure 1 touches its border (page 4).
4. `docs/discharge-literature.md` lines 10 and 25 and `docs/discharge-plan.md` lines 93 and 108 have the same cell-count fault. They are not in the built document; the base has two per file as well.

The log also lists `Ω` and `−` missing from `ectt1000`. This comes from the strikethrough package on page 33, where the printed text is complete.

The tests did not catch 1 or 2. Check used: count unescaped `|` per table row against the header.

## Not tested

GitHub Actions itself, Ubuntu 24.04, its TeX Live `xelatex` and pandoc, the publishing and Pages steps, GitHub's own rendering, the two external-data tests, the submodules, and the mg-rel-05 files nothing links to or opens. No scientific review of the text.

The source clone `stob` received uncommitted edits to seven files at 12:02:01, while this check ran (not made by this worker). They are not in the tested commit and not tested here. In them `docs/theory.md` lines 155 and 161 still have 21 and 5 cells.
