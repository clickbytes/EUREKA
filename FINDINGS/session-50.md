# Session 50 · Roadmap 4: STO in a few pages

2026-12-24 · [Roadmap 4](../docs/roadmaps/ROADMAP-04.md) · [P186](../papers/P186/README.md) · [Decisions for the author of STO](../experiments/R344/decisions.md) · [Evidence](EVIDENCE.md) · [Session 49](session-49.md)

What does STO say, in a few pages that a physicist from outside can check?

**Answer: STO at present arranges known physics and adds one optional hypothesis, that space as a whole is closed.** We found no observation that STO forbids and that the known theories it uses would allow.

## What came out

| Result | Status | Evidence |
|---|---|---|
| Twelve rows state the theory. Readers without context checked most of them, found two worded wrongly, and found one that names the wrong refutation. | cold reading | E-298 · [R343](../experiments/R343/NOTES.md) |
| Most of the content has earlier authors. Not found in a short search: the five changes as one principle, and the selection rule in its exact words. | short search, no claim of novelty | E-298 · [R343](../experiments/R343/NOTES.md) |
| No row fails on a number that the theory itself fixes. | reading | E-298 · [R343](../experiments/R343/NOTES.md) |
| A text of five pages for an outsider, with what could contradict STO and today's numbers. | text, checked by two referees inside the project | E-299 · [P186](../papers/P186/README.md) |
| Eight decisions for the author of STO, in plain words, each with a price. | recommendation | E-299 · [decisions](../experiments/R344/decisions.md) |

## What failed or was corrected

- Our own new wording for O6 was false too. It forgot that the Moon is made of matter. T03 has the corrected sentence.
- One detected drift is enough for a test, if another pair of clocks shows a null result that is tight enough. Our first text asked for two.
- Earlier notes said that STO recommends the global closure. The note in question marks this as an AI recommendation, not the author's.

## Limits

Referees here are separate workers inside the project, not peers. Many earlier sources were read only in part, as abstracts or in search results. The text marks this.

~~~sh
.venv/bin/python -B experiments/R343/check.py
.venv/bin/python -B experiments/R344/check.py
.venv/bin/python tools/check.py --analytical --pins
~~~

**Next.** The [decisions](../experiments/R344/decisions.md), and a reader from outside. [Why no new roadmap starts before them](../docs/roadmaps/DECISIONS.md).
