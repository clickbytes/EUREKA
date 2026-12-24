# R268 · FR47 · What forces energy to come in steps?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidate queue](../../reconstruction/CANDIDATES.md). Reserved: paper P157, evidence E-223.

**Question.** The energy of light of one frequency comes in equal steps ħω. The first synthesis and the second need this as a premise, and need one step for all fields. Which premises give it?

**Forbidden inputs.** Photons, the ladder of steps, one ħ for all fields as an unexamined premise.

1. F01 · **One mode.** State what must be assumed so that the amplitude of a free-field mode obeys the wave rules of a particle. Derive the steps and the lowest energy from it.
2. F02 · **One constant for all.** Decide whether two systems with different constants λ, or one with λ and one classical, can exchange energy and keep the outcome rules. Separate a proof from a model.
3. F03 · **Transitions.** Decide whether a coupling of power k changes the number of steps by k, and at which order.
4. F04 · **Price.** Which of the premises QNT, SPC, CNT and OSP go, what replaces them, and does the total fall?
5. F05 · **Matrix.** Relate the result to FR04, FR14 and FR20. List the consistent alternatives (classical field with quantum matter among them), and give one experiment with its limits.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

A premise of an earlier case counts as removed only if every replacing premise is in the list, the derivation covers the case that uses it, and no loop arises. A new premise must be counted.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R268/check.py`.
