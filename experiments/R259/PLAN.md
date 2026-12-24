# R259 · FR38 · What forces cross effects to be equal?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidate queue](../../reconstruction/CANDIDATES.md). Reserved: paper P148, evidence E-214.

**Question.** A temperature difference drives a current, and a voltage difference drives heat. Which premises make the two coefficients equal?

**Forbidden inputs.** Onsager reciprocity, a symmetric transport matrix.

1. F01 · **Derivation.** From time reversal, a thermal state and linear response derive the equality for a well-defined choice of forces and fluxes.
2. F02 · **Choice of variables.** Decide which changes of forces and fluxes keep the equality, and what the entropy production adds.
3. F03 · **Magnetic field.** State the equality with a field or rotation. Give a model where the matrix is not symmetric at fixed field.
4. F04 · **Removal.** Drop time reversal, the thermal state or linearity one at a time. Decide whether a small number of particles suffices.
5. F05 · **Matrix.** Relate the premises to FR11, FR28 and FR29. List the consistent alternatives, and give one experiment with its limits.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R259/check.py`.
