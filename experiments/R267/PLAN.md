# R267 · FR46 · What forces flow without friction?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidate queue](../../reconstruction/CANDIDATES.md). Reserved: paper P156, evidence E-222.

**Question.** Liquid helium flows through narrow gaps without friction below a certain speed. Which premises give such flow and its speed limit?

**Forbidden inputs.** Superfluidity, Landau’s critical speed as an unexamined premise.

1. F01 · **Speed limit.** From conservation of energy and momentum derive the speed below which a moving body cannot excite the fluid. State the premises on the spectrum and the frame.
2. F02 · **Not sufficient.** Decide whether the condition gives persistent flow. Compare a condensate without interactions, an interacting one and a normal system with the same condition.
3. F03 · **Circulation.** Derive the steps of circulation and state what keeps a current from decaying. Relate this to FR33.
4. F04 · **Two densities.** Define the superfluid and the normal density by response. Decide their values at zero temperature with and without a fixed background.
5. F05 · **Matrix.** Relate the premises to FR18, FR33 and FR39. List the consistent alternatives, and give one experiment with its limits.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R267/check.py`.
