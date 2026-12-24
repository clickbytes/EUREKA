# R221 · FR02 · What forces the Lorentz transformations?

Proposed 2026-12-24. Coordinator: EUREKA fundamental reconstruction program. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md). Reserve P110, evidence E-176 after review.

Parents: time-matters ARC-026 (family verified, uniqueness cited only), R177/F05 (null cones fix the conformal class), STO O1 and F1, P018/F01 on synchronization.

**Question.** Does causal structure force the Lorentz form, and which extra symmetries are needed?

**Forbidden inputs.** Constancy of the speed of light, the Minkowski interval as a premise in the symmetry route, γ.

1. **F01 · Symmetry route.** One space dimension first. From homogeneity (linearity), relativity (closure and inverses in one group), spatial reflection symmetry and continuity, derive the one-parameter family with constant K. Prove reciprocity from the premises or list it as one. Extend to three dimensions with rotations.
2. **F02 · Sign of K.** Show exactly what goes wrong for K<0 and state the premise that excludes it. Show that K=0 satisfies every premise of F01, so a finite invariant speed is an independent input.
3. **F03 · Causal route.** Start from an invariant light cone in place of relativity of speed. Derive the linear maps that preserve the cone. Show the leftover dilation and which premise removes it. Test whether the matter-carried scale of STO O1 can do so. Give the 1+1 nonlinear counterexample and cite the higher-dimensional theorem.
4. **F04 · Removal controls.** Drop isotropy, relativity, homogeneity and group closure one at a time. Give an explicit transformation law for each and verify that the remaining premises hold.
5. **F05 · Operational K.** Express K through relative speeds of three frames, without light signals. State the role of synchronization and what identifies 1/√K with the speed of light. Hand this link to FR06.

## Common rules

Inputs visible, and expected outcomes were discussed before execution, so this is a reconstruction and not a blind derivation. STO 27f8d868ed16cc121bd908dd641cb5859611d6a4 and time-matters 4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1 are read-only. K≥0 or K<0 denotes the boost constant in s²/m², with 1/√K the invariant speed when K>0. It is not called c until a separate step identifies it with light. Tag every premise as STO, imported or new. A premise counts as needed only if a countermodel satisfies all the other listed premises. It counts as redundant only with a proof. Minimality holds only within the listed premises. Exact derivations and symbolic checks only. Published measurements may be cited with source, uncertainty and coupling assumptions, never fitted.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. Independent review is by a worker who derives the targets from this plan before reading the author's notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R221/check.py` and `.venv/bin/python tools/check.py --analytical --pins`.
