# R233 · FR13 · When do laws of motion have an action?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidate queue](../../reconstruction/CANDIDATES.md). Reserved: paper P122, evidence E-188.

**Question.** FR01, FR04, FR06 and FR09 assume an action. What does that premise exclude?

**Forbidden inputs.** An action as given. Quantum path integrals, except in a clearly marked remark.

1. F01 · **Local test.** Derive the conditions under which a second-order system is the Euler–Lagrange system of some Lagrangian, for one and for two degrees of freedom.
2. F02 · **Countermodels.** Give a consistent deterministic law with no Lagrangian for its given variables, and show what auxiliary variables or a time-dependent factor can restore.
3. F03 · **Ambiguity.** Give inequivalent Lagrangians for the same equations and show which physical quantities differ: energy, momentum, quantization.
4. F04 · **First-order form.** Compare the existence of an action with the existence of a phase-space structure preserved by the flow. Decide which of the two the earlier cases really use.
5. F05 · **Necessity.** Replace ACT in FR01 and FR04 by the weakest premise that still gives their results, or show that none was found. Give the premise matrix and one experiment.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R233/check.py`.
