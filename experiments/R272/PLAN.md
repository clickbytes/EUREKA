# R272 · Third synthesis · Which premises can hold together, and which are independent?

2026-12-24. Status: protocol, frozen before execution. FR01–FR43 are reviewed. FR44–FR50 are not finished, and their final verdicts are not known when this is written. [Second synthesis](../R257/PLAN.md) · [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md). Reserved: paper P161, evidence E-227.

## Question

R257 counted the premises of 36 cases and left two points open: the entries have no single common model, and they are not shown to be independent. How large a part of the list holds in one model, and which of its laws can be shown to be independent of the rest?

## Inputs

The reviewed case pages, their runs and `reconstruction/premises.json` at the commit named in the run record. A case that is not reviewed by then is left out and named. No new physical law may be added to shorten the list.

## Targets

1. F01 · **Substitution.** Apply the accepted derivations of R257 to the longer list, then test the new candidates from FR37–FR50 by the rule of R257. Give the count by class, with its range.
2. F02 · **Conflicts.** List every pair or group of laws and symmetries that cannot hold together when read as exact, with a proof. Separate a contradiction from two different approximations.
3. F03 · **Common models.** For a few explicit models (a free field with quantum matter, classical gravity with a fluid, a thermal system) list which laws and symmetries of the list hold in each. Give the largest group found, and say that it is a lower bound.
4. F04 · **Independence.** Inside the largest group, show for as many entries as possible that a model breaks the entry and keeps the others of the group. Mark the rest UNRESOLVED.
5. F05 · **Answer and next.** State what is known about the smallest number of premises, what is not, and rank candidate laws for a next wave by the four criteria in `reconstruction/CANDIDATES.md`, with a level of difficulty.

## Tests

- Mechanical check of the ledger and of the graph: evidence paths, no loop, one verdict per case and premise.
- Exact algebra for each model used in F02–F04.
- Negative control: a false independence claim must be caught by at least one check.

## Rules

Report a count only with its premise list and language. Do not call it the smallest number for physics. A premise that is only reworded has not been removed. A model keeps a premise only if this is shown, not assumed. The analysis is analytical, with no simulation. A second worker derives F01, F02 and F04 before reading the result.

## Stop

Stop when each entry of the largest group is marked independent within the group, dependent or UNRESOLVED, and both counts are stated.

Replay `.venv/bin/python experiments/R272/check.py`.
