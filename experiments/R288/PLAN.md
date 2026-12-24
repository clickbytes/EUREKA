# R288 · Why does scattering straight ahead know the total loss?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidates](../../reconstruction/CANDIDATES.md). Reserved: case FR64, paper P177, evidence E-243.

**Question.** The total rate at which a beam loses particles is fixed by the amplitude straight ahead. Which premises force this, in quantum mechanics and for classical waves, and what does causality add?

**Forbidden inputs.** The optical theorem and dispersion relations as unexamined premises.

1. F01 · **Theorem.** Derive the relation from an evolution that keeps the norm and from the form of the scattered wave far away. List every premise.
2. F02 · **Classical waves.** Derive the same relation for light or sound from energy balance. Decide whether the two derivations share a premise.
3. F03 · **Countermodels.** Break each premise: loss of norm, forces of long range, a beam of finite width, a source that is not coherent, dimension.
4. F04 · **Causality.** Say what the premise that effects follow causes adds, relate it to FR37, and state what cannot be concluded without a bound on the growth at high energy.
5. F05 · **Answer.** Premise matrix, price with the ledger at commit b12abec, and one experiment with a value from an opened source.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

A premise of an earlier case counts as removed only if every replacing premise is in the list, the derivation covers the case that uses it, and no loop arises. A new premise must be counted.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R288/check.py`.
