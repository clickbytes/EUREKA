# The same arrival can hide different action

Two objects can start together, emit the same three photon momenta at the same three times, and finish together with identical energy and momentum. Their intermediate paths can still give different values of the integral of mass over proper time.

Take a target initially at rest with energy 22. In units with $c=1$, emit one photon at each of $t=1,2,3$. A signed photon momentum $q$ removes energy $|q|$ and momentum $q$ from the target. For every unit of free flight the displacement is $p/E$ and the positive action increment is $E-p^2/E$. Actions below are in one energy unit times one time unit.

| Quantity | History A | History B |
|---|---:|---:|
| Emitted momenta, in order | −2, +2, −5 | +2, −5, −2 |
| Target after first emission, $(E,p)$ | (20, 2) | (20, −2) |
| Target after second emission | (18, 0) | (15, 3) |
| Three successive displacements | 0, 1/10, 0 | 0, −1/10, 1/5 |
| Final $(t,x,E,p)$ | (3, 1/10, 13, 5) | (3, 1/10, 13, 5) |
| Positive action $I=\int M\,d\tau$ | 22 + 99/5 + 18 = 299/5 | 22 + 99/5 + 72/5 = 281/5 |

**The action gap is 18/5.** The sign of the first recoil separates the two histories. To compute the action for this example, a single bit suffices once the arrival record and the allowed photon list are known.

~~~mermaid
flowchart LR
 S["Rest at x = 0"] --> A["First recoil right"]
 S --> B["First recoil left"]
 A --> C["At t = 2, x = 1/10"]
 B --> D["At t = 2, x = −1/10"]
 C --> E["Wait one unit"]
 D --> F["Move right by 1/5"]
 E --> G["Same final event and momentum"]
 F --> G
~~~

## Why the example extends beyond one choice of numbers

Replace the initial energy by $E$, the two smaller photon energies by $a>0$, and the larger one by $b$. Solving the equal-displacement equation and requiring a future-timelike final target gives a continuous family

$$
 b=\frac{3a(E-a)}{E+a},\qquad
 \frac Ea>\frac{7+\sqrt{33}}2,\qquad
 I_A-I_B=\frac{2a(E-2a)}{E-a}.
$$

With two photons there is only one interval in which the paths can differ. The signed recoil velocity uniquely identifies the first photon from rest. Equal displacements in the same positive interval therefore force the same first photon. Three emissions are minimal for this one-dimensional fixed-schedule model. Allowing different emission times removes this obstruction, as [R113](../experiments/R113/proof.md) shows.

## What could actually be read out?

The total momentum of target plus radiation is conserved. The displayed action concerns the target alone between pulses. With the convention $S=\int(p\,dx-E\,dt)$, the signed action gap is $-18/5$. A detector that retained the first recoil sign could identify the order. Such a record could also destroy interference. A fringe measurement requires coherent preparation, overlapping radiation and detector states, and a calibrated contribution from the emission apparatus. Arrival data alone establish none of these.

[Search protocol](../experiments/R120/closure/PLAN.md) · [Analytic extension](../experiments/R120/closure/EXTENSION.md) · [Proof, correction and exact output](../experiments/R120/closure/RUN-001.md) · [Reproduce the search](../experiments/R120/closure/check.py)
