# Session 36 · Can shared premises be derived?

2026-12-24 · [Premise matrix](../reconstruction/README.md) · [Second synthesis](../reconstruction/SYNTHESIS-2.md) · [Program](../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Evidence](EVIDENCE.md) · [Session 35](session-35.md)

The third wave aims at premises that several cases already use. Three attempts to derive them succeed only with new premises of the same size. The list of premises does not get shorter.

| Case | Short answer | Evidence |
|---|---|---|
| [FR47 · Energy steps](../reconstruction/FR47.md) | Equal steps follow if energy is the generator of the evolution and the mode has no other variable. One constant for all systems needs enough separate exchanges. | E-223 · [P157](../papers/P157/paper.pdf) |
| [FR48 · Gauge symmetry](../reconstruction/FR48.md) | It follows for free massless light from bounded energy with all states admitted. For interacting fields it is open. | E-224 · [P158](../papers/P158/paper.pdf) |
| [FR49 · Thermal states](../reconstruction/FR49.md) | No work from any number of copies gives the thermal weight. For one system this is the second law in other words. | E-225 · [P159](../papers/P159/paper.pdf) |
| [FR50 · Radiation of a charge](../reconstruction/FR50.md) | Relativistic massless light gives the rate for a point charge. A shell of the right size can accelerate without radiating. | E-226 · [P160](../papers/P160/paper.pdf) |

## What this changes

- "Energy comes in steps" can be traded for "energy is the generator of the motion". This is a trade, not a gain.
- Gauge symmetry of free light can be traded for "light is massless", which is already in the list. The identity for interacting fields stays a premise.
- The thermal weight of a bath can be traded for a demand about work. FR38 still needs the weight itself.

## Withdrawn on review

- FR47 first claimed one constant for all linked systems. A three-body event is a counterexample.
- FR48 first called the identity needed for interacting fields on the strength of a model with signals faster than light.
- FR49 first counted three entries as replaced. One of them stays.
- FR50 first left relativity out of its premises. A model with two wave speeds radiates more.

Reviews were done by separate workers inside this project. They are not peer review. [Review index](REVIEW.md).

~~~sh
for n in 268 269 270 271; do .venv/bin/python experiments/R$n/check.py; done
.venv/bin/python tools/check.py --analytical --pins
~~~

**Next.** R273 tries to decide open verdicts. R272 is the third synthesis.
