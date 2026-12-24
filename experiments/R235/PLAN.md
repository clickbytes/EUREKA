# R235 · FR15 · What forces P=|ψ|²?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidate queue](../../reconstruction/CANDIDATES.md). Reserved: paper P124, evidence E-190.

**Question.** FR05 needs the outcome rule as a premise. Can it be derived from weaker premises?

**Forbidden inputs.** The Born rule, the trace rule.

1. F01 · **Conservation route.** Among local densities f(ψ) find those whose total is conserved by every linear unitary evolution. State the exact class of evolutions needed.
2. F02 · **Frame functions.** State Gleason's theorem with its premises and source. Verify what can be checked, and give an explicit non-quadratic probability rule in two dimensions.
3. F03 · **Tensor products.** Test whether additivity for independent systems with P=f(|ψ|²) selects f. State regularity assumptions.
4. F04 · **Signalling.** Show for one alternative rule whether separated measurements can signal. State which premises this uses.
5. F05 · **Matrix.** Compare the routes, list the shared premise that none removes, and name one experiment that tests deviations, for example three-path interference.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R235/check.py`.
