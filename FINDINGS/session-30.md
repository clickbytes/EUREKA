# Session 30 · Heat radiation, Dirac, expansion and horizons

2026-12-24 · [Premise matrix](../reconstruction/README.md) · [Synthesis](../reconstruction/SYNTHESIS.md) · [Program](../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Evidence](EVIDENCE.md) · [Session 29](session-29.md)

| Case | Short answer | Evidence |
|---|---|---|
| [FR20 · Heat radiation](../reconstruction/FR20.md) | Heat and slowly moving walls fix how the spectrum scales with temperature. Planck’s shape needs equal steps of action, and a finite energy alone does not force them. | E-198 · [P132](../papers/P132/paper.pdf) |
| [FR22 · Dirac equation](../reconstruction/FR22.md) | A massive relativistic wave with a simple positive density needs four components. The magnetic factor 2 needs the simplest coupling and not only relativity. | E-199 · [P133](../papers/P133/paper.pdf) |
| [FR27 · Cosmic expansion](../reconstruction/FR27.md) | Symmetry fixes the form of the expansion and leaves its law free. Newton’s gravity gives the law without pressure. Einstein’s theory adds the role of pressure and the link with curvature. | E-200 · [P134](../papers/P134/paper.pdf) |
| [FR26 · Horizon entropy](../reconstruction/FR26.md) | A smooth horizon fixes its temperature, and Einstein’s equation then gives a quarter of the area. The argument runs both ways, so it removes no premise. | E-201 · [P135](../papers/P135/paper.pdf) |

## What this changes

- The quantum step enters Planck’s spectrum, the matter wave (FR04) and the horizon temperature. No case derives it.
- FR14 took one component and no antiparticles. FR22 shows the price of locality with relativity: both signs of frequency.
- FR09: the source law of Einstein’s equation is needed under one reading of the premises and unresolved under another.
- The horizon argument and Einstein’s equation are two forms of one set of premises.

## Withdrawn on review

- FR20 first said that the spectrum of the cosmic background separates Planck’s formula from the counterexamples. That measurement compares the sky with a reference body and cannot do so.
- FR22 first said that a first-order equation with simple coupling gives g=2. One such equation gives 0.
- FR27 first said that light elements exclude expansion without the pressure source. This stays unresolved.
- FR26 first said that any increasing function of the area passes the test with merging black holes. That is false.

Reviews were done by separate workers inside this project. They are not peer review. [Review index](REVIEW.md).

~~~sh
for n in 243 244 245 246; do .venv/bin/python experiments/R$n/check.py; done
.venv/bin/python tools/check.py --analytical --pins
~~~

**Next.** FR29, FR28, FR23 and FR30 are running (R247–R250). FR31, FR33 and FR32 are frozen as R251–R253.
