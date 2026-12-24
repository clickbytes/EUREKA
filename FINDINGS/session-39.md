# Session 39 · Entries that few cases hold in place

2026-12-24 · [Premise matrix](../reconstruction/README.md) · [Candidates](../reconstruction/CANDIDATES.md) · [Program](../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Evidence](EVIDENCE.md) · [Session 38](session-38.md)

The fifth wave aims at premises that only one or two cases keep in the list. None of them leaves.

| Case | Short answer | Evidence |
|---|---|---|
| [FR55 · Momentum of light](../reconstruction/FR55.md) | One step carries λk under two pairs of assumptions. In each pair one assumption repeats the answer. | E-233 · [P167](../papers/P167/paper.pdf) |
| [FR56 · Soft massless quanta](../reconstruction/FR56.md) | They force charge balance (spin one) and one gravity strength (spin two), for collisions of free particles. | E-234 · [P168](../papers/P168/paper.pdf) |
| [FR57 · Emission and absorption](../reconstruction/FR57.md) | Heat balance links them, and so does a route without temperature. That route needs absorption proportional to energy in every state, which is the result in other words. | E-235 · [P169](../papers/P169/paper.pdf) |
| [FR58 · Heaviest cold star](../reconstruction/FR58.md) | The gravity equation gives a slightly lower limit and a weaker statement than the flux law. | E-236 · [P170](../papers/P170/paper.pdf) |

## What this changes

- The list does not get shorter. One entry, the conserved flux, could leave if FR34 were restated. That is a decision for the owner: the new claim is weaker, and several statements of FR34 become false.
- FR55 and FR57 end at the same place. A classical law plus "steps" does not give the quantum law. Something must be demanded of every quantum state, and that demand already contains the answer.

## Withdrawn on review

- FR55 first said that the classical ratio gives λk, and that the floor of the action steps could leave the list.
- FR56 first called two premises redundant that cannot both be dropped, and excluded every long-range force for spin three and higher.
- FR57 first called a premise needed that another one implies, and said that a highest step can remove spontaneous emission.
- FR58 first missed a term in the estimate of the largest mass and confused two kinds of mass.

Reviews were done by separate workers inside this project. They are not peer review. [Review index](REVIEW.md).

~~~sh
for n in 278 279 280 281; do .venv/bin/python experiments/R$n/check.py; done
.venv/bin/python tools/check.py --analytical --pins
~~~

**Next.** Independence checked by a program (R282) and the sixth wave (FR59–FR62).
