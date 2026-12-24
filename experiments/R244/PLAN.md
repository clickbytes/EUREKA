# R244 · FR22 · What forces the Dirac equation and g=2?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidate queue](../../reconstruction/CANDIDATES.md). Reserved: paper P133, evidence E-199.

**Question.** FR14 gave the free equation of one component. What forces four components, a first-order equation and the magnetic moment?

**Forbidden inputs.** The Dirac equation, gamma matrices, g=2 as premises.

1. F01 · **First order.** From a first-order linear equation whose solutions obey the relativistic frequency relation derive the algebra of its matrices and the least number of components in one, two and three dimensions.
2. F02 · **Alternatives.** Give other linear equations with the same frequency relation, at least one with fewer components and one of second order. Name the premise that each one drops.
3. F03 · **Density.** Decide which premise gives a positive conserved density, and what happens to the sign of the frequency. Compare with FR14.
4. F04 · **Magnetic moment.** Derive g=2 from the free equation and the simplest coupling. Give a coupling with every symmetry and another g. Decide whether g=2 needs relativity.
5. F05 · **Matrix.** State what remains open, the relation to FR21, and one experiment.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R244/check.py`.
