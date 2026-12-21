# R71 · Cross-project dispersion calibration and transfer identifiability

Frozen 2026-12-21 from R69 conditional transformations. Baseline
ee88ef58f10158777a5cef864ecf7eb1f474c8b5.
Use actual formula families from the pinned SEED and time-matters
sources, not a claim that their coupling assumptions hold in nature.

~~~mermaid
flowchart TD
    A["time-matters D1-065 Dirac carrier"] --> T1["T01 · homogeneous SEED comparison"]
    B["SEED homogeneous dispersion"] --> T1
    T1 --> T2["T02 · calibrated norm and share"]
    C["R69/T03 observed-rate norm"] --> T2
    A --> T3["T03 · finite-gap response"]
    A --> T4["T04 · integrability of rate and velocity"]
    B --> T4
    D["R69/T05 finite-transfer inverse"] --> T5["T05 · transfer-network conditioning"]
    E["time-matters D1-068 common shares"] --> T5
~~~

| Target | Formula family | Completion |
|---|---|---|
| T01 | H=b x+sqrt((pc)²+(U0+(1-b)x)²) from D1-065 continuum control with rest energy U=U0+x, compared with H=U f(pc/U) from SEED | Derive dimensionless form, exact homogeneity condition at fixed U0>0 and b, test possible discrepancy with R69 transformed norm. |
| T02 | R=b+(1-b)g0, g0=(U0+(1-b)x)/sqrt((pc)²+(U0+(1-b)x)²), beta=v/c | Derive calibrated norm and uncalibrated residual, inversion for b if beta measured. Domain and singularities including b=1, beta=0. |
| T03 | D1-065 finite internal gap versus infinitesimal phase rate | Sharp secant response formula and bounds for positive or negative x change at fixed p, quantify leading Taylor correction and distinguish fixed-p from fixed-v measurement. |
| T04 | D1-065 reciprocity ∂R/∂p=∂v/∂x and SEED H | Prove local/global integrability criterion on a rectangle, reconstruction from calibrated rate and velocity fields up to constant, explicit inconsistent pair and connection to homogeneity. |
| T05 | time-matters conditional conserved transfer model, R69/T05 inverse signal | Given a known zero-sum transfer matrix S, characterize null space and quantitative bound on share differences from bounded transfer signals; rank and conditioning, p=0 obstruction. |

SI: p in kg m/s, x,U0 in J, H in J, v in m/s, rates dimensionless.
Contingent Dirac-control model is used with U0>0, 0<=b<=1, positive
inertial energy U0+(1-b)x and positive rest U0+x. For T01, distinguish
scaling U0 as part of all energies from varying x at fixed U0.
T04 assume twice continuously differentiable H, or continuously
differentiable candidate fields on a simply connected rectangle.
T05 independently calibrated signed transfers s with component sum
zero; finite model of time-matters assumes fixed total p and
no hidden channels. Use independently known U, p and valid final U,
and stated closed signal-error intervals strictly inside inversion
domain. SVD may be used for a finite-dimensional algebraic bound;
do not infer empirical universality from rank alone.

One proof and one independent exact symbolic or 50-digit numerical
control per target, normalized tolerance 1e-8, report invalid inputs,
degenerate p=0 or velocity zero, finite steps, source status, failed routes.
Three high-reasoning Luna agents, independent evidence paths.
No measured data.

Pinned sources: time-matters 4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1
(proofs/D1-065.md, proofs/D1-068.md, reviews/moving-calorimeter.md);
SEED 04680c8c23ed664c83dd51f4ec4219f6e90e0322
(docs/dispersion-control.md); STO 27f8d868ed16cc121bd908dd641cb5859611d6a4
(docs/moving-calorimeter.md); EUREKA P001/F02 and R69/T03,T05.
