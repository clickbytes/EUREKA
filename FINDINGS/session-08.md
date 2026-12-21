# Session 08 · One record, three transfer slopes

[Analytical notes](../experiments/R145/proof.md) · [Run record](../experiments/R145/RUN-001.md) · [Original five](../docs/session-07-priorities.json) · [Next five](../docs/NEXT-FIVE.md)

In [P093](../papers/P093/paper.pdf) the transfer slope $\lambda=(M_2-M_1)/Q$ compares a change in inertia energy $M_i=m_i c^2$ with a separately measured retained energy Q. A common linear change of energy units cancels. Does a common nonlinear calibration also cancel?

## Exact example

Each column is one state of the same hypothetical receiver. The dial X reports kinetic energy in joules. The detector reading has arbitrary units.

| X | State 1 | State 2 |
|---:|---:|---:|
| 0 | 13 | 13 |
| 2 | 9 | 10 |
| 6 | 29/5 | 7 |

The reported retained energy is 2 J. Suppose every gap was reported as $X=K/(1+tK)$, valid through **displayed** 6 J, including the independent retained-energy reading. The detector has its own constant offset and positive gain in each state. The same six numbers then allow all three interpretations.

| t in inverse J | True inertia energies in J | True retained energy in J | Transfer slope |
|---:|---:|---:|---:|
| 0 | 4 and 6 | 2 | 1 |
| 1/10 | 20/7 and 15/4 | 5/2 | 5/14 |
| −1/20 | 5 and 60/7 | 20/11 | 55/28 |

For this example the whole feasible range from these data is $\lambda>1/5$. These are alternative descriptions of a constructed record, not three measured violations. A common raw momentum dial independently measured in both states can distinguish them. Its shape ratio 3/2 would select the first row if the chosen root law, calibration family and individual readings are consistent.

## What changes when physics is added?

The second result uses stronger premises. At unchanged receiver velocity, if the rest increment and slope are frame independent and the entire complement transforms as a four-vector, conservation in two distinct frames forces unit slope. The last two numerical interpretations cannot satisfy **all** those conditions together. Which datum or postulate accounts for their rejection is the research question.

| Evidence | Decision | Scope |
|---|---|---|
| E-081 | The raw momentum gain can be calibrated separately from a native energy zero. | Root branch, common dial and independent gap measurements. |
| E-082 | A non-unit slope requires a matching defect elsewhere or a change of premises. | Full complement, two frames, additive conservation. |
| E-083 | Even full outer traction plus scalar pressure can miss integrated shear. | Balance-law example only, no material or Maxwell realization yet. |
| E-084 | Two calibrated exchange potentials recover relative energies for three charges at fixed total. | Full composition domain, zero circulation and consistent reservoirs. |
| E-085 | Shared fractional-linear gap distortion gives an exact interval of transfer slopes. | The transformation applies to gaps themselves. |

```mermaid
flowchart TD
 A["E-081 · Independent dial"] --> B["E-085 · Calibration ambiguity"]
 B --> C["Paired event test"]
 D["E-084 · Exchange work"] --> E["E-082 · Two frames"]
 F["E-083 · Wall stress"] --> E
 C --> G["Can the full apparatus close?"]
 E --> G
```

These are working notes for adjudication before consolidating a manuscript. The [checks](../experiments/R145/check.py) use exact rational and symbolic identities. They are separate from a complete checkout replay, which is still pending.

**Subsequent verification.** The [Session 09 replay](../experiments/R146/audit/baseline.txt) at 0fcf5b3 passed the full analytical and source checks, including B05, B02 and both graphs. The original connector limitations above describe the earlier run.
