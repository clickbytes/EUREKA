# Session 43 · Charge, slow light and scale

2026-12-24 · [Premise matrix](../reconstruction/README.md) · [Candidates](../reconstruction/CANDIDATES.md) · [Program](../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Evidence](EVIDENCE.md) · [Session 42](session-42.md)

| Case | Short answer | Evidence |
|---|---|---|
| [FR69 · Charge and slow light](../reconstruction/FR69.md) | Very slow light sees only the charge and the mass of a free body. This does not force the rule of minimal coupling. | E-249 · [P183](../papers/P183/paper.pdf) |
| [FR70 · Strength of a force and scale](../reconstruction/FR70.md) | Agreement between scales alone does not force a change. For a neutral carrier the direction can be derived; for charged carriers it is imported here. | E-250 · [P184](../papers/P184/paper.pdf) |

## What this changes

- Minimal coupling stays an independent entry for its five cases, as far as these limits can tell.
- FR06, FR20 and FR24 use "light has no scale". They hold for light without charged quantum matter. FR06 and FR24 already say that they are classical; FR20 now has a dated note. No verdict changes. The first text of this page, E-250 and [R295/F04](../experiments/R295/F04.md) said that all three lacked the statement; that was wrong and is corrected.
- No entry leaves the list. These cases are not in the [count of 62 cases](../reconstruction/SYNTHESIS-4.md).

## What failed on the way

- FR69: the first version called its result proven while a premise on the momentum of light was missing.
- FR70: the first version left out that the test charges are point-like. An extended charge weakens with momentum transfer without any new law.

Both runs were done in a short time. Several steps are imported and were not checked at their source; each run lists them. Reviews were done by separate workers inside this project. They are not peer review. [Review index](REVIEW.md).

~~~sh
for n in 294 295; do .venv/bin/python experiments/R$n/check.py; done
.venv/bin/python tools/check.py --analytical --pins
~~~

**Next.** The five choices in [SYNTHESIS-4](../reconstruction/SYNTHESIS-4.md) and the open rows of the [eighth wave](../reconstruction/CANDIDATES.md).
