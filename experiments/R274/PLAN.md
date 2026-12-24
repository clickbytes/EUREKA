# R274 · FR51 · What forces space to be the same everywhere?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidate queue](../../reconstruction/CANDIDATES.md). Reserved: paper P163, evidence E-229.

**Question.** The list uses homogeneity of space and time (HOM), no preferred direction (ISO) and equal inertial frames (REL, BOO) as separate entries. Isotropy about every place looks stronger than isotropy about one. Which of these entries follow from it?

**Forbidden inputs.** Homogeneity, equality of moving frames and constant curvature as unexamined premises.

1. F01 · **Space.** For a connected three-dimensional space, decide whether isotropy about every point forces homogeneity. State the smoothness that the proof uses, and whether two points are enough.
2. F02 · **Time and motion.** Decide whether isotropy of space and time for every observer at every event forces homogeneity in time and the equality of moving frames.
3. F03 · **Laws, not space.** A space can be homogeneous while the law is not. Decide what isotropy of a law about every point gives for forces, couplings and wave equations.
4. F04 · **Price.** For each case that uses HOM, ISO, REL or BOO, say whether one entry can leave, what replaces it, and whether the total falls.
5. F05 · **Matrix.** Relate the result to FR02, FR12, FR16 and FR27. List consistent alternatives and give one experiment with its limits.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

A premise of an earlier case counts as removed only if every replacing premise is in the list, the derivation covers the case that uses it, and no loop arises. A new premise must be counted.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R274/check.py`.
