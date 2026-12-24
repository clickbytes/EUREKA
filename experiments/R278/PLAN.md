# R278 · FR55 · What forces light to give momentum in proportion to its steps?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidate queue](../../reconstruction/CANDIDATES.md). Reserved: paper P167, evidence E-233.

**Question.** A light step of energy ħω carries momentum ħk, with the same constant as every other system. The list holds this as a separate entry (SPC). Which premises give it?

**Forbidden inputs.** Photons with a given momentum, one constant for energy and momentum, and the momentum of a mode as an unexamined premise.

1. F01 · **Classical ratio.** Derive the ratio of momentum to energy for a free wave packet, and state each premise, relativity and the wave equation among them.
2. F02 · **One step.** Decide whether equal energy steps and the classical ratio give the momentum of one step. Treat standing waves, packets of many frequencies and a wave in a medium separately.
3. F03 · **One event.** Decide what conservation gives for the recoil of one atom, and whether it needs averages or holds in each event.
4. F04 · **Price.** For each case that uses SPC, QNT or FLO, say whether an entry can leave, what replaces it, and whether the total falls.
5. F05 · **Matrix.** Relate the result to FR04, FR20 and FR47. List consistent alternatives and give one experiment with its limits.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

A premise of an earlier case counts as removed only if every replacing premise is in the list, the derivation covers the case that uses it, and no loop arises. A new premise must be counted.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R278/check.py`.
