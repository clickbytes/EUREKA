# Session 38 · Which open verdicts can be decided?

2026-12-24 · [Open verdicts](../reconstruction/OPEN-VERDICTS.md) · [Premise matrix](../reconstruction/README.md) · [Program](../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Evidence](EVIDENCE.md) · [Session 37](session-37.md)

The list held 44 verdicts marked "unresolved" when this run was planned. Each was tried once more, with a model or a proof.

| Outcome | Number |
|---|---|
| needed, shown by a model | 3 |
| redundant, shown by a proof | 9 |
| still open, with the obstacle named | 32 |

Ten of the twelve decisions are now in the premise list. The other two concern FR12 and hold only for a reworded premise about the whole action, so their entries stay open. Evidence: E-228 · [P162](../papers/P162/paper.pdf).

## What this changes

- [FR02](../reconstruction/FR02.md) no longer needs continuity as an input, within its stated scope.
- [FR14](../reconstruction/FR14.md) loses a duplicate and a premise that follows from the others.
- [FR08](../reconstruction/FR08.md) needs slow sources, and [FR21](../reconstruction/FR21.md) needs a finite number of field components.
- Many open entries are open because a premise has two readings.

## Two results on the side

- With relativistic motion, no smooth central force that has a stable circle closes all orbits near its stable circles.
- A massless degenerate gas that rotates slowly can exceed the static limiting mass. The existence of such stars is an imported theorem.

## Withdrawn on review

The first version decided 20 verdicts. Eight went back to "unresolved", among them a model for light without an action whose weak fields are not smooth.

**Departure from the protocol.** The plan asks the reviewer to derive two targets before reading the notes. This was not done. The review ran in three rounds after reading. It is not peer review. [Review index](REVIEW.md).

~~~sh
.venv/bin/python experiments/R273/check.py
.venv/bin/python tools/check.py --analytical --pins
~~~

**Next.** The fifth wave (FR55–FR58).
