# R263 · FR42 · What forces the law of mass action?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidate queue](../../reconstruction/CANDIDATES.md). Reserved: paper P152, evidence E-218.

**Question.** At equilibrium a fixed ratio of concentrations depends only on temperature. Which premises give the ratio, and which give the rates?

**Forbidden inputs.** The law of mass action, chemical potentials as an unexamined premise.

1. F01 · **Equilibrium.** From Boltzmann weight, conserved atoms and independent molecules derive the constant ratio. State the role of counting identical molecules.
2. F02 · **Rates.** Decide whether equilibrium fixes the form of the reaction rate. Give rate laws with the same equilibrium.
3. F03 · **Cycles.** Derive the condition on rates around a cycle. State the premise that forbids a steady current.
4. F04 · **Exits.** Interacting molecules, few molecules, driven systems and quantum gases. Name the premise each one drops.
5. F05 · **Matrix.** Relate the premises to FR18, FR29 and FR38. List the consistent alternatives, and give one experiment with its limits.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R263/check.py`.
