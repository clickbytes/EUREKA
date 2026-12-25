# R397 · Mirrored clocks with finite reversals

E-352 · Conditional · [plan](PLAN.md) · [check](check.py) · [journal](../ORR/JOURNAL.md). EUREKA e4f793b, development cdbc600, STO 27f8d868ed16cc121bd908dd641cb5859611d6a4, time-matters 4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1. This is a control for the [R389 clock model](../R389/NOTES.md), with the [R370 signal chart](../R370/NOTES.md). Its clock law is an input. No claim is made for real matter without a separately calibrated response.

**Progress, 2026-12-25 UTC.** 02:52:50 read the targets. 02:53:03 checked the two ramp corrections in rational arithmetic. The first proposed shortcut of replacing the reversal but keeping the old cruising times fails the displacement constraint when the two speeds differ. 02:53:53 finished the closed example and tangent proof. 02:54:08 `.venv/bin/python -B experiments/R397/check.py` passed. The supremum and calibration arguments are by hand.

## F01 · What is actually compared?

In the lab let β(t)=v(t)/c=tanh η(t) be the signed speed of the right-hand clock, with the other following −β(t). Use t in seconds and x in metres. They depart from rest together and reunite at rest at time T>0, with ∫β dt=0. The comparison uses co-located readings before and after the trips. The paths are independently specified in the same inertial chart with equal signal speeds c and a measured trajectory, including accelerations. Arbitrary external drives may do work. This is a timing protocol, with no assertion of a closed energy cycle.

Use dσ=dt/cosh η, dx=c sinh η dσ as a convenient parametrization calculated from lab data. The parameter σ is not a reading assumed available on either clock. Under the ideal local response dτ_b=exp(−bη)dσ for |b|<1,

    Δ = τ_right−τ_left = −2∫sinh(bη)dσ = ∫D(β)dt,
    D(β) = −2√(1−β²) sinh(b artanh β).

D is dimensionless and odd. A term proportional to β alone drops out by closure. Reflection of b reverses Δ. Matched positive and negative time distributions give zero for any b. Zero velocity and b=0 are null controls.

## F02 · Integrate finite ramps

For one positive excursion start at η=0, ramp to p>0 with dη/dσ=κ>0 in s⁻¹, coast for σ-duration d_p, and ramp down to zero with slope −κ. The apparatus can program dη/dt=±κ/cosh η from lab measurements. Its lab acceleration magnitude is cκ/cosh³η≤cκ. The piecewise finite acceleration jumps at switches. The velocity is continuous.

Write C_p=cosh p and S_p=sinh p. Integrating dt/dσ, dx/(c dσ) and dΔ/dσ gives the total time, positive displacement in light seconds and clock contribution

    T_p = 2 S_p/κ + d_p C_p,
    ℓ_p = 2(C_p−1)/κ + d_p S_p,
    Δ_p = −4[cosh(bp)−1]/(κb) − 2 d_p sinh(bp).

For b=0 take the continuous limit. Follow this positive excursion by its negative-direction counterpart with magnitude q>0 and the same κ. The two central ramps together implement a continuous reversal from p to −q via zero. The end ramps implement departure and stopping. A single reversal from p to −q contributes −2[cosh(bp)−cosh(bq)]/(κb), so a symmetric turnaround has zero odd integral but an asymmetric one generally contributes.

## F03 · Enforce the endpoint before subtracting readings

Choose a maximum separation from home cℓ for each clock. To ensure return exactly, impose ℓ_p=ℓ_q=ℓ and set

    d_p = [ℓ−2(C_p−1)/κ]/S_p,        d_q = [ℓ−2(C_q−1)/κ]/S_q.

