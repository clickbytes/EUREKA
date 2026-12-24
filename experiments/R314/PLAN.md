# R314 · Measured comparison for heat, atoms, nuclei and solids

2026-12-24. Status: protocol, frozen before execution. [Roadmap](../../docs/STO-TRANSLATION-ROADMAP.md). Reserved evidence: E-269.

**Question.** For which of these cards does a published measurement test an observable that the card itself contains, how strong is it, and does it say anything about STO?

1. F01 · D4-01 to D4-05: gas law, populations, radiation law, engines, entropy.
2. F02 · D5-01 to D5-03: isotope shift, reduced mass, fine structure.
3. F03 · D6-02 to D6-05: pion, deuteron, muon, neutron–proton difference.
4. F04 · D9-01, D9-02, D9-04 and D9-05: density, resonators, cavities, gap.
5. F05 · D9-03: Josephson, von Klitzing and Kibble balance.

For each card give one verdict: **test** (the measurement could have contradicted a statement of STO), **imported law only** (it tests a law that STO takes over or is silent on), or **no match**. Only the first two count as a comparison. The verdict must name the measurement, its number with uncertainty, its level and its source. If no source is opened, the verdict is no match.

## Rules

Known results and expected outcomes are visible, so this is a translation and not a blind derivation. STO is read at its pinned commit and not edited. Units ħ = c = 1 for responses. Fixed: α, Yukawa couplings, pure numbers and the quantities named on each card. The share of the proton mass that follows v is the symbol `fp`; its value 0.048 is quoted in STO bridges.md (N5). Leave g-factors, nuclear binding and other strong-interaction numbers as named unknown responses when no source is opened. The status SILENT is a valid result. Exact or symbolic checks only, no simulation. Numbers only from opened sources, with uncertainty. A formula is not called new without a described search.

Stop a target when its card is proved, refuted or blocked by a named missing premise. Keep failed attempts. A separate worker reviews. Replay `.venv/bin/python experiments/R314/check.py`.
