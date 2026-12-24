# R290 · Can an unstable state decay exactly exponentially?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidates](../../reconstruction/CANDIDATES.md). Reserved: case FR65, paper P179, evidence E-245.

**Question.** Radioactive and atomic decay is described by one constant rate. A system with a lowest energy cannot follow this law at all times. Which premises force the constant rate, over which times, and does the ledger premise on fixed transition rates agree with the premise of a lowest energy?

**Forbidden inputs.** Exponential decay and the golden rule as unexamined premises.

1. F01 · **The law.** State the premises under which the survival probability is exactly exponential, first for classical chance without memory and then for a quantum state.
2. F02 · **Obstruction.** Prove what a lowest energy and a finite mean energy each exclude, at late and at early times. List every premise.
3. F03 · **The middle range.** Derive the constant rate at weak coupling with an explicit error, or name the missing premise. Give one exactly solvable model.
4. F04 · **Coherence.** Compare with the ledger at commit a276b31: fixed transition probabilities (KER), lowest energy (BND), and the cases that use both. Give the price.
5. F05 · **Answer.** Premise matrix and one experiment with a value from an opened source.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

A premise of an earlier case counts as removed only if every replacing premise is in the list, the derivation covers the case that uses it, and no loop arises. A new premise must be counted.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R290/check.py`.
