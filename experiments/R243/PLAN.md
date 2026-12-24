# R243 · FR20 · What forces the spectrum of heat radiation?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidate queue](../../reconstruction/CANDIDATES.md). Reserved: paper P132, evidence E-198.

**Question.** Wien's displacement law, the T⁴ law and Planck's formula use different premises. Which premise carries the quantum step?

**Forbidden inputs.** Planck's formula, photons, the T⁴ law as premises.

1. F01 · **Universality.** Derive that the spectrum in an equilibrium cavity depends on frequency and temperature only. State the premises.
2. F02 · **Scaling.** Derive the general form ω³f(ω/T) and the T⁴ law from boosts, scale freedom and thermodynamics. State what changes in D dimensions.
3. F03 · **The function f.** From equal steps of action (FR04) and the canonical weight (FR18) derive f. Show what continuous action gives and where it fails.
4. F04 · **Fluctuations.** Decide whether the energy fluctuations determine f without assuming steps.
5. F05 · **Matrix.** Find another f consistent with all premises except the steps. Say which premises are shared with FR04, FR06, FR16 and FR18. Give one experiment.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R243/check.py`.
