# R255 · FR36 · What makes critical exponents universal?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidate queue](../../reconstruction/CANDIDATES.md). Reserved: paper P144, evidence E-210.

**Question.** Very different systems share the same exponents at a continuous phase transition. Which premises force this?

**Forbidden inputs.** Universality, the renormalization group as an unexamined premise.

1. F01 · **Mean field.** Derive the exponents from an analytic free energy. State the premise that makes them independent of the material, and what breaks it.
2. F02 · **Scaling relations.** From homogeneity of the free energy and of the correlations derive the relations between exponents. State which relation needs the dimension.
3. F03 · **Exact counterexample.** Give an exactly solvable system with exponents different from mean field, and one with exponents that vary continuously.
4. F04 · **Fixed points.** State the exact premises under which a flow with a fixed point gives equal exponents. Decide whether they are proved for any system used here.
5. F05 · **Matrix.** List what universality depends on, treat long-range forces and disorder, and give one experiment.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R255/check.py`.
