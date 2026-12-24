# R262 · FR41 · What forces the four-fifths law of turbulence?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidate queue](../../reconstruction/CANDIDATES.md). Reserved: paper P151, evidence E-217.

**Question.** In strong turbulence one average of velocity differences is fixed by the energy flow alone. Which premises give the law and its number?

**Forbidden inputs.** The four-fifths law, scaling theory of turbulence.

1. F01 · **Balance.** From the fluid equations derive the exact balance for velocity differences. State the premises on averages and smoothness.
2. F02 · **Number.** Derive 4/5 from isotropy and incompressibility. Give the value in D dimensions and state what the plane changes.
3. F03 · **Limits.** Separate the limits of large size, small viscosity and long time. State the assumption that energy loss stays finite, and whether it is proved.
4. F04 · **What does not follow.** Decide whether the 5/3 spectrum follows. Give a counterexample or the missing premise.
5. F05 · **Matrix.** Relate the premises to FR28 and FR36. List the consistent alternatives, and give one experiment with its limits.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R262/check.py`.