Both durations must be nonnegative. Then T=T_p+T_q is shared, and Δ=Δ_p−Δ_q. If one duration vanishes the corresponding excursion is triangular in rapidity. If p=0 a positive excursion distance cannot be reached in finite time by this prescription. If p=q both excursions cancel. At fixed ℓ,p,q and κ→∞ the R389 instantaneous answer is recovered. Keeping the old plateau lengths without solving the two endpoint equations would leave net displacement 2c(C_p−C_q)/κ.

Take b=1/2, p=ln 4, q=ln 9, ℓ=8/κ. Then C_p=17/8, C_q=41/9, S_p=15/8, S_q=40/9. The durations are d_p=46/(15κ), d_q=1/(5κ). Substitution gives Δ_p=−4ℓ/5−1/(5κ) and Δ_q=−3ℓ/5−16/(15κ). Thus

    Δ = −ℓ/5 + 13/(15κ) = −11/(15κ).

The correction weakens the magnitude and leaves a finite nonzero difference. For this trip the formal cancellation at κℓ=13/3 violates κℓ≥64/9. This example does not imply a lower bound for all paths.

## F04 · Sharp upper control at fixed lab time and speed cap

This question fixes T and |β|≤V<1 only, with closure. There is no common upper acceleration bound in the optimization. For b<0 reverse the sign. Assume 0<b<1 and 0<V<1. Differentiating the R389 rates gives

    D″(v) = −(1−b²)D(v)/(1−v²)².

Thus D is strictly convex for v>0 and strictly concave for v<0. Here v denotes a dimensionless speed argument. Let u∈(0,V) solve

    D(V)+D(u)−(V+u)D′(u)=0.

The left side starts positive because D(V)>V D′(0), ends negative because D(V)<V D′(V), and has derivative −(V+u)D″(u)<0. The tangent at −u therefore passes through (V,D(V)). It majorizes D on [−V,0] by concavity. Its value at zero is positive, so on [0,V] it majorizes the chord from zero to (V,D(V)), which majorizes D by convexity. Integrate the affine majorant. Closure removes its slope, and reflection yields the opposite bound:

    |Δ|/T ≤ [u D(V)−V D(u)]/(V+u).

The bound is attained by the two-speed time distribution with fraction u/(V+u) at V and the rest at −u. For continuous rest-to-rest paths it is a supremum. Insert piecewise linear velocity ramps of total duration ε between 0,V,−u,0. Solve the two remaining linear equations for plateau time and displacement. Their determinant has magnitude V+u and the solutions approach the strictly positive ideal durations as ε→0. Each approximant has finite acceleration. The integrand is bounded on [−V,V], so its ramp contribution tends to zero. A fixed acceleration cap or a fixed turnaround distance would be a different extremal problem. V=0 or b=0 forces Δ=0 directly.

## F05 · How a real clock could defeat the inference

Assume common calibrated rate and zero offset change. If the integrated deviation of each reading from the local law is bounded by ε seconds, the difference can move by at most 2ε. To protect the predicted sign for the F03 example one needs 2ε<11/(15κ). To separate two models each with absolute difference-error radius 2ε and centers 0 and −11/(15κ), disjoint intervals require 4ε<11/(15κ). These are conditional error budgets.

An unknown differential effect from acceleration, orientation, temporary stress or gain drift could reproduce the same offset. For example, on a nonzero-duration ramp one clock can accumulate an arbitrary positive extra count by increasing its rate by a finite constant during that interval. Applying this change to the other clock reverses the relative shift. Positive rates and matched rest controls survive. Exchanging the clocks between arms constrains clock-specific offsets, while effects tied to the trajectory can persist. The prescribed scale law alone fixes no material error bound.

**Next branch.** Under a shared measured acceleration cap, finite distance and independent gain bounds, determine the attainable contrast set. A measured null effect in a symmetric speed schedule cannot exclude this anisotropic clock law.

**Disposition.** Finite reversals need not erase the difference. With the ideal response specified, Δ=−11/(15κ) for the closed example. With arbitrary unmeasured ramp responses this single endpoint difference does not identify b.
