# R227 · FR08 · Why does gravity fall with the square of distance?

Proposed 2026-12-24. Coordinator: EUREKA fundamental reconstruction program. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md). Reserve P116, evidence E-182 after review.

Parents: P039/F01, R207/F04–F05, R224 frozen plan, STO L8.

**Question.** Which parts of Newton's law come from three-dimensional geometry and conserved flux, and which need a dynamical law?

**Forbidden inputs.** The 1/r² form, the Poisson equation, G as a derived number.

1. **F01 · Geometry.** For a conserved flux with spherical symmetry in D dimensions, derive the radial law. State what conservation outside sources assumes.
2. **F02 · Mass product.** From superposition and equal opposite forces, derive when the force separates as G m₁m₂f(r). Use the passive, active and inertial masses of FR07.
3. **F03 · Characterization.** Find all central pair laws for which a uniform shell acts outside as a point at its centre, with and without a rescaled strength. Find the laws with zero force inside a shell. State which one flux conservation selects.
4. **F04 · Alternatives.** Verify a finite-range law, a nonlinear conserved-flux law with 1/r force, and extra dimensions, each against the listed premises. State the sign rule for exchange of spin 0, 1 and 2 as an imported or derived statement.
5. **F05 · Premise matrix.** Needed, redundant or unresolved. Give the discriminating tests: short-range torsion balance, orbital precession, galaxy-scale dynamics.

## Common rules

Inputs visible, and expected outcomes were discussed before execution, so this is a reconstruction and not a blind derivation. STO 27f8d868ed16cc121bd908dd641cb5859611d6a4 and time-matters 4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1 are read-only. K≥0 or K<0 denotes the boost constant in s²/m², with 1/√K the invariant speed when K>0. It is not called c until a separate step identifies it with light. Tag every premise as STO, imported or new. A premise counts as needed only if a countermodel satisfies all the other listed premises. It counts as redundant only with a proof. Minimality holds only within the listed premises. Exact derivations and symbolic checks only. Published measurements may be cited with source, uncertainty and coupling assumptions, never fitted.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. Independent review is by a worker who derives the targets from this plan before reading the author's notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R227/check.py` and `.venv/bin/python tools/check.py --analytical --pins`.
