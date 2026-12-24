# R226 · FR06 · Why does light move at the limiting speed?

Proposed 2026-12-24. Coordinator: EUREKA fundamental reconstruction program. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md). Reserve P115, evidence E-181 after review.

Parents: R144, R84 (Proca), R218/F01 and F05, R219/F05, STO O1, T3, R221 frozen plan.

**Question.** How much of electrodynamics follows from causal structure, locality and symmetry?

**Forbidden inputs.** Maxwell's equations, c²=1/(ε₀μ₀), photon masslessness.

1. **F01 · Quadratic classification.** List every local Lorentz-invariant Lagrangian for one real vector field that is quadratic and has at most two derivatives, up to total derivatives. Find which members have energy bounded below. Decide whether gauge symmetry must be postulated.
2. **F02 · Mass.** Separate Maxwell and Proca. Test which of gauge symmetry, scale freedom and vanishing trace (STO O1 for light) removes the mass term. State whether T=0 for light is a premise or a consequence.
3. **F03 · Linearity.** Drop linearity while keeping gauge symmetry, Lorentz symmetry and zero trace. Exhibit or refute surviving nonlinear theories. State the propagation cone on a background field.
4. **F04 · Speed.** Derive the characteristic cone from F01 and prove that the wave speed equals 1/√K. Give a two-cone countermodel in which matter and light have different constants and name the broken premise. Explain the unit role of ε₀ and μ₀.
5. **F05 · Premise matrix.** Include charge conservation and coupling to matter. Name discriminating experiments: photon mass, vacuum birefringence, dispersion and comparison of the light cone with the limiting speed of matter.

## Common rules

Inputs visible, and expected outcomes were discussed before execution, so this is a reconstruction and not a blind derivation. STO 27f8d868ed16cc121bd908dd641cb5859611d6a4 and time-matters 4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1 are read-only. K≥0 or K<0 denotes the boost constant in s²/m², with 1/√K the invariant speed when K>0. It is not called c until a separate step identifies it with light. Tag every premise as STO, imported or new. A premise counts as needed only if a countermodel satisfies all the other listed premises. It counts as redundant only with a proof. Minimality holds only within the listed premises. Exact derivations and symbolic checks only. Published measurements may be cited with source, uncertainty and coupling assumptions, never fitted.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. Independent review is by a worker who derives the targets from this plan before reading the author's notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R226/check.py` and `.venv/bin/python tools/check.py --analytical --pins`.
