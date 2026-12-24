# R294 · What fixes how charge couples to slow light?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidates](../../reconstruction/CANDIDATES.md). Reserved: case FR69, paper P183, evidence E-249.

**Question.** Light of very low frequency scatters from any charged body in a way that depends only on its charge and mass. The ledger premise of minimal coupling is used by five cases. Does the low-frequency behaviour of light force it, or only a part of it?

**Forbidden inputs.** Minimal coupling and the low-frequency scattering formula as unexamined premises.

1. F01 · **Low-frequency limit.** Derive the scattering of light at zero frequency from a charged body at rest. List every premise.
2. F02 · **The next order.** Decide what the term linear in frequency depends on, and which premises fix it.
3. F03 · **From the limit to minimal coupling.** Decide whether these limits force minimal coupling. Give countermodels that keep the limits and break it, or name the missing premise.
4. F04 · **Coherence.** Compare with FR48, FR56, FR64 and the ledger at commit a276b31: MCP and the cases that use it. Give the price.
5. F05 · **Answer.** Premise matrix and one experiment with a value from an opened source.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

A premise of an earlier case counts as removed only if every replacing premise is in the list, the derivation covers the case that uses it, and no loop arises. A new premise must be counted.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R294/check.py`.
