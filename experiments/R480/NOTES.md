# R480: notes on N4, N10 and N12 entered in STO (working tree)

2026-12-25. One worker, not reviewed. [Plan](PLAN.md). STO scratch clone, branch `research/n4-solar-free-fall`, base `2fd8b9ec75b564a3c081f1747592bdf3994fca7c`. Nothing committed or pushed by the worker. No new physics claim, no novelty claim.

## Verdict

The solar-source number can be computed from inputs STO can cite (the failure condition of the plan is not met), except the Sun and Earth compositions, which are assumed. The reviewed notes are in; their printed numbers agree with the computed ones at the printed precision.

## Changes (STO paths)

| Where | What |
|---|---|
| `docs/theory.md:61` | Note 4 (the number c), after the paragraph on a common change of mass against M_Pl |
| `docs/theory.md:155`, `:161`, `:163` | Notes 1a (N4), 1b (N10), 2 and 3 (N12), inside the cells |
| `docs/theory.md:171` | pointer after "tuned to about 3 × 10⁻⁸ (N4)" |
| `docs/theory.md:185` | note 1c in the O6 table row |
| `docs/theory.md:189` | pointer under the o6 figure |
| `docs/review.md:209`, `docs/summary.md:13` | pointers |
| `proofs/core_numbers.py:145-215`, `:506` | measured solar values, `solar_charges`, `n4_solar_source`, printout |
| `tests/test_proofs.py:109-134` | `_one_digit` (wraps `_printed`), `test_solar_source_notes`, factor-3 test (both directions) |
| `FINDINGS.md` | STO-CORR-04 appended |

## Computed against printed

| Quantity | Computed | Printed in the notes |
|---|---|---|
| Q_Earth | 0.0810 | 0.081 |
| Q_Sun − Q_Earth | −0.0278 | about −0.03 |
| η Be–Ti, Be–Al, Earth–Moon (Sun source, 2 %) | 1.60×10⁻⁷, 1.16×10⁻⁷, −2.52×10⁻⁸ | — |
| over the limit | 1.28×10⁵, 8.8×10⁴, 1.40×10⁵ | about 10⁵ |
| shift per unit excursion, single limits | 5.6, 6.7, 5.3×10⁻⁵; smallest 5.3×10⁻⁵ | about 5×10⁻⁵ |
| joint fit, two couplings | 3.15×10⁻⁵ | 3×10⁻⁵ |
| N10 floor over the free-fall limit | 490 | about 500 |
| decaying field with N10 | 2.04×10⁻⁵ | up to about 2×10⁻⁵ |
| factor 1/3 and 3 in Q_Sun − Q_Earth | ratios stay above 2.9×10⁴ | — |

The single-limit 5.3×10⁻⁵ differs from the 5.4×10⁻⁵ of R473 and R478 ("hard limits"): theirs lets the Earth's charge vary within MICROSCOPE, this one sets it to zero; the existing rounded mass numbers of `core_numbers.MATERIALS` are also used. No printed figure changes.

## Tests

- `python3 proofs/core_numbers.py`: runs, exit 0.
- `python3 -m pytest -q tests/test_proofs.py tests/test_tables.py`: 131 passed, 1 failed (`test_every_relative_link_resolves`). The sparse checkout lacks the targets; a separate check found every missing target tracked by git.
- Same command with that test deselected: 131 passed.
- Full suite not run (coordinator).

## Deviations from the reviewed texts

- Date filled in as 2026-12-25.
- Note 1a: added "`n4_solar_source` in `proofs/core_numbers.py`;" before the EUREKA references. Otherwise 1a, 1b, 1c, 2, 3, 4 are verbatim.
- Pointers at `theory.md:171`, `:189`, `review.md:209` are new wording; `summary.md:13` was not named by the review and has one too.

## Not done

- Numbers in notes 2 and 3 (percentages, 1.1 to 1.3, 1.4 to 2.4σ) are not computed in STO; they rest on R463, R466, R469, R471.
- `docs/figures/o6-bounds` and `tools/figures.py` not changed; the figure still carries its old line.
- `docs/bridges.md` N4 (still says −0.093) and `docs/plan.md` passages have no note.
- The R470 check without binding energy is not repeated in STO. No paper reopened.

## After review (coordinator, 2026-12-25)

The [review](../R483/review.md) found places in STO that still showed the old picture. Notes were added in `docs/bridges.md` (N4 and the summary of bounds), `docs/correspondence.md`, `docs/plan.md` and at N9. The composition premise is now named at N4. Head afe2c769dcda9e49a99046c3cad1c5e8c7ab669f (later f8a654a3, see [session 69](../../FINDINGS/session-69.md)), [pull request 123](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/pull/123), not merged. Still open: the numbers in the N12 notes are not computed in STO, and the `o6-bounds` figure was not redrawn.
