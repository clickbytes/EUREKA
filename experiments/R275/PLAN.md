# R275 · FR52 · What forces motion to follow an action?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidate queue](../../reconstruction/CANDIDATES.md). Reserved: paper P164, evidence E-230.

**Question.** Eleven cases name the premise that laws follow from an action. FR13 says when a given law has one. Does reversible quantum evolution supply it for the classical limit?

**Forbidden inputs.** The stationary action, the path sum and the canonical equations as unexamined premises.

1. F01 · **From evolution to an action.** For linear reversible evolution of wave functions, state what is needed to obtain an action whose stationary paths carry the slow limit.
2. F02 · **Which classical laws appear.** Decide which classical force laws can arise in this way, and give laws with no action that cannot arise for a closed system.
3. F03 · **Fields.** Decide what carries over to a free field and to a field with interaction, and name the missing step.
4. F04 · **Price.** For each case that uses ACT, say whether the entry can leave, what replaces it, and whether the total falls.
5. F05 · **Matrix.** Relate the result to FR12, FR13 and FR14. List consistent alternatives, open systems among them, and give one experiment with its limits.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

A premise of an earlier case counts as removed only if every replacing premise is in the list, the derivation covers the case that uses it, and no loop arises. A new premise must be counted.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R275/check.py`.
