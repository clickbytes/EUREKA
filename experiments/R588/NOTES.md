# R588 · Which part of a stellar law does the reader measure?

E-544 · [Plan](PLAN.md) · [Run record](RUN-001.md) · [Replay](check.py) · [Output](results.txt) · [A1–3 audit](review-A.md) · [A4–5 audit](review-B.md) · [Final dispositions](review-final.md) · [Transfer](TRANSFER.md)

The best **independent intermediate test** is the timing measurement of a particular neutron star. Its likelihood does not require the stellar maximum used as a rival ceiling. The mass rebuts a specified low support curve at the observed spin. It leaves the cold static maximum and its response to a change in material scales open. All five historical D7 measurement flags stay missing.

| Historical target | Reconstructed step and falsifier | Data use and decision |
|---|---|---|
| [D7-01](D7-01.md) | Orbit versus ideal relativistic pressure support at fixed composition. A stable outlier above a calibrated upper envelope rejects it. | Sirius B's orbit gives 1.01777 solar masses. Composition and the absolute limiting sequence remain external. |
| [D7-02](D7-02.md) | Apply a fuel budget to mean power at fixed N. An independent mismatch would challenge the burn fraction or the transport closure. | Solar flux and dated solids constrain different observables. Present power times age is not integrated fuel or total lifetime. |
| [D7-03](D7-03.md) | Compare a mass, a spectrum and an asymptotic lifetime under an explicit loss law. | The HAWC null search limits a population rate conditional on the template. An acoustic horizon measures sound. Direct paired data missing. |
| [D7-04](D7-04.md) | Test unit radiative acceleration relative to gravity. The same threshold requires calibrated opacity, geometry and frame. | Touchdown flux constrains a conditional mass combination. The radius fit reuses the flux. |
| [D7-05](D7-05.md) | Test whether a specified long-lived mass ceiling at measured spin is too small. | The GR orbital inversion of a timed pulsar gives 2.07753 solar masses using a single reported fit. A static limit needs a separate rotation and material law. |

## Full independent path and its stopping point

Select on independence of the response being tested, quality of a calibrated uncertainty statement and availability of a numerical inversion. The Sirius orbit is also independent of a degenerate gas fit, but the object is far from the limiting point. Timing accesses a high supported mass with an explicit published lower bound. Read L0–L10 of [D7-05](D7-05.md) for all assumptions. The two paths are

~~~mermaid
flowchart LR
 R[Clocked arrival phases] --> P[Period and projected axis]
 R --> S[Conjunction delay with dispersion corrections]
 G[Adopted gravity and time standard] --> S
 G --> P
 P --> F[Mass function]
 S --> I[Companion mass and sine of inclination]
 I --> M[Timed mass]
 F --> M
 C[Composition and EOS] --> T[Static sequence]
 G --> T
 T --> U[Support with rotation prescription]
 M --> X[Compare at observed spin]
 U --> X
~~~

Compare GBT and CHIME timing with the conditional inequality at the barycentric spin. The Shapiro range \(1.24615\) microseconds is a fitted scale. The full observational posterior, with the three reported dispersion choices, gives \(2.08\pm0.07\) solar masses at 68.3% credibility. The authors report a lower bound 1.95 at 95.4%. These statements use the same arrivals and one theory of propagation. A cold curve without spin information and an instrument without calibrated composition cannot close the path. Alternative gravitation sharing the adopted timing and support laws reproduces the same observation. No scale-change series is supplied. No pass has been added to the historical registry.

## Composition with spectral data

In fixed-Yukawa natural units take \(x=v/\Lambda\), \(y=M/\Lambda\). The dimensionless white-dwarf count has local response \((-3 f_p,3)\) at fixed composition and structure factor, using the non-reduced Planck mass. Holding molecular weight fixed but allowing the stiffness constant to vary adds \(d\ln C\). A line ratio with sensitivity k gives one more row \((k,0)\). The determinant is \(-3k\) for the stated row order. Thus an optical record alone leaves the independent gravity-scale response. The two probes must use the same signal, epoch, sensitivities and exposure. A fitted mass-radius record that assumed the ceiling cannot provide this second row. See the [subsequent material audit](../R589/NOTES.md).

## Scope

Historical STO response status is retained throughout. These are five retrospective probes of completeness. The astronomical and laboratory papers cited in each L10 fix published inputs, not new runs. Primary texts, access restrictions, confidence conventions and shared calibrations are specified separately. The [first internal challenge](review-A.md) and [second challenge](review-B.md) are AI reviews of limited claims. External acceptance is pending. No new empirical value of a varying constant follows.
