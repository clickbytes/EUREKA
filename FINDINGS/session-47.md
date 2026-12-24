# Session 47 · Roadmap 1 ends at its first gate

2026-12-24 · [Roadmap 1](../docs/roadmaps/ROADMAP-01.md) · [Note to the author of STO](../docs/STO-T01-DURATION.md) · [Evidence](EVIDENCE.md) · [Session 46](session-46.md)

The roadmap asked whether duration is carried by matter, and order by space and light. The strong form of the claim fails. One narrower claim was allowed, and it also fails as it was written. By its own rules the roadmap stops here. The sweep of the 45 cards and the paper were not started.

## What came out

| Result | Status | Evidence |
|---|---|---|
| In the empty space around a black hole, the light cones and Einstein's vacuum equations fix all ratios of proper times. No matter is needed. | proof; the mathematics is of a known type | E-283 · [R328](../experiments/R328/NOTES.md) |
| Two black holes in a wide orbit keep time without matter, within an error and for a finite time. | leading post-Newtonian approximation, not an exact solution | E-283 · [R328](../experiments/R328/NOTES.md) |
| One plane gravitational wave gives no unit and no frequency that all observers share. One known collision of two impulsive waves does give a definite proper time. | proof for one wave; known exact solution for two | E-284 · [R329](../experiments/R329/NOTES.md) |
| In an isolated box of light, without self-gravity, the light gives the ticks and the walls the length. The trace integral equals the box's mass times its time, on average if it vibrates. That identity predicts nothing. A spreading packet of light without walls also counts time. | proof under stated premises | E-285 · [R330](../experiments/R330/NOTES.md) |
| In an idealised, uniform universe of exactly traceless radiation, ratios of durations are still fixed, through gravity and the Planck mass. The integral of the hot plasma's trace does not count proper time. | idealised model | E-286 · [R331](../experiments/R331/NOTES.md) |
| If all masses change by one common factor in Planck units, with α and mass ratios fixed, atoms, black holes and orbits drift apart by different powers. Gravity does not give one single kind of clock. | known physics, first order | E-287 · [R332](../experiments/R332/NOTES.md) |

**What stays true.** For classical point particles, mass times proper time is exactly the integral that STO names. Light propagation alone cannot fix the scale of the metric, so it cannot fix proper time. STO itself says "no duration carried by matter" where the trace vanishes, and that sentence is not refuted. It comes close to a definition.

**What does not hold.** "Without matter there is no duration", "every clock contains matter" and "only matter supplies a unit". This assumes that duration is proper time where Newton's constant is constant. A reproducible unit set by law was not tested.

## Two corrections to our own work

- The roadmap plan put the claim more strongly than STO does. The results are about the roadmap's claim.
- The plan of R332 says the strong claim fails in all four cases. That is too strong. Each reading fails in at least one case.

## What failed on the way

- The first list of failure conditions was partly decided before the hard cases ran, because the work done before them already contained counterexamples. This is noted in [R327](../experiments/R327/NOTES.md).
- "No clock can be made of light alone" was too strong. In flat space without walls or gravity, it holds only for clocks that stay bounded or repeat.
- Two proposed rescue sentences were rejected in review, one because nothing could refute it, one because a known case already did.
- One reviewer says the narrowed claim fails; another says it only lacks a premise on pure numbers (constant α and mass ratios). Adding the premise would be a second narrowing. The rules allow one.

Reviews were done by separate workers inside this project. They are not peer review. Each hard case had one review of its own and one shared review of the gate; the plan had asked for two each.

~~~sh
for n in $(seq 327 332); do .venv/bin/python -B experiments/R$n/check.py; done
.venv/bin/python tools/check.py --analytical --pins
~~~

**Next.** [Roadmap 2](../docs/roadmaps/ROADMAP-02.md), on the global closure. [Why](../docs/roadmaps/DECISIONS.md).
