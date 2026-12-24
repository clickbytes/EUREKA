# R281 · FR58 · Can the heaviest cold star be derived without the flux law?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidate queue](../../reconstruction/CANDIDATES.md). Reserved: paper P170, evidence E-236.

**Question.** FR34 uses the conserved flux of gravity (FLX), Newtonian support and no relativity of gravity. The other cases derive the flux from the gravity equation. Can FR34 do the same, so that the entry leaves the list?

**Forbidden inputs.** The flux law and the limiting mass as unexamined premises.

1. F01 · **Weak field.** Derive the equation of support of FR34 from the gravity equation of FR09 with weak fields, and state each premise.
2. F02 · **The limit itself.** Decide whether the limiting mass exists when gravity is treated without the weak-field step, and how its value and its radius change.
3. F03 · **Where the reading breaks.** Bound the size of the corrections in terms of the star’s compactness, and say for which stars the restated case is valid.
4. F04 · **Price.** Recount FR34, FR08 and FR27. Say whether FLX can leave the whole list, what replaces it, and whether a loop arises.
5. F05 · **Matrix.** Relate the result to FR08, FR09, FR27 and FR34. List consistent alternatives and give one experiment with its limits.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

A premise of an earlier case counts as removed only if every replacing premise is in the list, the derivation covers the case that uses it, and no loop arises. A new premise must be counted.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R281/check.py`.
