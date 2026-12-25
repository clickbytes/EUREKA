# R422 · What is ready for STO, and what was not

E-377 · [plan](PLAN.md) · [check](check.py) · [review](review.md) · [run](RUN-001.md) · [work plan in Polish](PLAN-PL.md). STO `27f8d868`, read only. Nothing applied to STO.

**Result.** The older patches were not ready. They fitted together only for one answer to decision 3, and some accepted decisions had no patch. There is now one tested patch for each answer. The letter needed a new question.

## F01 · One patch per answer

| Answer to decision 3 | Older set of patches | Now |
|---|---|---|
| addition (local) | applies | [all-local.patch](all-local.patch) |
| core (global) | `c5.patch`, `choices.patch` and `a26-global.patch` did not apply together | [all-global.patch](all-global.patch) |
| leave open | `c5.patch` and `choices.patch` did not apply | [all-open.patch](all-open.patch) |

The clashes were only between edits in the same long line. They were merged by words ([wordmerge.py](wordmerge.py)). Before the later wording fixes, the word differences between the three results were identical to those of the closure patches alone.

Each patch assumes yes to everything else as recommended. For a partial no, take that item out by hand and rerun the tests.

## F02 · Tests of STO

| Tree | Passed | Failed | Skipped |
|---|---|---|---|
| original, without the data directory | 215 | 1 | 2 |
| each of the three patched trees, with placeholders for 213 linked data paths | 216 | 0 | 2 |

The one failure is the link test. It fails only because the 15 GB data directory was left out; all targets exist in STO. This also explains the 28 failures reported by R347 and R350: 27 came from missing small files. The full tree on GitHub was not tested.

## F03 and F04 · What was missing

| Gap | Fix |
|---|---|
| Q1 and the C5 sentence of R349 had text but no patch | added |
| the figure on O6 still said the thorium clock is 10⁴ times more sensitive, and so did `correspondence.md` (A26) | added |
| the formula in A20 was read by pandoc as a web link | rewritten |
| C1 said "optional hypothesis" also when the answer is "core" or "open" | worded per answer |
| "space must be closed" had no condition in three places | "with ΔΛ = 0" |
| STO said in several places that O6 is what can refute it, against A4 | "testable", with the test of C10 |

First pass: [gaps.patch](gaps.patch). Second pass, after review: [review_fixes.py](review_fixes.py). Both are inside the three patches.

**To do when applying:** redraw `o6-bounds`, `hypothesis-map` and any other figure whose text changes, in STO's own environment; set IV2 in `docs/progress.json`; add a dated entry to STO's `FINDINGS.md`. A merge to `main` of STO also rebuilds its public web page and document.

## F05 · Letter and P186

- [Letter 2](../R348/letter-2.md) asks whether a symmetry can keep such a scalar light. A candidate is in print: Z_N with copies of the Standard Model (Hook, arXiv:1802.10093, text read; Brzeminski and others, arXiv:2012.02787, partly read). [Letter 3](letter-3.md) asks for an obstacle in the slow-drift case.
- "About ten copies" assumes V ~ m_H⁴(A f/m_H²)^N, f = the reduced Planck mass, A = 10⁻¹¹ eV and a correction below the dark energy density. This gives N ≈ 9.5, and 8 to 11 when A changes tenfold. It is a crude count, not a model.
- P186 quotes STO `27f8d868` and stays true as a record. After STO changes, about ten passages are out of date (list in the [review](review.md)). So P186 is revised after STO and before anything is sent.

## Limits

One reviewer; the fixes made after the review were tested but not read again. The literature search was short. The author has accepted none of the decisions.
