# R258 · FR37 · What forces the link between refraction and absorption?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidate queue](../../reconstruction/CANDIDATES.md). Reserved: paper P147, evidence E-213.

**Question.** The refraction of a material at one frequency is tied to its absorption at all others. Which premises give the link?

**Forbidden inputs.** The Kramers–Kronig relations, analyticity in frequency as an unexamined premise.

1. F01 · **From cause to analyticity.** From a linear response that starts after its cause derive where the response function is analytic. State the exact condition at large times and high frequency.
2. F02 · **Relations.** Derive both relations. State what decay at high frequency is needed, and what replaces them for a conductor and for a response that does not decay.
3. F03 · **Converse.** Decide whether the relations imply that effect follows cause. Relate this to signals no faster than light.
4. F04 · **Exits.** Give models that drop one premise: a time-dependent, a nonlinear, an active and a spatially dispersive medium.
5. F05 · **Matrix.** Relate the premises to FR06, FR28 and FR29. List the consistent alternatives, and give one experiment with its limits.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R258/check.py`.
