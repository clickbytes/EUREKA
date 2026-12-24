# Session 35 · Gravitational waves, closed orbits and superfluid flow

2026-12-24 · [Premise matrix](../reconstruction/README.md) · [Second synthesis](../reconstruction/SYNTHESIS-2.md) · [Program](../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Evidence](EVIDENCE.md) · [Session 34](session-34.md)

These three laws close the second wave, FR37–FR46.

| Case | Short answer | Evidence |
|---|---|---|
| [FR44 · Gravitational waves](../reconstruction/FR44.md) | A massless spin-2 field loses energy through the quadrupole at leading order. Two steps are imported for bodies bound by gravity, which is every system in the test. | E-220 · [P154](../papers/P154/paper.pdf) |
| [FR45 · Closed orbits](../reconstruction/FR45.md) | Closed orbits near every circle leave two pulls: one over distance squared, or growing like the distance. | E-221 · [P155](../papers/P155/paper.pdf) |
| [FR46 · Superfluid flow](../reconstruction/FR46.md) | A speed limit for drag follows from energy and momentum. That a current lasts is a different statement. | E-222 · [P156](../papers/P156/paper.pdf) |

## What this changes

- FR44 does not need Einstein's full equation. A massless spin-2 field with its gauge symmetry is enough for sources not held together by gravity.
- FR45 needs closure only near circles. It adds a converse in which a central pull is not assumed.
- FR46 separates three statements that are often joined: no drag, a lasting current, and a vanishing normal part.

## Withdrawn on review

- FR44 first gave a premise list that an extra massive scalar satisfies while the law fails. It also gave one factor without saying where G is measured.
- FR45 first counted "no other body" as needed for equal areas, and quoted a Mercury value without its prior.
- FR46 first left out the premise on the state without excitations, and used a flow model without a lowest energy.

Reviews were done by separate workers inside this project. They are not peer review. [Review index](REVIEW.md).

~~~sh
for n in 265 266 267; do .venv/bin/python experiments/R$n/check.py; done
.venv/bin/python tools/check.py --analytical --pins
~~~

**Next.** The third wave, FR47–FR50, aims at premises that several cases share. Then a third synthesis, R272.
