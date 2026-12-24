# R291 · Why can an unknown quantum state not be copied?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidates](../../reconstruction/CANDIDATES.md). Reserved: case FR66, paper P180, evidence E-246.

**Question.** No device copies every quantum state. This follows from linear evolution, and also from the ban on signals faster than allowed. Are these two reasons independent, and which premises of the list do they test?

**Forbidden inputs.** The impossibility of copying as an unexamined premise.

1. F01 · **Two routes.** Derive the impossibility from evolution that keeps the norm or is linear, and from no-signalling with entangled pairs. List every premise of each.
2. F02 · **Independence.** Decide whether one route contains the premises of the other. Give models that break one route and keep the other.
3. F03 · **What can be copied.** State which sets of states can be copied, and derive the best imperfect copy only as far as the listed premises force it.
4. F04 · **Coherence.** Compare with FR14, FR15 and FR25 and the ledger at commit a276b31: NRM, NOS, ENT, CND. Give the price.
5. F05 · **Answer.** Premise matrix, relation to classical information, and one experiment with a value from an opened source.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

A premise of an earlier case counts as removed only if every replacing premise is in the list, the derivation covers the case that uses it, and no loop arises. A new premise must be counted.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R291/check.py`.
