# R269 · FR48 · What forces gauge symmetry?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidate queue](../../reconstruction/CANDIDATES.md). Reserved: paper P158, evidence E-224.

**Question.** FR17 and FR24 assume that each field keeps an identity among its equations. Can that follow from more basic demands: no negative probabilities, energy bounded below, locality and relativity?

**Forbidden inputs.** Gauge symmetry, general covariance.

1. F01 · **Free fields.** For a local relativistic field of spin 1 and of spin 2, massless and massive, find which quadratic actions have energy bounded below and no states of negative norm.
2. F02 · **Interactions.** Decide whether the same demands force the identity to survive interaction with a source. Treat a conserved and a non-conserved source.
3. F03 · **Mass.** Decide what the demands leave open when the field has a mass, and which limit loses modes.
4. F04 · **Price.** Does the premise IDN of the list, or part of GIT, follow? Name every premise that is used in its place.
5. F05 · **Matrix.** Relate the result to FR06, FR17, FR23, FR24 and FR44. List the consistent alternatives, and give one experiment with its limits.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

A premise of an earlier case counts as removed only if every replacing premise is in the list, the derivation covers the case that uses it, and no loop arises. A new premise must be counted.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R269/check.py`.
