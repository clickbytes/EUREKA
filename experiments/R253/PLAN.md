# R253 · FR32 · What forces the quantized Hall conductance?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidate queue](../../reconstruction/CANDIDATES.md). Reserved: paper P142, evidence E-208.

**Question.** The Hall conductance is an integer times e²/h to high precision. Which premises give an integer, and which allow fractions?

**Forbidden inputs.** The quantized values, topology as an unexamined premise.

1. F01 · **Clean system.** From boosts or translations derive the conductance of a clean system in a magnetic field. Show why this alone gives no plateau.
2. F02 · **Band integer.** For non-interacting electrons in a periodic system with a gap prove that the conductance is an integer. State every premise.
3. F03 · **Flux insertion.** From a gap or mobility gap, gauge invariance and charge steps of e derive the steps for a general system. State the premise on the ground state.
4. F04 · **Fractions.** Give an exact state or argument with a fractional value and name the premise that it drops.
5. F05 · **Matrix.** State what carries the precision, relate the result to FR23 and FR33, and give one experiment.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R253/check.py`.
