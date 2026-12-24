# R347 . One set of corrections for STO . notes

2026-12-24. [Plan](PLAN.md) . [list](LIST.md) . [sources](sources.md) . [check](check.py) . [run](RUN-001.md). STO at `27f8d868`, read only; nothing was applied to it.

## Summary

1. All open proposals to STO are now in one [list](LIST.md): old text, new text, reason, evidence and kind, with matters of taste kept apart as choices.
2. `common.patch`, followed by `global.patch` or `local.patch`, applies cleanly to a temporary copy of the pinned commit.
3. STO's tests that can run without the left-out data give the same result before and after, once the tests that assert old numbers are updated in the patch.
4. The clock limit becomes 1.04e-16 per year and no STO conclusion reverses, but one clause of a registered prediction (the mass window is narrower than one decade) is now just untrue, at 1.02 decades, in the sudden-switch approximation xi = 1; it holds for the free field, and the prediction's own failure conditions are not met.
5. STO's author has accepted none of this.

## F01 . List

[LIST.md](LIST.md). Latest wording wins; each conflict and its winner is in the table at the end of the list. The observability sentence is the one in [R344 decisions](../R344/decisions.md), item 3.

Two judgement calls, open to the reviewer:
- The strange quark (N5 factor 0.952) is told in one sentence in `bridges.md`, not folded into the printed limit. STO's factor gives 1.04e-16; with the strange quark it would be 1.09e-16 to 1.11e-16 ([R316](../R316/NOTES.md)).
- The factor of the square root of 2 in N4 needs a change of words or of numbers. Which is meant is the author's, so it is choice C5 and is not patched.

The new sentence on closed space carries a short identity that is not a proposition of STO's `proofs/`. It was checked by hand in [R340](../R340/review-sto.md).

## F02 . Patch

| Patch | Files | Apply |
|---|---|---|
| `common.patch` | theory, bridges, summary, correspondence, decision-o5, three proofs, two tests | first |
| `global.patch` | README, theory, summary, decision-o5, correspondence | after common |
| `local.patch` | the same five | after common |

`git apply --check` and the real apply pass for common+global and common+local on a fresh extract of the pinned commit (`check.py`). Applying `common.patch` twice is refused (negative control). The global and local patches word the closure as the theory's own text; they are meant to be applied only if the author picks that form.

## F03 . Effect

**Tests** (system Python 3.13.5; `ROOT/.venv` has no pytest and no scipy). Eight test files, on a copy without `docs/material-time`, `archive` and the submodules:

| Tree | passed | failed | skipped |
|---|---|---|---|
| pinned STO | 172 | 28 | 2 |
| common patch, old tests | 165 | 35 | 2 |
| common patch with its test changes | 172 | 28 | 2 |
| common + global | 172 | 28 | 2 |
| common + local | 172 | 28 | 2 |

The 28 failures are the same tests before and after. They come from the left-out files (missing data files, missing submodule modules, links into left-out folders). Three test files could not be collected for the same reason and were not run: `test_graph_symmetry.py`, `test_joint_dynamics.py`, `test_relational_organization.py`. The seven extra failures with the old tests assert old numbers or the old number format.

**Numbers**, recomputed with STO's `core_numbers.py` and `quadratic_field.py` on the patched copy:

| Item | Before | After |
|---|---|---|
| N5 clock limit, per year | 8.4e-17 | 1.04e-16 |
| N6 repeat time, years | 3.0 | 2.4 |
| N6 alpha floor below N5 | 38 times | 47 times |
| N6 Ooi et al. weaker than N5 | 2.9, 1.3, 3.9 times | 2.3, 1.06, 3.2 times |
| N7 largest shift (exact case) | 1.9e-6 | 2.3e-6 |
| N7 estimates | 2.2e-6, 1.2e-6 | 2.7e-6, 1.4e-6 |
| N6 trend span, months (scaled, not refitted) | 8 to 15 | 7 to 13 |
| N8 needed p; attractor limit | 1.29; 2.4e-4 | 1.26; 3.0e-4 |
| N9 longest lifetime; quasar value | 8.0e8 yr; 1.3e-6 | 8.2e8 yr; 1.4e-6 |
| N10 coupling d | 0.026 | 0.026 (does not use the clock limit) |
| N11 orders too slow | 97 to 111 | 97 to 111 |
| N12 window, eV (xi = 1.5) | 9.3e-30 to 5.1e-29 | 7.4e-30 to 5.1e-29 |
| N12 window at xi = 1; xi = 3, lower edge | 4.0e-30; 3.9e-29 | 3.2e-30; 3.1e-29 |
| N12 no window from xi | 7 (as printed) | 8.6 (none at 8.6; one still at 8.5) |
| N12 drift at upper edge; quasar margin | 0.22; 197 | 0.18; 128 |

N9 to N12 agree with [R316](../R316/NOTES.md).

- The registered prediction (SIRA `research/graph.json`, node M179) took 8.4e-17 as its input. Its score on that input is not edited. Dated rescore, 2026-12-24, with 1.04e-16: 0.84 decades at xi = 1.5, 1.02 at xi = 1 (a 2 per cent excess; it depends on "near 1 per cent" and on the recombination redshift), 1.5 for the union over xi, which was already above one. The kill conditions are not met.
- The headline "about 2 x 10^-6" for a free field is now "about 2 to 3 x 10^-6" everywhere.
- Not recomputed: the trend figure 0.08 and the equivalence-principle estimate in N12, N6's alpha treatment of its own inputs, figures.

## Review, 2026-12-24

[review](review.md) and [review-2](review-2.md) were applied. Where this run differs: the lost T00 and T01 points are listed as left out and not patched; the closed-space identity is asserted in `check.py` and not added to STO's `proofs/` (the sentence says so); `docs/correspondence.md` "which holds is open" was also removed by the closure patches, which the reviews did not name.

## F04 . Open lead

The paper is arXiv:2508.07266 (Flambaum and Mansour). It converts the same Yb+/Cs number and gives 1.02e-16 from rounded figures, so it brings no new data and no stronger clock limit; 1.04e-16 stays. Its stronger Oklo figure is an average over 1.8 billion years, not a limit on the drift today ([lead](lead.md)).

## F05 . Letter

A draft of under 200 words is in [letter](letter.md), with a Polish copy for the sender and placeholders only. It asks one question: is there a credible field theory in which v/Lambda_QCD varies while alpha stays fixed. It was not sent.
