# R250 · FR30 · What forces a cost for erasing information?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidate queue](../../reconstruction/CANDIDATES.md). Reserved: paper P139, evidence E-205.

**Question.** Erasing one bit is said to cost at least kT ln 2 of heat. Which premises carry the bound?

**Forbidden inputs.** Landauer's bound, the second law as an unexamined premise.

1. F01 · **Identity.** From the premises of FR19 derive an exact balance for one system and one bath. State the bound that follows and its exact premises.
2. F02 · **Logical and physical steps.** Decide when a many-to-one map of memory states costs heat. Treat unequal well energies, unequal volumes and initial probabilities.
3. F03 · **Exits.** Give exact models that erase below the bound by dropping one premise each: correlations, a bath that is not thermal, another conserved quantity, a memory with side information.
4. F04 · **Finite resources.** Find how close a finite sequence of steps or a finite bath can come. State what is proved.
5. F05 · **Matrix.** Decide whether the bound contains more than FR19, resolve the demon in the same terms, and give one experiment.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R250/check.py`.
