# R251 · FR31 · Is the third law independent of the others?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidate queue](../../reconstruction/CANDIDATES.md). Reserved: paper P140, evidence E-206.

**Question.** The entropy difference between states vanishes as T goes to zero, and absolute zero cannot be reached in finitely many steps. Which premises give each statement?

**Forbidden inputs.** The third law in any form as a premise.

1. F01 · **Independence.** Give thermodynamically consistent systems that violate the heat statement. Decide whether FR18 excludes them.
2. F02 · **Spectrum.** For a quantum system in a Boltzmann state find what the entropy does as T goes to zero. State the role of the ground states and of the order of limits with system size.
3. F03 · **Unattainability.** Decide the logical relation between the heat statement and unattainability in finitely many steps, with a counterexample for each direction that fails.
4. F04 · **Resources.** Under the premises of FR19 bound the lowest temperature or the purity that a finite bath can give.
5. F05 · **Matrix.** Treat residual entropy and glasses, name the premise that carries the law, and give one experiment.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R251/check.py`.
