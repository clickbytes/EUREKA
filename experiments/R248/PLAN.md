# R248 · FR28 · What forces the equations of fluids?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidate queue](../../reconstruction/CANDIDATES.md). Reserved: paper P137, evidence E-203.

**Question.** The Navier–Stokes equations follow from conservation, symmetry and one expansion. Which step carries the content?

**Forbidden inputs.** The Navier–Stokes equations, the Newtonian stress law, the second law as an unexamined premise.

1. F01 · **Balance.** From conservation of mass, momentum and energy with local fluxes derive the general form. State what symmetry of the stress needs.
2. F02 · **Constitutive law.** From boosts, rotations and first order in gradients derive the stress with two coefficients. Count the coefficients without parity or in two dimensions.
3. F03 · **Sign.** Decide whether the signs of the coefficients follow from entropy production or must be assumed. Give the route from FR11 or FR18 if there is one.
4. F04 · **Exits.** Give consistent alternatives: dependence on higher gradients, memory, boosts with K>0. Show what goes wrong with first-order relativistic theory and which premise repairs it.
5. F05 · **Matrix.** Find what microscopic premise fixes the coefficients, state where the expansion fails, and give one experiment.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R248/check.py`.
