# R270 · FR49 · What forces thermal states?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidate queue](../../reconstruction/CANDIDATES.md). Reserved: paper P159, evidence E-225.

**Question.** Four cases assume the weight e^(−E/kT) for a system or a bath, each on its own. FR18 derives it for a small part of a large system. Can one premise about work give it for all of them?

**Forbidden inputs.** The Boltzmann weight as an unexamined premise, the second law in the form of Carnot.

1. F01 · **No work from one copy.** Find all states from which no cyclic change of the energy operator extracts work on average.
2. F02 · **No work from many copies.** Decide what remains when no work can be drawn from any number of independent copies. State the role of the lowest state and of finite size.
3. F03 · **Two systems.** Decide whether the same demand on two different systems together gives a common temperature.
4. F04 · **Price.** Which of CSB, CAN and CWT follow, in which cases (FR19, FR20, FR29, FR30, FR42), and is the new premise weaker, stronger or the second law in other words?
5. F05 · **Matrix.** Relate the result to FR11, FR18 and FR19. List the consistent alternatives (conserved quantities besides energy, non-equilibrium steady states), and give one experiment with its limits.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

A premise of an earlier case counts as removed only if every replacing premise is in the list, the derivation covers the case that uses it, and no loop arises. A new premise must be counted.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R270/check.py`.
