# R158 · Origin of inertia and internal energy

## A. Independent acceleration work

Use R157 §6 in one lab at one unchanged internal state. Put r=1/γ=√(1−v²/c²), 0<r<1. K is the independently measured work retained as motion from rest. Account for dissipation and recoil. In J,

    K=(γ−1)U+J(1−r²)/2,     pv=(1−r²)(γU+J).
    F=pv−(1+r)K=J(1−r²)(1−r)/2.

Thus one calibrated triple gives J=2F/[(1−r²)(1−r)] within this family. The coefficient is β⁴/4+O(β⁶) near rest, β=v/c. Rest supplies no constraint. With exact speed and bounded absolute errors δp and δK, the sharp independent error radius in F is |v|δp+(1+r)δK. Separate gains on p and K can fake a single residual even for J=0.

**Reference limitation.** R157 permits any smooth perturbation of the velocity Lagrangian independent of U. Add a smooth bump supported strictly between measured velocities and sufficiently small in second derivative to preserve strict convexity on a compact domain. Its value and derivative vanish at every sample, preserving all sample energies and momenta. Between samples p changes by the derivative. With an independent bound |p''(v)|≤B at fixed U, chord interpolation has error ≤B h²/8 on a gap of length h by the linear interpolation remainder. With endpoint errors ≤δ add δ. This controls the reference curve, not a universal constant J.

## B. A finite transfer invariant

Take a positive retained gap Q=U₂−U₁ at fixed velocity. Measure the signed impulse Δp and total receiver energy change ΔH including the work of maintaining velocity. Assume the same quasistatic states admit both response protocols, g=H_U at fixed p positive and continuous, and H_U at fixed v=1/g along the interval. From dH=v dp+g dU,

    ΔH=∫dU/g,     ΔH−vΔp=∫g dU,
    ΔH(ΔH−vΔp)−Q² = (1/2)∫∫(g(u)−g(w))²/[g(u)g(w)] du dw ≥ 0.

Equality holds exactly for constant g, by continuity and positivity. All terms have units J². At v=0 a normalized rest law gives equality. At Q=0 the normalized test is undefined. For R157 g²=1+A(U)v², equality at one fixed nonzero v forces A constant on the full internal interval. This localizes an assumption otherwise hidden by averaging. A positive excess alone admits other mechanisms. Reversing the interval preserves the product. A finite fixed-p secant generally differs from the fixed-v integral of g because the velocities differ.

For example, set g=1+s(U−U₁)/Q with s>0 on the test path. The normalized product is (1+s/2) log(1+s)/s>1 by the identity. At the selected nonzero v this specifies A(U)=(g²−1)/v². On a compact local velocity domain a sufficiently convex reference Lagrangian ensures invertibility. Reversing this profile along U preserves both integrals while changing the endpoint slopes.

## C. A competing time-matters channel

Take a conditional joint Lagrangian L=−B(x)−M(x)r+Jβ²/2 with B+M=U₀+x, B(0)=0, M>0, B'=b in [0,1] and J constant. This extends the R157 Dirac control by an independent velocity term. Here x is retained energy in J. For fixed v,

    H=B+γM+Jβ²/2,    p=v(γM+J)/c².
    ΔH/Q=b̄+(1−b̄)γ,    (ΔH−vΔp)/Q=b̄+(1−b̄)r,
    b̄=1−c²Δp/(γvQ),    Q=Δx>0, v≠0.

Here b̄=ΔB/Q. The derivative at fixed momentum is b+(1−b)r. The product divided by Q² is 1+b̄(1−b̄)(γ+r−2). This family generally violates arm B's local reciprocity assumption. Both pure endpoints give equality. Intermediate values have a b̄ versus 1−b̄ ambiguity in the product alone. Impulse distinguishes them. A linear share b(x)=1/2+s[(x−x₁)/Q−1/2] with |s|≤1 gives the same finite transfers as constant 1/2. Incremental inertia c² dm_i/dx=1−b while absolute c²m_i=M+J. A fixed-state acceleration measurement in A cancels B and uses M in place of U. Thus absolute work and finite impulse test different parameters. D1-068 supplies a first-order rate only. Its extension along a changing x is a hypothesis.

## D. Boundary stress and an alternative using only work

P086/F01 assumes a stationary rest distribution with zero rest energy flow and uniform boost along a fixed direction n. Let Σ be the rest integral of longitudinal momentum flux, in J. The energy and longitudinal momentum contributions above the stress-free values are γβ²Σ and γβΣ/c respectively. Their contribution to F is −β²Σ. Thus interpreting stress alone as J gives −2Σ/(1−r), which varies with speed. With known calibrated p and K and an additive ledger, F/β²=J(1−r)/2−Σ. Two different speed magnitudes separate the two coefficients. P086/F05 makes Σ vanish for the complete stationary localized closed system. Omitting walls can violate this condition. The comparison assumes the same rest configuration and synchronized slice at every speed. A selected stressed subsystem can exchange work with supports, so its K must be the accounted energy difference, not simply the external force integral. A physical combination with the hypothetical J term needs an independent dynamical model.

**Momentum-free follow-up.** With fixed state and direction form W=K/(γ−1). Algebra gives

    W(r)=M+Σ(1+r)+J r(1+r)/2.

