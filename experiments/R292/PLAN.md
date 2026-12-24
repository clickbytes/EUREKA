# R292 · What momentum does light carry in a medium?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidates](../../reconstruction/CANDIDATES.md). Reserved: case FR67, paper P181, evidence E-247.

**Question.** FR55 left open how much momentum one light step gives inside a medium. Two values are in use. Which premises give each, and is there a contradiction?

**Forbidden inputs.** The two momentum formulas as unexamined premises.

1. F01 · **Two conserved quantities.** For light in a uniform medium at rest, derive the quantity conserved by shifts of everything and the one conserved by shifts of the wave alone. List every premise.
2. F02 · **An atom or mirror inside.** Decide which quantity fixes the recoil of a body embedded in the medium, and which fixes the motion of the centre of energy.
3. F03 · **One step.** Use the results of FR47 and FR55 to state the value per step, with dispersion. Name the missing premises.
4. F04 · **Coherence.** Compare with FR12, FR47, FR55 and the ledger at commit a276b31. Give the price.
5. F05 · **Answer.** Premise matrix, consistent alternatives, and one experiment with a value from an opened source.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

A premise of an earlier case counts as removed only if every replacing premise is in the list, the derivation covers the case that uses it, and no loop arises. A new premise must be counted.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R292/check.py`.
