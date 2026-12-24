# R287 · What ties the two distances of a far source together?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidates](../../reconstruction/CANDIDATES.md). Reserved: case FR63, paper P176, evidence E-242.

**Question.** A far source has one distance from its brightness and one from its apparent size. Their ratio is fixed by the redshift, whatever the expansion. Which premises force this, and do the light and gravity rows of the list agree with each other?

**Forbidden inputs.** The reciprocity theorem and the relation between the two distances as unexamined premises.

1. F01 · **Reciprocity.** Derive the relation between the area distances at source and observer for bundles of light rays in any metric space-time. List every premise.
2. F02 · **Brightness.** Derive the brightness distance from the conserved number of light quanta and the redshift. State which premise supplies the energy of a quantum and which the arrival rate. Give a countermodel for each.
3. F03 · **No equation of gravity.** Decide whether the equation of gravity, the symmetry of the expanding space or minimal coupling is used anywhere, and what a medium or a second metric changes.
4. F04 · **Coherence.** Compare with the premises of FR10 and FR27 and of the cases on light in the ledger at commit b12abec. Give the price.
5. F05 · **Answer.** Premise matrix and one experiment with a value from an opened source, with its limits.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

A premise of an earlier case counts as removed only if every replacing premise is in the list, the derivation covers the case that uses it, and no loop arises. A new premise must be counted.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R287/check.py`.
