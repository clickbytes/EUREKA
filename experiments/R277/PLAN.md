# R277 · FR54 · What forces energy to have a lowest value?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidate queue](../../reconstruction/CANDIDATES.md). Reserved: paper P166, evidence E-232.

**Question.** Six cases name the premise that energy is bounded below (BND). Can thermal equilibrium, stability or relativity supply it?

**Forbidden inputs.** A lowest energy, positive energy of free particles and the thermal weight as unexamined premises.

1. F01 · **Thermal equilibrium.** Decide whether the existence of a thermal state at one positive temperature forces a lowest energy, for a finite system, for an infinite one and for a classical one.
2. F02 · **No endless work.** Decide whether the demand that a system gives only a finite amount of work forces a lowest energy.
3. F03 · **Relativity.** For a particle or field with equal inertial frames, relate the sign of the energy to the direction of its energy–momentum vector. Say what is still open.
4. F04 · **Price.** For each case that uses BND, say whether the entry can leave, what replaces it, and whether the total falls.
5. F05 · **Matrix.** Relate the result to FR21, FR40, FR48 and FR49. List consistent alternatives, among them systems with an unbounded but stable motion, and give one experiment with its limits.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

A premise of an earlier case counts as removed only if every replacing premise is in the list, the derivation covers the case that uses it, and no loop arises. A new premise must be counted.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R277/check.py`.
