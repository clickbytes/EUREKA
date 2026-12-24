# R320 · How fast may v/Λ change under any allowed law?

2026-12-24. Status: protocol, frozen before execution. Follows gate G3 of the [work graph](../../docs/WORK-GRAPH.md), after the first review of [R319](../R319/review.md). Reserved evidence: E-275. A rough estimate by the coordinator is known in advance: the ceiling on today's drift may lie near 10⁻¹⁶ per year, close to the clock limit.

**Question.** STO fixes no law for v/Λ. Does the whole class of laws found in R319 still obey a common ceiling, from free fall and from the energy in the moving field, without choosing a law?

1. F01 · **Ceiling today.** Derive the largest drift of v/Λ for one light canonical field with any potential, from the free-fall limit and the kinetic share of the energy. State every premise.
2. F02 · **Ceiling over history.** Bound the total shift since recombination and since helium formation in the same way.
3. F03 · **Two fields, and nonlinear coupling.** Say which parts survive and give an explicit case that evades the ceiling if there is one.
4. F04 · **Against clocks.** Compare with the corrected clock limit and with what nuclear clocks could reach. State what a detected drift above the ceiling would exclude.
5. F05 · **Prior work.** Search for earlier versions and label the result.

## Rules

Known results and expected outcomes are visible, so this is a translation and not a blind derivation. STO is read at its pinned commit and not edited. Units ħ = c = 1 for responses. Fixed: α, Yukawa couplings, pure numbers and the quantities named on each card. The share of the proton mass that follows v is the symbol `fp`; its value 0.048 is quoted in STO bridges.md (N5). Leave g-factors, nuclear binding and other strong-interaction numbers as named unknown responses when no source is opened. The status SILENT is a valid result. Exact or symbolic checks only, no simulation. Numbers only from opened sources, with uncertainty. A formula is not called new without a described search.

Stop a target when its card is proved, refuted or blocked by a named missing premise. Keep failed attempts. A separate worker reviews. Replay `.venv/bin/python experiments/R320/check.py`.
