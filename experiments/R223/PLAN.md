# R223 · FR04 · Why E = ħω and p = ħk?

Proposed 2026-12-24. Coordinator: EUREKA fundamental reconstruction program. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md). Reserve P112, evidence E-178 after review.

Parents: P043/F02, P044/F03, P046/F01, R219/F02–F03, P109 (R220) if reviewed, atlas/parameter-hbar.md.

**Question.** Can energy and momentum come from time and space changes of one phase, and where does Planck's constant become necessary?

**Forbidden inputs.** E=ħω, p=ħk, [x,p]=iħ, the Schrödinger equation.

1. **F01 · Covariance.** Let the phase of a plane wave be an invariant scalar, so k is a covector. Find all boost- and rotation-equivariant maps from k to momentum p for timelike and for null k. Determine on which labels the factor λ in p=λk can depend.
2. **F02 · Velocity matching.** Require group velocity to equal particle velocity on one dispersion branch. Find the residual freedom (factor and constants) and compare with F01.
3. **F03 · Shared factor.** For waves that couple with additive phases and additive conserved momenta, prove when all λ agree. Give the exact nondegeneracy condition, the connected-graph version for many species, and countermodels for decoupled and collinear cases.
4. **F04 · Classical waves.** For a real or complex linear wave with a conserved wave action J, test whether E=Jω and P=Jk already hold for a classical packet or plane wave in a box. If so, state exactly what the quantum premise adds.
5. **F05 · Premise matrix and constant.** Decide which part fixes the universality of λ, which part fixes discreteness, and why no premise fixes the number. Name experiments that compare λ between species.

## Common rules

Inputs visible, and expected outcomes were discussed before execution, so this is a reconstruction and not a blind derivation. STO 27f8d868ed16cc121bd908dd641cb5859611d6a4 and time-matters 4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1 are read-only. K≥0 or K<0 denotes the boost constant in s²/m², with 1/√K the invariant speed when K>0. It is not called c until a separate step identifies it with light. Tag every premise as STO, imported or new. A premise counts as needed only if a countermodel satisfies all the other listed premises. It counts as redundant only with a proof. Minimality holds only within the listed premises. Exact derivations and symbolic checks only. Published measurements may be cited with source, uncertainty and coupling assumptions, never fitted.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. Independent review is by a worker who derives the targets from this plan before reading the author's notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R223/check.py` and `.venv/bin/python tools/check.py --analytical --pins`.
