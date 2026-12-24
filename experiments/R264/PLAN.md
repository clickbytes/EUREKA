# R264 · FR43 · What forces the uncertainty relation?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidate queue](../../reconstruction/CANDIDATES.md). Reserved: paper P153, evidence E-219.

**Question.** Position and momentum spreads have a smallest product. Which premises give the bound, and what does it say about measurement?

**Forbidden inputs.** The uncertainty relation, the commutator as an unexamined premise.

1. F01 · **Spread.** Derive the bound for position and momentum from waves and the relation between momentum and wavelength. State where the quantum enters.
2. F02 · **General pairs.** Derive the bound for two operators, and state when it is empty. Treat an angle and its angular momentum.
3. F03 · **Disturbance.** Separate the spread of a state from the disturbance by a measurement. Decide whether the simple error–disturbance product holds.
4. F04 · **Time and energy.** State which form is a theorem. Give a counterexample to a form that is not.
5. F05 · **Matrix.** Relate the premises to FR04, FR14 and FR15. List the consistent alternatives, and give one experiment with its limits.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R264/check.py`.
