# R494 · STO proposals 11 and 15 revised: outcome

E-449 · 2026-12-25 · One AI reader, not blind. Edited in two worktrees (`docs/proposal-frame.md`, `docs/material-evolution.md`); nothing committed or pushed. Compared with STO `origin/main`. Follows [R430](../R430/NOTES.md); the plan is [here](PLAN.md).

## The main point of #11, rederived

The logarithm is ln(phi/(Omega^alpha mu*)) with one constant mu*. Loop masses are phi (Jordan) or phi/Omega (Einstein), so the reference scale is mu* Omega^alpha or mu* Omega^(alpha-1). Alpha says in which frame that scale is constant. Over the effective Planck mass it is (mu*/M) Omega^(alpha-1), which is dimensionless and the same in any units. A regulator that follows the Planck mass gives a logarithm in phi/(Omega M), that is alpha = 1. Assumption: loop masses proportional to phi.

## R430 items

| Item | Outcome |
|---|---|
| #11: rewrite the second half of section 4 | done; the four-entry unit table is replaced by a two-row table of the invariant ratio |
| #11: drop item C | done; one sentence says units are not a further choice |
| #11: drop the Jordan-units branch of section 6 | done; items A and B now say which alpha each answer gives |
| #11: drop or restate the unit check of section 7 | restated: alpha does not depend on the units; AVED Q-0020 is named and not edited |
| #11: one year for McDonald | done, 2023 (from the arXiv number 2305.16208; the journal year was not checked) |
| #15: relabel H1-H8 and R01-R15 | done, Q1-Q8 and T01-T15; the old names appear only in the dated line |
| #15: line 28, size of the twin dilation | done, with inputs |
| #15: line 26, "Immunity would require" | done |
| #15: line 36, constant v/Lambda premise of E9 | done |
| #15: line 38, scope of O2 | done |

## Found new

- #11 section 2 also called the field-dependent scale "the regulator". Fixed; section 6 item A now says "reference scale".
- #11 and the note of 2026-12-25 on c = d ln(Lambda_QCD/M_Pl)/du: related choice, no conflict, c not fixed. One sentence added. No conflict with the notes at N4, N10, N12, which concern a light field coupled to matter.
- #15: T01-T15 sits close to the theory's propositions T1-T5 (only the leading zero differs). Kept as suggested in R430; another letter is a one-line change.
- #15 still cites N1-N11 for O6. Not wrong, but N12 and the later notes are not named; left as is.

## Check of the twin estimate

Inputs: speed 7.66 km/s, height 400 km, Earth radius 6371 km, GM = 3.986e14 m^3/s^2, 340 days (from memory, not read in the paper). Speed term v^2/(2c^2) = 3.26e-10; gravity term, opposite sign, 4.1e-11; net 2.85e-10, or 8.4 ms. The ground's rotation is neglected.

## Checks

Table cell counts consistent; all relative links exist on STO `origin/main`. Not run: STO tests (text only). Not read again: the papers and web links of both notes.

## Recommendation

- #11: needs the owner's choice. The text is consistent with the theory and adopts nothing; whether to keep an open proposal in the repository is the author's call, and AVED has not looked at the corrected argument.
- #15: ready for merge, as a research note.
- Both: STO's instructions ask for a FINDINGS entry with significant findings. None was added (only the two files were in scope); decide at merge whether one is wanted.

## After review (coordinator, 2026-12-25)

[R495](../R495/review.md): no required change; its suggested wordings were applied. Proposal 15 now uses the labels K01 to K15. Pushed to the two pull request branches: 11 at f5b88a3b, 15 at a090ad91. Local CI: both pass. Neither is merged.
