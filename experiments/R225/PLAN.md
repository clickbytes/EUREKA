# R225 · FR05 · Where does the uncertainty relation come from?

Proposed 2026-12-24. Coordinator: EUREKA fundamental reconstruction program. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md). Reserve P114, evidence E-180 after review.

Parents: R223 frozen plan (p=λk), P044/F03, P046.

**Question.** Is uncertainty a property of wave descriptions or a separate physical postulate?

**Forbidden inputs.** [x,p]=iħ or ΔxΔp≥ħ/2 before F03.

1. **F01 · Mathematics.** Prove Δx Δk≥1/2 for normalized square-integrable functions. State domain, finite-variance conditions and equality case.
2. **F02 · What waves alone say.** Add p=λk from FR04. Compare a classical wave whose |ψ|² is an energy or intensity density with a probability density. Give a classical countermodel that obeys F01 with no lower bound on ΔxΔp for its particles. Name the premise that turns the bound into a physical statement.
3. **F03 · Hilbert route.** Derive the Robertson bound from states, symmetric operators and the translation generator. Identify where ħ enters. Give a domain counterexample (angle and angular momentum on a circle).
4. **F04 · Preparation against disturbance.** Separate three statements: spread of a state, error of joint measurement, disturbance by measurement. Give an exact finite-dimensional example where the naive error-disturbance product vanishes.
5. **F05 · Premise matrix.** Include a phase-space model with a restriction on knowledge that reproduces the bound without quantum states. Decide whether the uncertainty relation alone selects quantum mechanics. Name the discriminating experiment.

## Common rules

Inputs visible, and expected outcomes were discussed before execution, so this is a reconstruction and not a blind derivation. STO 27f8d868ed16cc121bd908dd641cb5859611d6a4 and time-matters 4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1 are read-only. K≥0 or K<0 denotes the boost constant in s²/m², with 1/√K the invariant speed when K>0. It is not called c until a separate step identifies it with light. Tag every premise as STO, imported or new. A premise counts as needed only if a countermodel satisfies all the other listed premises. It counts as redundant only with a proof. Minimality holds only within the listed premises. Exact derivations and symbolic checks only. Published measurements may be cited with source, uncertainty and coupling assumptions, never fitted.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. Independent review is by a worker who derives the targets from this plan before reading the author's notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R225/check.py` and `.venv/bin/python tools/check.py --analytical --pins`.
