# R271 · FR50 · What forces an accelerated charge to radiate?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidate queue](../../reconstruction/CANDIDATES.md). Reserved: paper P160, evidence E-226.

**Question.** An accelerated charge loses energy as light at the rate q²a²/(6πε₀c³). Which premises give this law, and which cases does it test?

**Forbidden inputs.** The Larmor formula, retarded fields as an unexamined premise.

1. F01 · **The rate.** Derive the rate from the premises of the light field, with the numerical factor and its frame.
2. F02 · **Which part is a choice.** Decide the role of the condition on incoming waves and of slow motion.
3. F03 · **Lowest order.** Compare the lowest radiating moment for fields of spin 0, 1 and 2, and state the rule that links them. Use FR44.
4. F04 · **Reaction.** Decide what energy balance gives for the force on the charge, and which statements fail for a point charge.
5. F05 · **Matrix.** Relate the result to FR06, FR23 and FR44. List the consistent alternatives (uniform acceleration, bound charges that do not radiate), and give one experiment with its limits.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

A premise of an earlier case counts as removed only if every replacing premise is in the list, the derivation covers the case that uses it, and no loop arises. A new premise must be counted.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R271/check.py`.
