# R286 · What forces circulation to be conserved in an ideal fluid?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidates](../../reconstruction/CANDIDATES.md). Reserved: case FR62, paper P175, evidence E-241.

**Question.** In an ideal fluid the circulation around a loop that moves with the fluid does not change. Which premises force this, and does the ledger premise ADV (what is carried by the flow) follow from it?

**Forbidden inputs.** The circulation theorem and the vorticity equation as unexamined premises.

1. F01 · **Theorem.** Derive the conservation of circulation from force balance, a pressure that depends on density alone and forces with a potential. List every premise and give a countermodel for each.
2. F02 · **Symmetry.** Derive it from an action whose labels of fluid parcels can be exchanged without effect. State which premise this adds and whether the two routes are independent.
3. F03 · **Relativity.** State the relativistic form for a perfect fluid and what replaces the velocity.
4. F04 · **Price.** With the ledger at commit 1394edc: which cases use ADV, INC and GIL, and can the invariance clause of ADV be replaced? Give the count.
5. F05 · **Answer.** Premise matrix, relation to FR37 to FR39 and to the quantised circulation of a condensate, and one experiment.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

A premise of an earlier case counts as removed only if every replacing premise is in the list, the derivation covers the case that uses it, and no loop arises. A new premise must be counted.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R286/check.py`.
