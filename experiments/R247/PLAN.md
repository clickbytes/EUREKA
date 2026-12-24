# R247 · FR29 · What forces the link between friction and fluctuations?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidate queue](../../reconstruction/CANDIDATES.md). Reserved: paper P136, evidence E-202.

**Question.** D=μkT and its general form connect noise and response. Which premises are needed, and what breaks the link?

**Forbidden inputs.** The Einstein relation, the fluctuation–dissipation theorem, detailed balance as unexamined premises.

1. F01 · **Stationary route.** From drift, diffusion and a Boltzmann equilibrium in every potential derive D=μkT. State the premises.
2. F02 · **Linear response.** Derive the general relation between response and correlation for a system in a canonical state. State the exact premises, classical and quantum.
3. F03 · **Mechanical bath.** From a particle coupled to many oscillators derive friction, noise and their relation. State which premise on the bath's initial state does the work.
4. F04 · **Exits.** Give exact solvable systems where the relation fails: two baths, an active particle, a driven particle. Name the premise that each one breaks.
5. F05 · **Matrix.** Relate the premises to FR11, FR18 and FR19, and give one experiment.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R247/check.py`.