For Σ=0 two settings recover J by the slope in r(1+r)/2. With unknown Σ, three distinct nonzero speed magnitudes give

    J=2[(W₃−W₂)/(r₃−r₂)−(W₂−W₁)/(r₂−r₁)]/(r₃−r₁).

This follows by subtracting consecutive secant slopes. A fourth setting checks the quadratic. A common positive work gain multiplies all coefficients, preserving the zero test and J/M if M is positive. Independent momentum gain drops out. A constant additive work offset must be removed by a rest zero because division by γ−1 makes it nonlinear. Speed-dependent work gains or varying stress can counterfeit curvature. With known speeds, coefficient weights are 2/[(r_i−r_j)(r_i−r_k)] on each W_i. Independent work error radii sum with absolute weights divided by γ_i−1. Close speeds are ill-conditioned.

## E. Primary record audit

2026-12-22. Search “Bertozzi speed relativistic electrons kinetic energy calorimeter time of flight original 1964 experiment pdf”. [W. Bertozzi, Speed and Kinetic Energy of Relativistic Electrons, 1964, author article scan](https://portal.tpu.ru/SHARED/s/SHUROLE/Education/ETO/FAQ/Bertozzi_experiment.pdf), Fig. 3, discussion of timing and calorimeter calibration. Flight path 8.4 m. The 0.5, 1.0 and 1.5 MeV settings had the linear accelerator off. Direct calorimetry gave about 1.6 and 4.8 MeV at nominal 1.5 and 4.5 MeV with about 10% experimental error. At 4.5 MeV speed changed over the first metre. At 15 MeV acceleration occupied much of the path. The reported timing for those settings therefore needs an independent endpoint correction. The paper discusses magnetic deflection but supplies no paired absolute momentum for A.

Only one directly calorimetric setting here also has approximately constant flight speed. The three lower nominal settings could support a different test conditional on the accelerating-potential work law, loss accounting and timing uncertainties. We make no numerical J inference. The quadratic test requires independent work changes, resolved speeds and common measurement conventions. No microscopic identification of J with field energy follows.

## F. Exact alias and a one-speed test

Restrict B to g=√(1−a(U)β²) with 0≤a≤1, so r≤g≤1. Let X=(ΔH−vΔp)/Q and Y=ΔH/Q. Equal weighting in U gives X=mean(g), Y=mean(1/g). The secant of 1/g between r and 1 yields an additional exact bound

    1/X ≤ Y ≤ (1+r−X)/r,
    1+r−X−rY = mean[(1−g)(g−r)/g].

The upper equality at **one** nonzero speed requires g in {r,1} almost everywhere. The lower equality requires constant g. C lies exactly on the upper line for every mean share b̄. If 0<b̄<1, a continuous reciprocal coefficient on a connected energy interval cannot match C even at one such speed. Continuity would force a binary-valued function to be constant. An unknown energy calibration that moves Q compromises this test.

Relax continuity to piecewise smooth responses. Put a=0 over fraction b̄ of the retained interval and a=1 over the rest. Then X and Y equal the C pair for every fixed speed, including the impulse derived from their difference. Integrating the two Legendre contributions −dU and −r dU from the same reference gives the very same endpoint Lagrangian as C. Thus even exact endpoint motion cannot separate this order of channels from constant partial coupling. At the join use one-sided derivatives. A short transfer wholly inside the first phase has zero impulse there, versus γv(1−b̄)Δx/c² for constant sharing. A smooth transition of energy width ηQ changes X by at most η(1−r) and Y by at most η(1/r−1), so there is no uniform positive separation without a regularity bound.

There is also a distinct, experimentally meaningful two-protocol comparison. Start both paths at (p₁,v) and finish at the same internal label. Convexity at the final state gives H₂(p₁)≥H₂(p₂)+v(p₁−p₂) with p₂ the final fixed-speed momentum. Therefore for positive heating in B or C,

    ΔH_fixed-p ΔH_fixed-v ≥ ΔH_fixed-v (ΔH_fixed-v−vΔp) ≥ Q².

Strict convexity makes the first inequality strict if Δp≠0. Even a conventional root then gives a positive two-protocol excess. The fixed-speed diagnostic must retain its impulse term.

## G. Two energy readings suffice for the binary test

Use the identical retained interval Q, profile a(U) and energy calibration at 0<β₁<β₂<1. Set k=β₂²/β₁² and t=(1−aβ₁²)^(−1/2). The second local slope is

    φ(t)=t/[k+(1−k)t²]^(1/2),
    φ''(t)=3k(k−1)t/[k+(1−k)t²]^(5/2)>0.

The denominator inside brackets is t²(1−aβ₂²)>0. Write Y_i=ΔH_i/Q. On [1,γ₁], the endpoint chord joins (1,1) and (γ₁,γ₂). Averaging the strict chord inequality gives

    (Y₂−1)/(γ₂−1) ≤ (Y₁−1)/(γ₁−1).

Equality forces a=0 or 1 almost everywhere. Conversely binary a attains equality. A single intermediate Y₁ admits the constant a=(1−Y₁⁻²)/β₁² and a binary mixture, so two settings are minimal for the general energy-only test. For continuous a the intermediate equality excludes the reciprocal family. The constant-share model gives equality at 1−b and the piecewise binary model can mimic it even across all speeds. Strict inequality rejects both of those models under matched conditions. Independent speed-dependent gains, a different internal interval or support work omitted from ΔH defeat the comparison. A common multiplicative gain on both energies and Q cancels.
