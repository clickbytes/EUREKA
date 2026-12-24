# Session 32 · Flux steps, Hall plateaus, white dwarfs, critical points and springs

2026-12-24 · [Premise matrix](../reconstruction/README.md) · [Synthesis](../reconstruction/SYNTHESIS.md) · [Program](../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Evidence](EVIDENCE.md) · [Session 31](session-31.md)

| Case | Short answer | Evidence |
|---|---|---|
| [FR33 · Flux quantum](../reconstruction/FR33.md) | One single-valued field gives steps h/q. The factor 2 needs electron pairs as an input. | E-207 · [P141](../papers/P141/paper.pdf) |
| [FR32 · Hall conductance](../reconstruction/FR32.md) | A unique lowest state gives a whole number, and several give fractions. The observed flat plateaus need more than this and are not derived. | E-208 · [P142](../papers/P142/paper.pdf) |
| [FR34 · White dwarf mass](../reconstruction/FR34.md) | Relativistic electrons and gravity give a largest mass. Exclusion sets its size. | E-209 · [P143](../papers/P143/paper.pdf) |
| [FR36 · Critical exponents](../reconstruction/FR36.md) | A smooth free energy gives one set of exponents. No proof here covers real materials. | E-210 · [P144](../papers/P144/paper.pdf) |
| [FR35 · Hooke’s law](../reconstruction/FR35.md) | Smoothness near an unloaded state gives the linear law. A stored energy is not needed for two constants. | E-211 · [P145](../papers/P145/paper.pdf) |

## What this changes

- All candidates FR12–FR36 of the first list now have a reviewed outcome.
- Smoothness is a premise of its own in fluids, solids and critical points. Known systems without it follow other laws.
- FR33 and FR32 use whole charge steps, which FR23 derives only with further premises.
- FR34 uses exclusion from FR21, three dimensions and the inverse-square law.

## Withdrawn on review

- FR33 first used one premise on the current that already contained gauge covariance. It is now split in two.
- FR32 first said that a system without defects always gives density over field. A perfect crystal can give a whole number.
- FR34 first said that a finite-range attraction has the same threshold. A square well has none.
- FR36 first claimed all exponents from a shared zero-field free energy. That gives only one of them.
- FR35 first left out of its short answer that the material must stay near the reference state.

Reviews were done by separate workers inside this project. They are not peer review. [Review index](REVIEW.md).

~~~sh
for n in 252 253 254 255 256; do .venv/bin/python experiments/R$n/check.py; done
.venv/bin/python tools/check.py --analytical --pins
~~~

**Next.** The second synthesis R257 over all cases. A second wave of ten laws, FR37–FR46, is frozen as R258–R267.
