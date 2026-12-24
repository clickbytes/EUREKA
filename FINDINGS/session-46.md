# Session 46 · Three gates for STO

2026-12-24 · [Work graph](../docs/WORK-GRAPH.md) · [Note to the author of STO](../docs/STO-T00-TRANSFER.md) · [Evidence](EVIDENCE.md) · [Session 45](session-45.md)

The work graph asked whether STO can supply a law for v/Λ, the Higgs value compared with the strong-force scale. The answer is no, unless its author adds a premise. A side box on the global closure of STO gave the clearest claim that data could contradict.

## What came out

| Result | Status | Evidence |
|---|---|---|
| Helium limits an early shift of v/Λ to between −0.35 % and +0.7 % at about 2σ, if the deuteron response is negative. One per cent is disfavoured, not excluded. | conditional; replaces the 0.4 % of session 45 | E-270 · [R315](../experiments/R315/NOTES.md) |
| The STO numbers built on N4 and N5 were recomputed. No physical conclusion changes. | conditional on the clock source | E-271 · [R316](../experiments/R316/NOTES.md) |
| All limits on v/Λ are on one [map](../experiments/R317/map.svg), from helium formation to today. | conditional, inputs named | E-272 · [R317](../experiments/R317/NOTES.md) |
| No rule for heat follows from STO. The missing premise is the independence of separate systems. For coupled continuous systems that premise is equivalent to the thermal law itself. | proof under stated premises, known physics | E-273, E-277 · [R318](../experiments/R318/NOTES.md), [R322](../experiments/R322/NOTES.md) |
| STO adds no law for v/Λ. Four functions stay free. | conditional, class of laws stated | E-274 · [R319](../experiments/R319/NOTES.md) |
| With v and Λ linked, free fall and the expansion rate cap today's drift of v/Λ at 3 × 10⁻¹⁶ per year for one light, unscreened field. | known relation, applied | E-275 · [R320](../experiments/R320/NOTES.md) |
| The global closure of STO forces the average curvature of space, taken over all of space and time, to be positive. This holds for uneven and sheared universes too, if total volume does not shrink at the start or grow at the end. A lasting measurement of open space would speak against it only with an extra premise that links the average to today. | proof under stated premises; the homogeneous case is close to Kaloper and Padilla | E-276, E-279 · [R321](../experiments/R321/NOTES.md), [R324](../experiments/R324/NOTES.md) |
| Under the same closure, a small closed curvature means a long future. With 0.001 today, a homogeneous universe has at least about 2900 billion years left. The data do not show that space is closed. | conditional, not testable by a finite record | E-280 · [R325](../experiments/R325/NOTES.md) |
| The simplest fading field, with a linear potential, does not fit the closure if closed curvature is at most 0.001. The argument uses two unproved assumptions about the expansion. | conditional inequality | E-281 · [R326](../experiments/R326/NOTES.md) |
| Five more cards have a reviewed measurement, so 28 of 45 do. All five support laws that STO takes over, not STO. Two proposed rows were rejected. | imported laws only | E-278 · [R323](../experiments/R323/NOTES.md) |
| Why a closed system settles, and when it is thermal: case [FR71](../reconstruction/FR71.md). Why field equations are local: case [FR72](../reconstruction/FR72.md). No premise leaves the ledger in either case. | conditional | E-251, E-252 |

**No confirmation of STO was found.** A null result cannot refute the rule on ratios, as STO itself says.

## What failed on the way

- The helium statement of session 45 was too strong. It used one old range for the deuteron response.
- The first ending of R319 said STO predicts no number without a law of motion. That ignored the global closure. It was narrowed, and box W8 was added to the graph.
- In R297 one premise looked like a gain for case FR22. The review showed that it only renames locality.
- R317 first drew a yearly rate on an axis for shifts, and two onset values were computed with inconsistent formulas.
- R318 first claimed that any continuous probe fixes the thermal weight of a system with discrete levels. That is false.
- The first proof in R326 used a wrong constant in one step. The corrected one still holds, with a small margin.
- In R320 the estimate from two source bodies used a wrong share for hydrogen.

Reviews were done by separate workers inside this project. They are not peer review.

~~~sh
for n in $(seq 315 326) 297; do .venv/bin/python -B experiments/R$n/check.py; done
.venv/bin/python -B experiments/R296/check_f45.py
.venv/bin/python -B tools/premises.py
.venv/bin/python tools/check.py --analytical --pins
~~~

**Next.** Four decisions of the author of STO, listed in the [work graph](../docs/WORK-GRAPH.md).
