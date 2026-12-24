# R238 · FR18 · What forces exp(−E/kT)?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidate queue](../../reconstruction/CANDIDATES.md). Reserved: paper P127, evidence E-193.

**Question.** Does the Boltzmann distribution follow from counting, from additivity, or from an entropy principle, and what does each route assume?

**Forbidden inputs.** The canonical distribution, maximum entropy as an unexamined principle, temperature defined by the result.

1. F01 · **Bath route.** From equal weight of states of a closed system derive the distribution of a small part. State the exact conditions on the bath, with a finite bath whose exact result differs.
2. F02 · **Composition route.** If the weight depends on energy only and independent systems factorize, find all weights. State the regularity assumption and the role of additive energy.
3. F03 · **Entropy route.** State which entropy properties select the logarithmic form and the exponential. Give an entropy that yields a power law and name the property it breaks.
4. F04 · **Dynamics.** Decide whether a detailed-balance rule with one bath forces the exponential, and give a stationary state of a driven system that is not of this form.
5. F05 · **Matrix.** Say which premises are shared with FR11, treat long-range forces and conserved quantities other than energy, and give one experiment.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R238/check.py`.
