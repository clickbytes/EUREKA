# Session 40 · Do the rows fit together?

2026-12-24 · [Premise matrix](../reconstruction/README.md) · [Independence](../reconstruction/INDEPENDENCE.md) · [Program](../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Evidence](EVIDENCE.md) · [Session 39](session-39.md)

## Independence checked by a program

The [third synthesis](../reconstruction/SYNTHESIS-3.md) argued that many entries are independent. [R282](../experiments/R282/RUN-001.md) checks this exactly for the 22 laws and symmetries that hold together in one small quantum system.

- For one exact wording, 13 of the 22 give all of them, and no fewer will do.
- The number depends on the wording. The readings examined give 8 to 14; some of these points are argued and not checked by the program.
- Six of the 13 are independent only because their variant changes a part that no other sentence reads.
- The first version claimed 13 for a wording that supports only 12. The review found that a sentence and its code differed while the program passed. A program does not check what a sentence means.

E-237 · [P171](../papers/P171/paper.pdf).

## Four cases that test the rows

| Case | Short answer | Evidence |
|---|---|---|
| [FR59 · Heat with a finite speed](../reconstruction/FR59.md) | Yes, if the heat flow takes a moment to die away and causes come first for every observer. | E-238 · [P172](../papers/P172/paper.pdf) |
| [FR60 · Superconducting junction](../reconstruction/FR60.md) | Energy as a constant times the rate of the phase gives 2eV/h. Excluding half of it is nearly the result itself. | E-239 · [P173](../papers/P173/paper.pdf) |
| [FR61 · Work and free energy](../reconstruction/FR61.md) | A thermal start and a motion that keeps the count of states give the equality at any speed. | E-240 · [P174](../papers/P174/paper.pdf) |
| [FR62 · Circulation](../reconstruction/FR62.md) | Newton’s law and a pressure of density alone keep it. The symmetry route is not a second reason. | E-241 · [P175](../papers/P175/paper.pdf) |

## What this changes

- No contradiction between rows was found in these four cases. An exact Fourier law is not compatible with causes first for every observer; FR59 gives the law that is.
- No entry leaves the list.
- A remark in R272 is corrected: a reversible quantum motion need not keep the count of states.

Reviews were done by separate workers inside this project. They are not peer review. [Review index](REVIEW.md).

~~~sh
for n in 282 283 284 285 286; do .venv/bin/python experiments/R$n/check.py; done
.venv/bin/python tools/check.py --analytical --pins
~~~

**Next.** FR63, FR64 and the fourth synthesis (R287–R289).
