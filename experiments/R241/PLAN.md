# R241 · FR21 · What forces the exclusion principle and the link with spin?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidate queue](../../reconstruction/CANDIDATES.md). Reserved: paper P130, evidence E-196.

**Question.** Which premises give symmetric or antisymmetric states only, and which tie the sign to the spin?

**Forbidden inputs.** The exclusion principle, anticommutators or the spin–statistics theorem as premises.

1. F01 · **Exchange.** For identical particles find the possible exchange behaviour in D≥3 and D=2. State the role of the configuration space and of one-component wave functions.
2. F02 · **Exclusion.** Derive exclusion from antisymmetry, and give a consistent exchange behaviour between the two usual ones.
3. F03 · **Fields.** For free fields with shared boosts, show what fails when a spin-0 field is quantized with anticommutators and a spin-1/2 field with commutators.
4. F04 · **Without boosts.** Decide whether the link survives at K=0. Give a consistent Galilean model that breaks it or prove that there is none.
5. F05 · **Matrix.** Say which premises are used: positive energy, locality, dimension, positive norm. Give one experiment with its bound.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R241/check.py`.
