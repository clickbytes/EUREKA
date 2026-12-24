# Session 33 · Refraction, cross effects, massless waves and antimatter

2026-12-24 · [Premise matrix](../reconstruction/README.md) · [Synthesis](../reconstruction/SYNTHESIS.md) · [Program](../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Evidence](EVIDENCE.md) · [Session 32](session-32.md)

The first four laws of the second wave. They test the causal, thermal and symmetry premises of the first wave.

| Case | Short answer | Evidence |
|---|---|---|
| [FR37 · Refraction and absorption](../reconstruction/FR37.md) | Cause before effect ties them together for a linear, unchanging material. Thermal balance is not needed. | E-213 · [P147](../papers/P147/paper.pdf) |
| [FR38 · Equal cross effects](../reconstruction/FR38.md) | A motion that can be run backwards makes them equal. A thermal state is needed only to call the forces temperature and voltage. | E-214 · [P148](../papers/P148/paper.pdf) |
| [FR39 · Massless waves](../reconstruction/FR39.md) | A broken continuous symmetry gives them if forces are short-ranged, inertia stays finite and no gauge field is coupled. | E-215 · [P149](../papers/P149/paper.pdf) |
| [FR40 · Matter and antimatter](../reconstruction/FR40.md) | Relativity and local charged fields force equal masses, shown for spin 0 and one Dirac field. Decay rates into one channel may differ. | E-216 · [P150](../papers/P150/paper.pdf) |

## What this changes

- FR29 needs a thermal start. FR38 shows that equality of cross effects does not.
- Cause before effect is a premise of its own. A passive linear medium with a quiet past already has it.
- FR39 needs a premise that is usually left unsaid: inertia that does not vanish at long wavelength.
- FR40 uses locality of the charged fields themselves. FR22 met the same price of locality with relativity.

## Withdrawn on review

- FR37 first said that a signal limit needs a response local in space. It is enough that influence stays inside the light cone.
- FR38 first used one matrix for flux and force at the same moment. The exact rule links a flux to the force at the start.
- FR39 first left out the inertia premise and used measurements that do not separate the cases.
- FR40 first left out that the field must carry the charge, and read too much into a mass difference that is equal in all frames.

Reviews were done by separate workers inside this project. They are not peer review. [Review index](REVIEW.md).

~~~sh
for n in 258 259 260 261; do .venv/bin/python experiments/R$n/check.py; done
.venv/bin/python tools/check.py --analytical --pins
~~~

**Next.** The second synthesis R257 is under review. R262–R264 are running: turbulence, mass action and uncertainty.
