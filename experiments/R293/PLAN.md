# R293 · Why does old heat radiation keep its spectrum while space expands?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidates](../../reconstruction/CANDIDATES.md). Reserved: case FR68, paper P182, evidence E-248.

**Question.** The radiation from the early universe still has the spectrum of heat, although nothing keeps it in balance. Which premises force this, and do the rows on heat radiation and on expansion agree?

**Forbidden inputs.** The preserved spectrum and the law that temperature falls with the expansion as unexamined premises.

1. F01 · **Preservation.** Derive that a thermal spectrum stays thermal with T(1+z)⁻¹ scaling. List every premise and find out for which spectra and which particles this holds.
2. F02 · **What is not needed.** Decide whether the equation of gravity, balance with matter, the exact symmetry of the expansion or Planck’s law is used.
3. F03 · **What would distort it.** Give a countermodel for each premise: absorbed or created light, energy added late, mass, frequency-dependent loss, rays that do not follow one cone.
4. F04 · **Coherence.** Compare with FR10, FR20, FR27 and the ledger at commit a276b31. Give the price.
5. F05 · **Answer.** Premise matrix and one experiment with a value from an opened source.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

A premise of an earlier case counts as removed only if every replacing premise is in the list, the derivation covers the case that uses it, and no loop arises. A new premise must be counted.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R293/check.py`.
