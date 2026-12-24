# Session 49 · Roadmap 3: clocks run by gravity add a known limit

2026-12-24 · [Roadmap 3](../docs/roadmaps/ROADMAP-03.md) · [Note T03 to the author of STO](../docs/STO-T03-CLOCKS.md) · [Evidence](EVIDENCE.md) · [Session 48](session-48.md)

Do atoms, orbits and black holes keep the same time?

**Answer: atoms and the Moon do, as far as anyone has measured. For black holes we found no such measurement.** The limit was already known. The roadmap was cut short, because a review showed that its questions could be answered in a few lines.

## What came out

| Result | Status | Evidence |
|---|---|---|
| Three numbers describe every slow, uniform drift in this model: the fine structure constant, the Higgs value against the strong scale, and the strong scale against the Planck mass. Two optical clocks, a caesium clock and the Moon fix all three. | proof within the model | E-297 · [R342](../experiments/R342/NOTES.md) |
| The mass of the nucleon in Planck units changes by (−2.5 ± 4.8) × 10⁻¹⁵ per year. This agrees with zero. | fit of published numbers; a known limit in other words | E-297 · [R342](../experiments/R342/NOTES.md) |
| Whether the Moon or the bending of light gives the stronger limit depends on what drives the change. If a field moves by itself, the Moon can win. If only matter drives it, light wins by a factor of about 30. | conditional estimate | E-297 · [R342](../experiments/R342/NOTES.md) |
| STO's sentence on what can be seen (O6) is right for matter clocks and needs a clearer wording. | wording proposal | E-296, E-297 · [T03](../docs/STO-T03-CLOCKS.md) |

## What failed or was dropped

- The first failure conditions were rejected in review before they were frozen. Both gates had known answers.
- The hoped-for link between three drifts does not exist without a further premise. The literature already says as much.
- The first check mixed up the number of clocks needed. It takes four, not three.

## Limits

How the lunar fit treats the mass that the Sun loses was not verified. A drift that oscillates, is screened or differs from place to place is not covered. Reviews were done by separate workers inside this project, not by peers.

~~~sh
.venv/bin/python -B experiments/R341/check.py
.venv/bin/python -B experiments/R342/check.py
.venv/bin/python tools/check.py --analytical --pins
~~~

**Next.** [Roadmap 4](../docs/roadmaps/ROADMAP-04.md): one short, corrected text about STO. [Why](../docs/roadmaps/DECISIONS.md).
