# R237 · FR17 · Can one shared metric be derived?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidate queue](../../reconstruction/CANDIDATES.md). Reserved: paper P126, evidence E-192.

**Question.** MET, RAT and NOF carry the equivalence principle in FR07 and FR09. Does self-consistent coupling of a spin-2 field force them?

**Forbidden inputs.** The equivalence principle, one metric, the full Einstein equations as premises.

1. F01 · **Linear coupling.** For a massless symmetric tensor field with gauge symmetry coupled linearly to several matter species, find which coupling constants are allowed.
2. F02 · **Soft emission.** State the theorem that relates long-wavelength emission to equal couplings, with exact premises and source. Verify the algebra at lowest order.
3. F03 · **Exits.** Give explicit alternatives: a massive tensor, an added scalar, two metrics, broken boosts. For each say which premise fails and whether equal fall survives.
4. F04 · **From equal coupling to one metric.** Decide what follows about RAT and NOF, and whether a universal coupling at lowest order gives one metric at all orders.
5. F05 · **Trade.** Compare the premises spent with the premises saved in FR07 and FR09. State whether the joint count of R231 can fall. Give the premise matrix and one experiment.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R237/check.py`.
