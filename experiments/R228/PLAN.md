# R228 · FR09 · Are Einstein's equations necessary?

Proposed 2026-12-24. Coordinator: EUREKA fundamental reconstruction program. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md). Reserve P117, evidence E-183 after review.

Parents: STO T4, E1b, E1c, E2, E4, E7, F1–F3, C1, C5, R224 and R227 frozen plans.

**Question.** Does objectivity with locality and energy-momentum conservation select Einstein's equations?

**Forbidden inputs.** The Einstein–Hilbert action as a premise, G_μν as a named object before F01 derives it.

1. **F01 · Linear uniqueness.** On flat space find every second-order, local, Lorentz-covariant, symmetric linear operator on h_μν whose divergence vanishes identically. Solve the coefficient system explicitly.
2. **F02 · Full theorem.** State the four-dimensional uniqueness theorem with its exact premises and a source. Verify independently what can be checked: contracted Bianchi identity, the Λ term, and the Gauss–Bonnet tensor vanishing in D=4 but not in D=5 on an explicit metric.
3. **F03 · Exits.** Give one explicit alternative for each dropped premise: higher derivatives, extra scalar, D>4, non-conserved source or trace-free equation. State the extra freedom and one observable each.
4. **F04 · STO test.** Compare the "metric only" premise with STO's selection rule that scale ratios be fields. Decide whether objectivity alone, the frozen sector E7, or the sequestered form C1 leads to Einstein's equations. Include local scale invariance with a compensating scalar.
5. **F05 · Coupling and matrix.** Fix the coupling from the Newtonian limit and say which earlier results it uses. Give the premise matrix and the discriminating experiments.

## Common rules

Inputs visible, and expected outcomes were discussed before execution, so this is a reconstruction and not a blind derivation. STO 27f8d868ed16cc121bd908dd641cb5859611d6a4 and time-matters 4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1 are read-only. K≥0 or K<0 denotes the boost constant in s²/m², with 1/√K the invariant speed when K>0. It is not called c until a separate step identifies it with light. Tag every premise as STO, imported or new. A premise counts as needed only if a countermodel satisfies all the other listed premises. It counts as redundant only with a proof. Minimality holds only within the listed premises. Exact derivations and symbolic checks only. Published measurements may be cited with source, uncertainty and coupling assumptions, never fitted.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. Independent review is by a worker who derives the targets from this plan before reading the author's notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R228/check.py` and `.venv/bin/python tools/check.py --analytical --pins`.
