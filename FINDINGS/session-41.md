# Session 41 · Why is the list so hard to shorten?

2026-12-24 · [Premise matrix](../reconstruction/README.md) · [Fourth synthesis](../reconstruction/SYNTHESIS-4.md) · [Program](../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Evidence](EVIDENCE.md) · [Session 40](session-40.md)

## Two more cases

| Case | Short answer | Evidence |
|---|---|---|
| [FR63 · Two distances of a far source](../reconstruction/FR63.md) | Rays on one cone, shared by clocks and rulers at both ends, tie them. Gravity is not used. | E-242 · [P176](../papers/P176/paper.pdf) |
| [FR64 · Scattering straight ahead](../reconstruction/FR64.md) | One wide beam, nothing else coming in and nothing lost outside the target. No quantum theory is used. | E-243 · [P177](../papers/P177/paper.pdf) |

Neither removes an entry from the list.

## Fourth synthesis of 62 cases

| | cases | premises after derivations | laws and symmetries |
|---|---|---|---|
| [third synthesis](../reconstruction/SYNTHESIS-3.md) | 50 | 240 | 103 (79–130) |
| [fourth synthesis](../reconstruction/SYNTHESIS-4.md) | 62 | 289 | 127 (86–154) |

- 89 of the 127 are used by one case only.
- A sentence that replaces a needed premise must, with the rest, give the result again. It is at least as strong as "if the rest holds, the result holds". Several cases ended close to that.
- Two restatements of older cases, after FR58 and FR62, would shorten the list. Five choices of wording or claim are left to the author; together they give 124.
- These counts depend on wording and on the chosen cases. The smallest number of laws of nature is not known here.

E-244 · [P178](../papers/P178/paper.pdf). FR63 and FR64 are not in this count.

## What failed on the way

- FR63: the model for "no dispersion on the way" broke a second premise. The row was dropped. Two review rounds missed that a half-transparent screen keeps the number of quanta and still breaks the brightness law; the review of R293 found it. FR10 has the same omission in its list.
- FR64: the causal half was false as first stated; the decay of the response was missing.
- Fourth synthesis: a first count of 124 used three derivations that turn a case's own result around, one of them in a loop.

Reviews were done by separate workers inside this project. They are not peer review. [Review index](REVIEW.md).

~~~sh
for n in 287 288 289; do .venv/bin/python experiments/R$n/check.py; done
.venv/bin/python tools/check.py --analytical --pins
~~~

**Next.** FR65–FR68 (R290–R293): decay, copying of quantum states, light in a medium, old heat radiation.
