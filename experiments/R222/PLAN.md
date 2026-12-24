# R222 · FR03 · Why do moving clocks slow down?

Proposed 2026-12-24. Coordinator: EUREKA fundamental reconstruction program. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md). Reserve P111, evidence E-177 after review.

Parents: P022/F03–F04, P043/F02, P044/F01–F02, P045/F02, P017/F01, STO O2, P1, E3, E6 and E6d, R220 frozen plan.

**Question.** Can clock behaviour be derived from internal dynamics, without assuming that an ideal clock reads geometric proper time?

**Forbidden inputs.** The clock postulate, dτ as a reading, or E3 used as a mechanism.

**Allowed premises.** An isolated clock with one internal cyclic degree of freedom and action variable J. Its total Hamiltonian H(P,J) depends on total momentum and on J. Boost covariance with constant K.

1. **F01 · Rate law.** From the covariant H(P,J) derive the lab rate of the internal angle at fixed P. Express it with the coordinate velocity. Find the exact condition on H for a factor that is the same for every internal process. Treat K=0.
2. **F02 · Solution mapping.** Prove the general statement: if all constituents and interactions share one boost symmetry, every periodic internal solution has a moving image with a longer period. State what preparation must guarantee that the moving clock is that image.
3. **F03 · Broken sharing.** Give a clock model where one process has a different boost constant or a nonzero additive share. Compute the velocity dependence of the ratio of two clocks at common velocity and at fixed momentum. Compare P022/F04 and P044/F01.
4. **F04 · What is counted.** Separate Compton phase, transition beat phase and geometric proper time. Test accelerated motion: give the condition under which the rate depends on the instantaneous velocity only, and an explicit clock that violates it.
5. **F05 · Premise matrix.** Needed, redundant or unresolved for each premise. State whether time dilation is independent of FR01 once a clock is an isolated body with internal energy levels. Name the discriminating clock comparison.

## Common rules

Inputs visible, and expected outcomes were discussed before execution, so this is a reconstruction and not a blind derivation. STO 27f8d868ed16cc121bd908dd641cb5859611d6a4 and time-matters 4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1 are read-only. K≥0 or K<0 denotes the boost constant in s²/m², with 1/√K the invariant speed when K>0. It is not called c until a separate step identifies it with light. Tag every premise as STO, imported or new. A premise counts as needed only if a countermodel satisfies all the other listed premises. It counts as redundant only with a proof. Minimality holds only within the listed premises. Exact derivations and symbolic checks only. Published measurements may be cited with source, uncertainty and coupling assumptions, never fitted.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. Independent review is by a worker who derives the targets from this plan before reading the author's notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R222/check.py` and `.venv/bin/python tools/check.py --analytical --pins`.
