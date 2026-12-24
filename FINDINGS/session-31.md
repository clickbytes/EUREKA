# Session 31 · Fluctuations, fluids, charge, erasure and the third law

2026-12-24 · [Premise matrix](../reconstruction/README.md) · [Synthesis](../reconstruction/SYNTHESIS.md) · [Program](../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Evidence](EVIDENCE.md) · [Session 30](session-30.md)

| Case | Short answer | Evidence |
|---|---|---|
| [FR29 · Friction and fluctuations](../reconstruction/FR29.md) | The link needs a thermal start and motion driven by the same energy. A thermal start alone is not enough. | E-202 · [P136](../papers/P136/paper.pdf) |
| [FR28 · Fluids](../reconstruction/FR28.md) | Conservation gives the shape of the equations. Two viscosities need local, smooth, first-order fluxes with no preferred direction. Some signs need the second law. | E-203 · [P137](../papers/P137/paper.pdf) |
| [FR23 · Electric charge](../reconstruction/FR23.md) | The equations of light can force charge to be conserved. Equal steps of charge need more: a compact group, a magnetic pole, or quantum consistency with the electron mass term. | E-204 · [P138](../papers/P138/paper.pdf) |
| [FR30 · Cost of erasure](../reconstruction/FR30.md) | It is the Carnot balance with one bath and an unknown bit. The cost belongs to the entropy and not to the logical operation. | E-205 · [P139](../papers/P139/paper.pdf) |
| [FR31 · Third law](../reconstruction/FR31.md) | Thermal states do not give it. The missing premise is the law itself, restated as a count of the lowest states. | E-206 · [P140](../papers/P140/paper.pdf) |

## What this changes

- FR19, FR30 and the bath floor of FR31 rest on the same three premises: motion that preserves the count of states, a thermal bath and an uncorrelated start. None of them derives the uncorrelated start.
- The third law adds a premise about energy levels. No other case supplies it.
- FR28 uses the local second law as a premise. FR11 gives only a rise of entropy between the ends of a process.
- FR23 uses the gauge identity of FR24 and does not explain the list of fields.

## Withdrawn on review

- FR29 first said that a thermal start alone gives the link. A counterexample shows that the motion must come from the same energy.
- FR28 first listed momentum and mass conservation as separate premises. They follow from energy conservation in every uniformly moving frame.
- FR23 first said that any mass term fixes the charges. Quark mass terms leave a second set, and the electron mass term removes it.
- FR30 first left open how close a finite bath can come. The order in the size of the bath is now given.
- FR31 first said that connected settings make the entropy ranges overlap. That is false.

Reviews were done by separate workers inside this project. They are not peer review. [Review index](REVIEW.md).

~~~sh
for n in 247 248 249 250 251; do .venv/bin/python experiments/R$n/check.py; done
.venv/bin/python tools/check.py --analytical --pins
~~~

**Next.** FR33 is in its second review round (R252). FR32 and FR34 are running (R253, R254). FR36, FR35 and a second synthesis are frozen as R255–R257.
