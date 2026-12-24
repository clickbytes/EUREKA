# R280 · FR57 · What forces emission and absorption to be linked?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidate queue](../../reconstruction/CANDIDATES.md). Reserved: paper P169, evidence E-235.

**Question.** Three rates describe an atom in light: absorption, stimulated emission and spontaneous emission. Which premises fix their ratios?

**Forbidden inputs.** The Planck spectrum, the ratios of the three rates and the ladder of steps as unexamined premises.

1. F01 · **Thermal route.** Derive the ratios from equilibrium with radiation, and state each premise, the spectrum law and detailed balance among them.
2. F02 · **Dynamical route.** Derive the ratios from a linear coupling to one mode with equal steps.
3. F03 · **What is independent.** Decide which of the two routes contains the other, and whether spontaneous emission can be absent.
4. F04 · **Price.** For each case that uses OSP, CWT or CSB, say whether an entry can leave, what replaces it, and whether the total falls.
5. F05 · **Matrix.** Relate the result to FR18, FR20, FR47 and FR49. List consistent alternatives, classical light among them, and give one experiment with its limits.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

A premise of an earlier case counts as removed only if every replacing premise is in the list, the derivation covers the case that uses it, and no loop arises. A new premise must be counted.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R280/check.py`.
