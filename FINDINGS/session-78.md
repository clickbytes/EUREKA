# Session 78 · Finite composition tests depend on what stays fixed

**Decision for STO.** The author needs to say which preparations have constant material coefficients over finite excursions, in particular composite bound states. Under that reading, neutral hydrogen leaves the plane of its constituents. The calculated discrepancies are conditional and far below any demonstrated excitation. Nothing here rejects STO or an observation, and a matched scalar with the same material functions reproduces the proposed relations.

[All reviews](REVIEW.md) · [Evidence ledger](EVIDENCE.md) · [Previous session](session-77.md)

## What the nine studies found

A shared calibration can make every pair of readings compatible while the full set excludes one direction ([R599](../experiments/R599/P188.md), [R600](../experiments/R600/P188.md), [R601](../experiments/R601/P188.md)). For three bodies with constant coefficients, two acceleration differences and an independently measured mass ratio P satisfy, across two sites,

$$P_1X_1Y_2=P_2X_2Y_1.$$

The radial profile and constant channel gains drop out, but a same-side branch condition on P is also needed ([R602](../experiments/R602/P188.md)). With $x=m_e/m_p$ and fixed $\alpha$, the point-Coulomb hydrogen mass ratio

$$y=1+x-\frac{\alpha^2x}{2(1+x)}$$

is curved in $x$ ([R603](../experiments/R603/NOTES.md)). Four ordered levels keep this obstruction under unknown fixed fractional-linear gains ([R604](../experiments/R604/P188.md)), and four neutral H and D levels keep it even if the deuteron mass moves ([R605](../experiments/R605/NOTES.md)). Three states suffice only under an independently priced nuclear aperture ([R606](../experiments/R606/NOTES.md)). [P189](../papers/P189/paper.pdf) collects the four-label and three-label results with their escapes ([R607](../experiments/R607/NOTES.md)). Its first draft priced a threshold interval that excluded the real deuteron; the published revision states this and prices an interval that contains it.

## Evidence map

Each study is retrospective, conditional and reviewed internally by AI only. No external referee or owner approval. Full assumptions, failed attempts and source commits are in the [evidence ledger](EVIDENCE.md).

| Evidence | Decision | Falsifier or surviving rival | Next question |
|---|---|---|---|
| [E-555 · R599](../experiments/R599/NOTES.md) | Pairwise fits can pass while the full set fails. Triples certify the four-row case. | No matched exposures or common excitation. The matched scalar keeps the same wedge. A first four-row alias candidate failed. | Which composition, nuclear and reference contracts are independently supported? |
| [E-556 · R600](../experiments/R600/NOTES.md) | Three active rows per sign certify the box cost. The printed Be contrasts need 0.40221 or 0.25418. | Exact isotope gaps leave the gain free. A free vanishing excitation erases any uniform price. | Shared noise and multiple branches at fixed material priors. |
| [E-557 · R601](../experiments/R601/NOTES.md) | Two sources can be jointly infeasible after each passes alone. | Another common allocation of the thermal widths defeats the 0.393 discriminator. | Signed acquisition records and a held transfer. |
| [E-558 · R602](../experiments/R602/NOTES.md) | A finite two-scale chart implies a gain-free three-body identity with a branch condition. | A scalar with the same functions passes. The bare line test is not sufficient. | Does the chart apply to a neutral bound state? |
| [E-559 · R603](../experiments/R603/NOTES.md) | Point-Coulomb hydrogen is off the constituents' plane. | A single scalar reproduces the curved chart, so level rank does not count fields. | Does A-S1 cover composite states over finite excursions? |
| [E-560 · R604](../experiments/R604/NOTES.md) | A four-label defect of about 1.402e-15 at a hypothetical 2% half-sweep survives independent gains. | Electromagnetic drift or a moving nuclear calibration removes it. | What survives with own gaps and ground masses? |
| [E-561 · R605](../experiments/R605/NOTES.md) | Four labels exceed two level directions for any admissible deuteron sequence. | Three labels can still share two scales. State-specific dwell shifts can hide excitation. | Can a chemistry aperture reduce this to three states? |
| [E-562 · R606](../experiments/R606/NOTES.md) | Three states reject under an illustrative aperture and widths, sharp contact near 1.21762e-11. | A wider aperture or unrestricted deuteron history admits rivals. No calibrated actuator. | Matter memo to the author, then a two-column data-release audit. |
| [E-563 · R607](../experiments/R607/NOTES.md) | P189 states the conditional rank obstruction. The first common line on an interval containing the measured deuteron needs 2.807e-11. | Drifting alpha, a free nuclear slope, one scalar or an unregistered kick escape. No measurement performs the test. | Does STO assign constant coefficients to excited atoms? |

## Reproduction and scope

Run from the repository root. Each study's `check.py` verifies exact identities and design arithmetic. It does not certify physical transfer, novelty or experimental confirmation.

~~~sh
for n in 599 600 601 602 603 604 605 606 607; do .venv/bin/python -B experiments/R$n/check.py; done
~~~

The science pin is STO 27f8d868ed16cc121bd908dd641cb5859611d6a4. No simulation or empirical fit was made. R587/N12 keeps its separate queue.
