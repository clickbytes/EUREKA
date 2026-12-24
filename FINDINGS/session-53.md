# Session 53 · Roadmap 8: a known field theory can stand behind STO's model

2026-12-24 · [Run R348](../experiments/R348/NOTES.md) · [New letter](../experiments/R348/letter-2.md) · [Evidence](EVIDENCE.md) · [Session 52](session-52.md)

STO lets the ratio of the Higgs value to the strong scale change while the fine-structure constant alpha stays fixed. Does any known theory do that?

**Answer: yes, almost.** A light particle coupled to the Higgs field does it, and so does one coupled to gluons. In both, alpha moves too, but several hundred times more slowly. Both theories were published by others.

## What came out

| Result | Status | Evidence |
|---|---|---|
| With the Higgs coupling, alpha moves about 0.0024 times as fast as the ratio (range 0.0015 to 0.0055). With the gluon coupling the size is similar and the sign is opposite. | derivation at one loop; the first follows from equations published in 2008 | E-303 · [R348](../experiments/R348/NOTES.md) |
| The clock bound hardly changes: 1.02 (Higgs), 1.07 (gluons), 1.04 (alpha fixed), in units of 10⁻¹⁶ per year. | conversion of published data | E-303 · [R348](../experiments/R348/NOTES.md) |
| In the Higgs case, today's caesium comparison predicts a drift of alpha of (0.8 ± 0.8) × 10⁻¹⁹ per year. A measurement that clearly disagrees would count against that theory, not against the principle of STO. | conditional | E-303 · [R348](../experiments/R348/NOTES.md) |
| A slow drift that clocks could see needs extreme fine-tuning in the Higgs case. | rough estimate | E-303 · [R348](../experiments/R348/NOTES.md) |

## What it means for STO

The model is not empty: known theories realise it closely. It also becomes less likely that clocks will see its effect. The link between the two drifts belongs to those theories and not to STO.

## What failed or was corrected

- The first letter asked a question with a known answer. It is replaced.
- The first version called the Higgs case "the" theory behind STO. A reviewer found the second one.
- A first statement on what would refute the link ignored measurement errors.

## Limits

The share of the light quarks in the change of alpha is uncertain by about a factor of two. Reviews were done by separate workers inside this project, not by peers.

~~~sh
.venv/bin/python -B experiments/R348/check.py
.venv/bin/python tools/check.py --analytical --pins
~~~

**Next.** The author of STO answers the [list](../experiments/R347/LIST.md), now with choice C11.
