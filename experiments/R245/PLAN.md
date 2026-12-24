# R245 · FR27 · What forces the Friedmann equations?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidate queue](../../reconstruction/CANDIDATES.md). Reserved: paper P134, evidence E-200.

**Question.** The expansion law is usually derived from general relativity. Which part follows from symmetry, which from Newtonian dynamics, and which from the field equations?

**Forbidden inputs.** The Friedmann equations, general relativity in targets 1 and 2.

1. F01 · **Symmetry.** From homogeneity and isotropy alone derive the form of the flow and of the metric. State what is not fixed.
2. F02 · **Newtonian dust.** Derive the expansion law for a uniform pressureless medium without general relativity. State the premises that replace a boundary condition at infinity.
3. F03 · **Pressure and constant term.** Find what must be added for pressure, radiation and Λ, and whether conservation plus one equation gives the other.
4. F04 · **Other laws.** Give a consistent expansion law with the same symmetry and conservation but a different dependence on density. Name the premise that it drops in FR09.
5. F05 · **Matrix.** Compare with FR10 and STO's frame of growing masses, treat averaging of an inhomogeneous medium, and give one experiment.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R245/check.py`.
