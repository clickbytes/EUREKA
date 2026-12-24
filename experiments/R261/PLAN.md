# R261 · FR40 · What forces matter and antimatter to have equal mass?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidate queue](../../reconstruction/CANDIDATES.md). Reserved: paper P150, evidence E-216.

**Question.** Particle and antiparticle have equal masses and lifetimes as far as measured. Which premises force this?

**Forbidden inputs.** The CPT theorem, equal masses.

1. F01 · **Free fields.** From locality, relativity and positive energy derive a partner of equal mass and opposite charge. State which premise forces the partner.
2. F02 · **Interactions.** State exact premises of a CPT proof for local couplings. Derive it for scalar and spin-1/2 fields with a finite number of terms.
3. F03 · **Removal.** Drop locality, relativity or finitely many components one at a time and give a model with unequal masses, or prove that none exists in the class.
4. F04 · **What is not forced.** Decide what C, P, T and CP symmetry can do. Relate CPT to equal decay rates.
5. F05 · **Matrix.** Relate the premises to FR02, FR21 and FR22. List the consistent alternatives, and give one experiment with its limits.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R261/check.py`.
