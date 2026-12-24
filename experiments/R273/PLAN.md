# R273 · Which open verdicts can be decided?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Premise matrix](../../reconstruction/README.md). Reserved: paper P162, evidence E-228.

## Question

The premise list at commit 895b5d8 holds 44 verdicts marked UNRESOLVED. An open verdict hides either a missing model or a missing proof. Which of them can be decided with exact arguments, and does any decision change a case or a count?

## Inputs

`reconstruction/premises.json` at commit 895b5d8, the case pages and the runs that they cite. No new physical law may be added.

## Targets

1. F01 · **The action premise.** FR01, FR06, FR17, FR24 and FR44 leave open whether the laws must follow from an action. For each case look for a model without an action that keeps the other premises and breaks the result, or for a proof without it.
2. F02 · **Locality.** The same for the locality premise in FR06, FR09, FR12, FR17 and FR24.
3. F03 · **Smoothness and structure.** The two continuity premises of FR02, the strict invariance of FR12, the composition of motions and the missing speed limit of FR14, and the finite number of components and the free fields of FR21.
4. F04 · **Domain clauses.** The static source of FR08, torsion, minimal coupling and the fixed background of FR09, self-gravity in FR07, the closed system of FR18, rotation in FR34 and Newton's law of motion in FR45.
5. F05 · **Ledger.** For every verdict tried, give the old and the new verdict, the model or proof, and what follows for the case page. List the verdicts not tried, with the reason.

## Rules

A premise becomes NEEDED only if a model breaks it, keeps every other premise listed for that case and makes the stated result fail. It becomes REDUNDANT only with a proof from the other listed premises. Otherwise it stays UNRESOLVED, with the obstacle named. A decision holds for the case's own route and wording. Earlier records are not rewritten: a changed verdict is a dated correction that names the original. Exact derivations and symbolic checks only, no simulation. No novelty is claimed.

A separate worker derives F01, F02 and at least five items of F03 and F04 before reading the notes.

## Stop

Stop when each of the 44 verdicts is decided, or has a named obstacle, or is listed as not tried.

Replay `.venv/bin/python experiments/R273/check.py`.
