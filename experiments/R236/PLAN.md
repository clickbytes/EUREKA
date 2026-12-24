# R236 · FR16 · Does any law select three space dimensions?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidate queue](../../reconstruction/CANDIDATES.md). Reserved: paper P125, evidence E-191.

**Question.** DIM is an input in FR06, FR08 and FR09. Can another premise replace it?

**Forbidden inputs.** D=3 as an assumption in any derivation. The existence of observers as a physical law.

1. F01 · **Orbits.** With the flux law in D dimensions, find where circular orbits are stable and where bound orbits exist. State what changes for Yukawa and relativistic corrections.
2. F02 · **Atoms.** With the same flux law for charge and the wave equation of FR14 for the K=0 case, find where the energy is bounded below and where a discrete ground state exists.
3. F03 · **Waves.** Find the dimensions in which sharp signals stay sharp, and in which they also keep their shape. State the class of wave equations.
4. F04 · **Fields.** Find the dimensions in which free Maxwell theory has no scale, in which gravity with only a metric has propagating waves, and in which its equation is unique.
5. F05 · **Verdict.** Decide for each argument whether it selects D=3 from laws, from the existence of a kind of system, or from an observation. Give the premise matrix, an escape for each argument and one experiment.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R236/check.py`.
