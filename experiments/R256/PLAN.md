# R256 · FR35 · What forces Hooke's law?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidate queue](../../reconstruction/CANDIDATES.md). Reserved: paper P145, evidence E-211.

**Question.** For small loads deformation is proportional to force. Which premises give proportionality, and which give the number of elastic constants?

**Forbidden inputs.** Hooke's law, elastic energy as an unexamined premise.

1. F01 · **Linearity.** Decide what differentiability of the response gives and what a stable energy adds. Give a system with no linear regime.
2. F02 · **Constants.** From an energy, rotation invariance and symmetry count the constants for an isotropic and a cubic solid. State what changes without an energy.
3. F03 · **Rotation.** Decide which premise removes the rotation from the strain and makes the stress symmetric. Treat a prestressed body.
4. F04 · **Bounds.** Derive the bounds on Poisson's ratio and the condition for real wave speeds. State which premise each one needs.
5. F05 · **Matrix.** Compare with the fluid law of FR28, treat thermal fluctuations and thin sheets, and give one experiment.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R256/check.py`.
