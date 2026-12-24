# R296 · Why do closed systems reach thermal states?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidates](../../reconstruction/CANDIDATES.md). Reserved: case FR71, paper P185, evidence E-251.

**Question.** A closed quantum system evolves reversibly, yet small parts of many such systems look thermal after some time, and parts of others do not. Which premises give this, and can they replace the ledger premises that put a Boltzmann weight in by hand?

**Forbidden inputs.** The Boltzmann weight, equal weight of states at equal energy, and "eigenstates look thermal" as unexamined premises.

1. F01 · **Most states.** Decide what follows for a small part when the state of the whole is typical in a narrow energy window. List every premise, with the measure used.
2. F02 · **Settling.** Derive a bound on how long and how far a small part stays from its time average. Name the condition on energy gaps and on the spread of the start over energy states. State whether it gives a time scale.
3. F03 · **Settled is not thermal.** Give exact countermodels that settle to a state that is not thermal, with extra conserved quantities. Name the premise that excludes them and decide whether it only restates the result.
4. F04 · **Coherence.** Compare with FR11, FR18, FR19, FR49 and the ledger at commit 25bff31: CSB, CPS, EQW and CAN, and the cases that use them. Give the price.
5. F05 · **Answer.** Premise matrix and one experiment that separates systems that become thermal from systems that do not, with a value from an opened source.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

A premise of an earlier case counts as removed only if every replacing premise is in the list, the derivation covers the case that uses it, and no loop arises. A new premise must be counted.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R296/check.py`.
