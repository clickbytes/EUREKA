# R265 · FR44 · What forces the quadrupole law of gravitational waves?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidate queue](../../reconstruction/CANDIDATES.md). Reserved: paper P154, evidence E-220.

**Question.** Two orbiting bodies lose energy through gravitational waves at a rate set by the change of their quadrupole. Which premises give the law and its factor?

**Forbidden inputs.** The quadrupole formula, the field equations as an unexamined premise.

1. F01 · **Lowest order.** From conservation of mass, momentum and angular momentum derive why the first radiating term is the quadrupole. State which premise removes the dipole.
2. F02 · **Factor.** Derive the energy loss for the massless symmetric tensor field with the coupling of FR08. State every premise.
3. F03 · **Binary.** Derive the shrinking of a circular orbit and the rate of change of its frequency. State what one signal measures.
4. F04 · **Exits.** A scalar field, a massive field, more dimensions and bodies with different couplings. Name the premise each one drops.
5. F05 · **Matrix.** Relate the premises to FR08, FR09, FR10 and FR17. List the consistent alternatives, and give one experiment with its limits.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R265/check.py`.
