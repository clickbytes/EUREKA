# R252 · FR33 · What forces the flux quantum h/2e?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidate queue](../../reconstruction/CANDIDATES.md). Reserved: paper P141, evidence E-207.

**Question.** Magnetic flux through a superconducting ring comes in steps of h/2e. Which premises give steps, and which give the factor 2?

**Forbidden inputs.** The flux quantum, BCS theory as an unexamined premise.

1. F01 · **Steps.** From one single-valued complex order parameter with charge q and a region without current derive the steps. State every premise.
2. F02 · **Charge.** Decide what fixes q. Treat q = 2e, 4e, two condensates with different charges, and one-particle periodicity.
3. F03 · **Exactness.** Decide which corrections are excluded by the premises and which are not: thin walls, small rings, moving rings, material dependence.
4. F04 · **Exits.** Give consistent systems with fractional steps or none, and name the premise that each one drops.
5. F05 · **Matrix.** Compare the ac relation between voltage and frequency, relate the result to FR04 and FR23, and give one experiment.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R252/check.py`.
