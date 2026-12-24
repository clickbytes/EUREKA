# R220 · FR01 · Which premises force E₀ = mc²?

Proposed 2026-12-24. Coordinator: EUREKA fundamental reconstruction program. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md). Reserve P109, evidence E-175 after review.

Parents: P001/F01–F09, P086/F01, F02 and F05, P095/F02 and F05, R176/F01, time-matters ARC-026, STO P1 and E3.

**Question.** Can rest energy and inertia come from one internal scale, without using the mass shell?

**Forbidden inputs.** E₀=mc², E²−p²/K=m²/K², a four-momentum norm, or an emission formula that already contains them.

**Allowed premises.** Free point body with a local first-order Lagrangian L(v) in inertial coordinates. Space and time translations. Rotations. Boosts from the ARC-026 family with one constant K, acting on the action up to a total derivative. Additive conservation of energy and momentum in processes seen from every inertial frame.

1. **F01 · Classification.** Find every C² rotation-invariant L(v) whose action is boost quasi-invariant, for K>0 and for K=0. Allow the total derivative explicitly. Show where strict invariance differs from quasi-invariance.
2. **F02 · One scale.** Compute p, E, inertial mass m and rest energy E₀ from F01. Test E₀=m/K. Treat the additive constant in L as a separate parameter B. Determine from conservation in all frames which information about B is physical.
3. **F03 · Galilean arm.** At K=0 show whether E₀ and m are independent and which quantities are conserved separately. Take the limit K→0 at fixed m.
4. **F04 · Composite bodies.** For a complete isolated system with conserved total energy and momentum that transform together, derive the inertia of internal energy. Show why the sum of constituent masses differs. State what fails for an open subsystem.
5. **F05 · Premise matrix.** For each allowed premise give a proof of redundancy or a countermodel that keeps the others. Include a nonrelativistic-looking dispersion, an anisotropic body, an open subsystem and a higher-derivative action.

Stop condition: if F01 silently needs the mass shell, record the obstruction and end the run.

## Common rules

Inputs visible, and expected outcomes were discussed before execution, so this is a reconstruction and not a blind derivation. STO 27f8d868ed16cc121bd908dd641cb5859611d6a4 and time-matters 4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1 are read-only. K≥0 or K<0 denotes the boost constant in s²/m², with 1/√K the invariant speed when K>0. It is not called c until a separate step identifies it with light. Tag every premise as STO, imported or new. A premise counts as needed only if a countermodel satisfies all the other listed premises. It counts as redundant only with a proof. Minimality holds only within the listed premises. Exact derivations and symbolic checks only. Published measurements may be cited with source, uncertainty and coupling assumptions, never fitted.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. Independent review is by a worker who derives the targets from this plan before reading the author's notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R220/check.py` and `.venv/bin/python tools/check.py --analytical --pins`.
