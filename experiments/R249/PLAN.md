# R249 · FR23 · What forces charge to be conserved and to come in equal units?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidate queue](../../reconstruction/CANDIDATES.md). Reserved: paper P138, evidence E-204.

**Question.** Electric charge is conserved, and all free charges are integer multiples of one unit. Which premises give each fact?

**Forbidden inputs.** Charge conservation, charge quantization, a compact gauge group as unexamined premises.

1. F01 · **Conservation.** Decide which premises of FR06 already give conservation, and give a consistent electrodynamics in which charge is not conserved.
2. F02 · **Compactness.** Show what a compact phase group adds. Give a consistent theory with two charges whose ratio is irrational.
3. F03 · **Monopole.** Derive the condition that one magnetic charge imposes on all electric charges. State every premise.
4. F04 · **Anomalies.** For the known fermions of one generation solve the conditions for quantum consistency of the charges. State what stays free and which premise removes it.
5. F05 · **Matrix.** Compare the three routes, state what remains assumed, and give one experiment for each fact.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R249/check.py`.
