# R257 · Second synthesis · What do the cases FR12–FR36 add to the count?

2026-12-24. Status: protocol, frozen before execution. FR12–FR27 and FR29 are reviewed. FR23, FR28 and FR30–FR36 are not finished, and their final verdicts are not known when this is written. [First synthesis](../R231/PLAN.md) · [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md). Reserved: paper P146, evidence E-212.

## Question

R231 counted the premises of eleven cases. How does the list change when all finished cases are read together, and does any new case remove a premise that an older case needs?

## Inputs

The reviewed case pages, their runs and `reconstruction/premises.json` at the commit named in the run record. A case that is not reviewed by then is left out and named. No new physical law may be added to shorten the list.

## Targets

1. F01 · **Substitution.** Apply every derivation of R231 to the larger list. Then test the new candidates: an earlier premise that a later case derives, and a later premise that an earlier case derives. Prove each with its exact premises or refute it with a model.
2. F02 · **Count.** Give the number of entries by class, before and after substitution, with the same class rules as R231 and with the range that the conventions allow. Compare with R231 on the same eleven cases.
3. F03 · **Load.** For each remaining law or symmetry list the cases that need it. Find the premises whose removal breaks most cases, and those used by one case only. State why this is a property of the list and not of nature.
4. F04 · **Clusters.** Group the cases by shared premises. Decide whether the quantum, statistical and geometric branches share a premise, and name every bridge.
5. F05 · **Next.** From the open items find which single result would shorten the list most. Rank further candidate laws by the four criteria in `reconstruction/CANDIDATES.md`, and state what level of difficulty each has.

## Tests

- Mechanical check of the ledger: evidence paths, no circular derivation, one verdict per case and premise.
- Exact algebra for each model used in F01.
- Negative control: a premise removed by mistake must be caught by at least one model.

## Rules

Report a count only with its premise list and language. Do not call it the smallest number for physics. A premise that is only reworded has not been removed. The analysis is analytical, with no simulation. A second worker derives F01, F02 and F04 before reading the result.

## Stop

Stop when each new entry is marked as derived, independent of the tested derivations, or UNRESOLVED, and both counts are stated.

Replay `.venv/bin/python experiments/R257/check.py`.
