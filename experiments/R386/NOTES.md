# R386 · Which part of a moving clock did the laser test?

[Plan](PLAN.md) · [Check](check.py) · E-341. [R312 F02](../R312/NOTES.md) already reports the ion measurement. [R370](../R370/NOTES.md) distinguishes a chosen propagation convention from the rate law. This exercise reconstructs the measured product from the published table. It is not a new experiment or a reanalysis of raw counts.

## F01 · Count phase crossings before assuming a clock law

Choose an inertial lab chart with a common nondispersive signal speed c. The unwrapped phase of a plane wave in cycles is ν(t−μx/c) along the x axis, μ the laboratory propagation cosine, ν in Hz. On an ion path x=x₀+bct the incident phase rate per lab second is ν(1−μb). Assume a narrow common velocity class, corrected line centers, negligible net recoil effects at the specified accuracy, and resonance when this slope equals the rate of the corresponding internal transition. Define aᵢ as the positive ratio of that rate per lab second to its calibrated rest frequency. No metric rate has yet been used. Internal shifts, fields and environment would enter aᵢ or the calibration.

## F02 · Two transitions, two unknowns

Write ν_A and ν_P for the rest frequencies addressed by the antiparallel and parallel lasers, respectively. Their product equals ν₁ν₂ independent of line order. Ideal alignment gives

    ν_a / ν_A = a_A/(1+b),       ν_p / ν_P = a_P/(1−b).
    D = √[ν_a ν_p/(ν_A ν_P)] = √(a_A a_P)/√(1−b²).

Under the equal-rate hypothesis a_A=a_P the product is the R370 scale d relative to rest calibration. Then the ratio of normalized frequencies gives (1+b)/(1−b) and removes the common rate. If the rates differ, the same ratio also contains a_P/a_A. Using it to infer b and then claiming agreement of the two rates would be circular.

## F03 · Exactly what can hide in the product?

Write aᵢ=√(1−b²)exp(Fᵢ). Thus ln D=(F_A+F_P)/2. Even D=1 permits F_A=k b², F_P=−k b² at all b. This artificial alternative passes rest calibration and exposes the missing contrast. It generally changes the ratio and could be tested with other information. At b=0 both rates are one by definition. For |b|→1 the parallel and antiparallel frequencies become extreme even for the common metric response. A positive nonvanishing rate independent of velocity would give D=1/√(1−b²), a large departure at b=0.338 under the assumed propagation and transition model.

## F04 · Reproduction of Table I

[Botermann et al., Physical Review Letters 113 (2014), preprint p. 4, Table I and Eq. 4](https://arxiv.org/pdf/1409.7951#page=4). The four reported frequencies and one-standard-deviation uncertainties in MHz are

| Laser or line | Value | Uncertainty |
|---|---:|---:|
| Antiparallel | 384225534.98 | 1.6 |
| Parallel | 777210326.98 | 1.25 |
| Rest 1 | 546455143.0 | 0.43 |
| Rest 2 | 546474960.7 | 0.43 |

Use the same unit in all four entries. For sign vector s=(1,1,−1,−1), the first-order derivatives are D sᵢ/(2νᵢ). Contract with the frequency covariance matrix. Using just the diagonal variances reproduces the quoted rounding. The [exact decimal input calculation](check.py) gives (D−1)×10⁹=1.47448… and σ_D×10⁹=2.30031…. The published (1.5±2.3)×10⁻⁹ at b=0.338 is consistent with D=1. Printed digits beyond the quoted precision only check arithmetic. The diagonal convention does not establish that physical errors were independent. No digit of b is used in this product.

## F05 · Distinguishing the two rates

If the same transition can be addressed in both directions in matched runs at a common speed, its individual product gives Dᵢ=exp Fᵢ. Alternatively, keep the same directions and interchange the two transitions. The ratio of the two **parallel** normalized frequencies then cancels (1−b) and directly gives a_A/a_P, provided the common velocity class and response are unchanged. Reversing labels in a data file would supply no new measurement. Independent knowledge of b gives another route. A possible discriminant is ln(D_A/D_P), with variance obtained from both calibrated channels including covariance. The witness predicts 2kb², metric kinematics with no line shifts predicts zero. For a prespecified k an illustrative three-standard-deviation sensitivity requires σ_log < 2|k|b²/3 and controlled bias. The witness parameter is free and does not come from STO.

At unequal beam speeds b_a,b_p the denominator is √[(1+b_a)(1−b_p)]. With small angular offsets δ_a,δ_p in radians it becomes √[(1+b_a cos δ_a)(1−b_p cos δ_p)]. Misalignment, divergence, velocity selection, wavefront phase, background fits and reference frequencies require an error model. The reported product alone cannot certify universality across materials or absence of preferred structures.

**Record.** 02:47–02:48 UTC. Searched the primary preprint, checked Table I and Eq. 4 against R312, recalculated the product independently. The assignment of one common transition rate is the additional premise connecting this record to a single clock. No feasibility study of a new storage-ring configuration.
