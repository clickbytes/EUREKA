# R297 · Do cause, effect and relativity force local equations?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidates](../../reconstruction/CANDIDATES.md). Reserved: case FR72, paper P186, evidence E-252.

**Question.** Eight cases use the premise that the field equations are local. For seven of them it is unresolved whether they need it. Does locality follow if no effect precedes its cause in any frame, or can equations with a spread kernel respect both?

**Forbidden inputs.** Locality of the equations, a finite number of derivatives, and a local action as unexamined premises.

1. F01 · **The linear response.** For one linear field, derive what cause before effect in every frame demands of its response. List every premise.
2. F02 · **Nonlocal examples.** Build linear equations that are not local and keep causality and relativity, or prove that there are none under stated premises. Include a field coupled to a hidden second field that has been solved for.
3. F03 · **What restores locality.** Decide which added premise (no hidden fields, a finite set of starting data, positive energy) makes the equations local, and whether it only restates locality.
4. F04 · **Coherence.** Compare with FR06, FR09, FR12, FR17, FR22, FR24, FR48, FR58 and FR64 and the ledger at commit 25bff31: LOC. Give the price.
5. F05 · **Answer.** Premise matrix and one experiment with a value from an opened source, or a proof that none of the listed ones separates the two.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

A premise of an earlier case counts as removed only if every replacing premise is in the list, the derivation covers the case that uses it, and no loop arises. A new premise must be counted.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R297/check.py`.
