# R276 · FR53 · What forces momentum to be conserved?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidate queue](../../reconstruction/CANDIDATES.md). Reserved: paper P165, evidence E-231.

**Question.** Six cases name conservation of energy and momentum in every frame (CON). FR28 found that energy conservation in every slowly moving frame gives momentum and mass conservation for a fluid. Does this hold in general, with a finite speed limit too?

**Forbidden inputs.** Momentum conservation, mass conservation and the relation of energy to momentum as unexamined premises.

1. F01 · **Slow frames.** Derive what energy conservation in every uniformly moving frame gives for collisions, and state each premise on the energy of a free body.
2. F02 · **Finite speed limit.** Do the same with boosts of finite K. State how many frames are needed.
3. F03 · **Fields and continuous motion.** Decide whether the result holds during an interaction, when a field or potential stores energy.
4. F04 · **Price.** For each case that uses CON or EAF, say whether an entry can leave or be weakened, and whether the total falls.
5. F05 · **Matrix.** Relate the result to FR01, FR12 and FR28. List consistent alternatives and give one experiment with its limits.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

A premise of an earlier case counts as removed only if every replacing premise is in the list, the derivation covers the case that uses it, and no loop arises. A new premise must be counted.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R276/check.py`.
