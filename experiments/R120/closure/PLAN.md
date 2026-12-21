# R120 supplement · Can closure survive a common emission schedule?

Coordinator, 21 December 2026. Development control extending R113 and R120 at 3b938ca. Local premises P057/F01–03, P053, c=1 and unit pre-emission durations. Initial target at rest in one inertial lab. The target plus escaping radiation is isolated. Use a fixed list of three distinct signed nonzero integer photon momenta with magnitudes at most 12 and initial energy at most 60 in a common unit. Require timelike final state, mixed directions, and exact rational equality. No claim of physical preparability, overlap or rate inference from action alone.

~~~mermaid
flowchart TD
 A[Same initial state] --> B[1 Permute three pulses]
 B --> C[2 Compare terminal events]
 C --> D[3 Compare actions]
 D --> E[4 Test whether two pulses suffice]
 E --> F[5 Reduce candidate set using one recoil reading]
~~~

Contrast two and three emissions, free motion and one ideal intermediate signed momentum sample. Exclude zero waiting times, changing slots and external kicks. Search increasing initial energies, direct permutations with exact fractions, and stop at first spatially closed unequal-action witness, or report only bounded non-detection. Check all six permutations of a witness, conservation and phase modulo a full turn at unit action scale. Show two-pulse obstruction analytically. Command .venv/bin/python experiments/R120/closure/check.py. Budget 90 seconds of computation. No registry evaluation, no fitted constants, no novelty assessment.
