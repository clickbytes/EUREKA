# R239 · FR24 · What forces gauge interactions of Yang–Mills type?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidate queue](../../reconstruction/CANDIDATES.md). Reserved: paper P128, evidence E-194.

**Question.** FR06 obtained Maxwell's theory for one vector field. What do the same premises give for several interacting vector fields?

**Forbidden inputs.** Gauge symmetry, a gauge group, the Yang–Mills Lagrangian as premises.

1. F01 · **Cubic terms.** For N massless vector fields with shared boosts and scale-free couplings, find all cubic interactions that keep the free counting of polarizations.
2. F02 · **Closure.** From consistency at the next order derive the condition on the coupling constants, and decide whether it makes them structure constants of a Lie algebra.
3. F03 · **Positivity.** Find what bounded energy requires of the algebra. Give an algebra that satisfies closure and fails here.
4. F04 · **Exits.** Give explicit alternatives: massive vectors, Born–Infeld type terms, two-form fields, fixed backgrounds. Name the premise that each one drops.
5. F05 · **Matter and limits.** Decide what follows for charges of matter fields, whether the group is selected, and what separates this from FR06. Give the premise matrix and one experiment.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R239/check.py`.
