# R295 · Why does the strength of a force change with the scale?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidates](../../reconstruction/CANDIDATES.md). Reserved: case FR70, paper P184, evidence E-250.

**Question.** The measured strength of the electric force grows with energy, that of the strong force falls. Which premises force a change, which fix its direction, and does this agree with the ledger premise that light has no scale?

**Forbidden inputs.** The change of coupling strength with energy as an unexamined premise.

1. F01 · **Forced change.** Derive the logarithmic change of a dimensionless strength from the premises of a scale-dependent definition and consistency between scales. List every premise.
2. F02 · **Direction.** Decide which premises fix the sign for a force carried by neutral quanta. State what is imported for charged carriers.
3. F03 · **No change.** Give models in which the strength does not change, and name the premise that excludes them.
4. F04 · **Coherence.** Compare with FR10, FR11, FR36 and the ledger at commit a276b31: SCL and universal constants. Give the price.
5. F05 · **Answer.** Premise matrix and one experiment with a value from an opened source.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

A premise of an earlier case counts as removed only if every replacing premise is in the list, the derivation covers the case that uses it, and no loop arises. A new premise must be counted.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R295/check.py`.
