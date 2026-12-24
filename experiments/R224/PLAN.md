# R224 · FR07 · Why m_g = m_i?

Proposed 2026-12-24. Coordinator: EUREKA fundamental reconstruction program. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md). Reserve P113, evidence E-179 after review.

Parents: P031/F01–F02, R175–R177, P106, P035/F01 and F04, P042/F01–F03, STO S2, S3, L12, E10, N2, O6, R220 frozen plan.

**Question.** Does equivalence follow from a common origin of mass, or does it need a separate coupling law?

**Definitions.** Inertial mass m_i, passive gravitational mass m_p and active gravitational mass m_a are three separate quantities, each with its own measurement.

**Forbidden inputs.** m_p=m_i, geodesic motion as a postulate, the equivalence principle.

1. **F01 · Passive against inertial.** From S=−∫A(x)dτ with one metric, derive m_i and m_p in the weak static limit. Obtain m_p/m_i as a function of the gradient of ln A. Give the exact condition for universality among species.
2. **F02 · Common origin tested.** Show by explicit models whether a common origin of mass is necessary and whether it is sufficient for universal free fall. Include one-origin matter coupled to species-dependent metrics, and many-origin matter with constant ratios.
3. **F03 · STO two-origin signal.** Derive the Eötvös parameter from S2 as composition difference times response of ln(v/Λ) to the potential. State signs, normalization and what a null result bounds.
4. **F04 · Active mass.** Derive what momentum conservation for two bodies implies for m_a/m_p. Give a countermodel without it. Distinguish internal pressure and gravitational binding (E10) from the point-body statement.
5. **F05 · Premise matrix.** Needed, redundant or unresolved for each premise, with the discriminating experiment for each surviving alternative and one published bound per experiment, read at source where possible.

## Common rules

Inputs visible, and expected outcomes were discussed before execution, so this is a reconstruction and not a blind derivation. STO 27f8d868ed16cc121bd908dd641cb5859611d6a4 and time-matters 4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1 are read-only. K≥0 or K<0 denotes the boost constant in s²/m², with 1/√K the invariant speed when K>0. It is not called c until a separate step identifies it with light. Tag every premise as STO, imported or new. A premise counts as needed only if a countermodel satisfies all the other listed premises. It counts as redundant only with a proof. Minimality holds only within the listed premises. Exact derivations and symbolic checks only. Published measurements may be cited with source, uncertainty and coupling assumptions, never fitted.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. Independent review is by a worker who derives the targets from this plan before reading the author's notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R224/check.py` and `.venv/bin/python tools/check.py --analytical --pins`.
