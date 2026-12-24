# Session 29 · Forces, Bell bounds, exclusion and heat engines

2026-12-24 · [Premise matrix](../reconstruction/README.md) · [Synthesis](../reconstruction/SYNTHESIS.md) · [Program](../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Evidence](EVIDENCE.md) · [Session 28](session-28.md)

| Case | Short answer | Evidence |
|---|---|---|
| [FR24 · Gauge interactions](../reconstruction/FR24.md) | Several fields like light can interact only in the Yang–Mills way if each keeps the identity that removes its unphysical polarization. That identity is gauge symmetry in another form, so nothing is gained for free. | E-194 · [P128](../papers/P128/paper.pdf) |
| [FR25 · Bell bounds](../reconstruction/FR25.md) | Ordinary shared causes allow a score of 2 and quantum operators 2.83. The ban on signals alone would allow 4. A score above 2 shows that some assumption fails, not which one. | E-195 · [P129](../papers/P129/paper.pdf) |
| [FR21 · Exclusion and spin](../reconstruction/FR21.md) | In three or more dimensions identical particles are bosons or fermions, and exclusion needs only the sign. Which spin takes which sign needs relativity. | E-196 · [P130](../papers/P130/paper.pdf) |
| [FR19 · Carnot bound](../reconstruction/FR19.md) | Boltzmann baths, motion that preserves the count of states and an uncorrelated start give the bound for engines of any size. The start is assumed. | E-197 · [P131](../papers/P131/paper.pdf) |

## What this changes

- FR06 showed that gauge symmetry of light follows from other premises. For several interacting fields this is not shown. Two counterexamples exist, but the ones examined misbehave near empty space.
- The premises that give the outcome rule in FR15 also give the quantum Bell bound. The rule for conditional states carries it.
- The Carnot bound and the arrow of time in FR11 have the same root: a special start. Reversible laws do not supply it.
- The link between spin and statistics needs the finite invariant speed of FR02.

## Withdrawn on review

- FR25 first said that commutation follows from the product rule for one state, and that measurements in sequence always obey 2.83. Both are false.
- FR19 first listed a positive hot temperature as needed, and gave a wrong cost of erasure.
- FR21 first treated the spin link as shown for neutral fields. Neutral spin 1/2 stays open.
- FR24 first called its counterexamples valid theories without their defects, and called an action needed. That verdict is now unresolved.

Reviews were done by separate workers inside this project. They are not peer review. [Review index](REVIEW.md).

~~~sh
for n in 239 240 241 242; do .venv/bin/python experiments/R$n/check.py; done
.venv/bin/python tools/check.py --analytical --pins
~~~

**Next.** FR20 on heat radiation is under review (R243). FR22, FR26, FR27, FR28 and FR29 are frozen as R244–R248.
