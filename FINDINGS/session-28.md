# Session 28 · Probability, dimensions, one metric, and heat

2026-12-24 · [Premise matrix](../reconstruction/README.md) · [Synthesis](../reconstruction/SYNTHESIS.md) · [Program](../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Evidence](EVIDENCE.md) · [Session 27](session-27.md)

| Case | Short answer | Evidence |
|---|---|---|
| [FR15 · Outcome rule](../reconstruction/FR15.md) | P=\|ψ\|² follows if nothing done to a distant partner changes the probabilities of a system, and if joint results follow the conditional state. Nothing explains why there is one outcome. | E-190 · [P124](../papers/P124/paper.pdf) |
| [FR16 · Three dimensions](../reconstruction/FR16.md) | No single law selects three. A stable atom allows at most three and attraction in Einstein gravity needs at least three, so the two together do. The argument is known. | E-191 · [P125](../papers/P125/paper.pdf) |
| [FR17 · One metric for all matter](../reconstruction/FR17.md) | A consistent massless spin-2 field forces simple scalar matter to share its geometry. Light and other matter are not covered. | E-192 · [P126](../papers/P126/paper.pdf) |
| [FR18 · Boltzmann distribution](../reconstruction/FR18.md) | It comes from counting the states of a large bath. That states of equal energy have equal weight stays an assumption. | E-193 · [P127](../papers/P127/paper.pdf) |

## What this changes

- The number of independent premises does not fall. FR17 replaces "one metric" by a set of premises about spin 2 and consistency.
- FR05 assumed the outcome rule for position and momentum. FR15 derives it only in finite dimension, so that premise stays in the ledger.
- The theorem on light in FR06 needs at least three dimensions, not exactly three.
- FR18 and FR11 share one open premise: equal weight of states.

## Withdrawn on review

- FR15 first listed covariance, continuity and normalization as premises. They follow from the others.
- FR16 first said that three dimensions always rest on an existence claim. The review found the pair of laws.
- FR17 first said that the light cone of gravity follows at linear order. It does not. An argument for interacting species was added later and confirmed in a third round.
- FR18 first allowed any weights for incommensurate levels, and gave a rate theorem that held only for small energy gaps.

Reviews were done by separate workers inside this project. They are not peer review. [Review index](REVIEW.md).

~~~sh
for n in 235 236 237 238; do .venv/bin/python experiments/R$n/check.py; done
.venv/bin/python tools/check.py --analytical --pins
~~~

**Next.** FR19, FR21, FR24 and FR25 are running under protocols R239–R242, and FR20 is frozen as R243.
