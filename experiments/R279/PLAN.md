# R279 · FR56 · What do massless quanta of low energy demand?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidate queue](../../reconstruction/CANDIDATES.md). Reserved: paper P168, evidence E-234.

**Question.** Emission of a massless quantum of very low energy is known to demand a conserved charge for spin one and one universal coupling for spin two. Which premises does the argument use, and which entries of the list could it replace?

**Forbidden inputs.** Charge conservation, equal fall and gauge symmetry of the interacting theory as unexamined premises.

1. F01 · **Spin one.** Derive what a process amplitude must satisfy when a massless spin-one quantum of low energy is emitted, and state each premise on the amplitude.
2. F02 · **Spin two.** Do the same for spin two, with momentum conservation and enough independent processes stated.
3. F03 · **Higher spin and mass.** Decide what happens for spin above two and for a small mass, and where the argument stops.
4. F04 · **Price.** For each case that uses CHG, IDN, BLK or GIT, say whether an entry can leave, what replaces it, and whether the total falls.
5. F05 · **Matrix.** Relate the result to FR17, FR23, FR24, FR40 and FR48. List consistent alternatives and give one experiment with its limits.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

A premise of an earlier case counts as removed only if every replacing premise is in the list, the derivation covers the case that uses it, and no loop arises. A new premise must be counted.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R279/check.py`.
