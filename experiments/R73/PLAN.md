# R73 · Lattice phase-rate and continuum correspondence

Frozen 2026-12-21 following R71 dispersion results.
Parent 3fe9aff28d65136e2e5b7aa61876518a01b40caa.
Native exact checks in time-matters are used as controls with their
original status. Investigate transformations to SEED's norm and
the inferred common-share parameters.

~~~mermaid
flowchart TD
    A["time-matters D1-043/060 walk dispersion"] --> T1["T01 · inverse gap and momentum"]
    A --> T2["T02 · lattice rate vs continuum calibration"]
    B["R71/T02 affine share inversion"] --> T2
    A --> T3["T03 · controlled continuum expansion"]
    C["SEED homogeneous norm"] --> T3
    D["time-matters D1-084 nonlinear canonical momentum"] --> T4["T04 · momentum transform and speed factor"]
    C --> T4
    E["time-matters D1-069 species-rate matrix"] --> T5["T05 · identify gap and share jointly"]
    T1 --> T5
    T2 --> T5
~~~

| Target | Transformation | Completion |
|---|---|---|
| T01 | Positive-branch walk cos omega=cos k cos theta, v=omega_k, D=omega_theta, central zone | Reconstruct theta and k from measured v,D; exact necessary/sufficient domain, degeneracies and comparison with D1-043 norm. |
| T02 | D1-065/D1-068 affine share with native lattice D; compare continuum calibration with h=sqrt(1-v²) | Exact bias of inferred b when substituting h for D, signs, negative inferred share examples and correction. |
| T03 | Scale k=lambda p, theta=lambda m with lambda→0 and fixed finite p,m>0 | Derive omega to cubic order, velocities/rates and exact norm slack leading term. Independently check and record remainder regime. |
| T04 | D1-084 H=sqrt(P(k)²+m²), nonlinear differentiable momentum P(k) | Derive the map between canonical momentum derivative, actual group velocity and response; compare with SEED homogeneity. Explain when the same physical speed can be retained; test P=sin k and linear control. |
| T05 | Combine D1-069 gap-dependent rates with affine shares, R(v)=b+(1-b)sqrt(1-t v²), t=sec² theta>1 | For two distinct nonzero speed magnitudes, derive injectivity of joint (t,b) for b<1, exact admissibility and a constructive inverse or monotone equation, degeneracy at b=1 and low-speed conditioning. |

Units: lattice k,theta,omega and normalized group speed in sites per
step, rate dimensionless. Use a single shared speed unit. Central
zone |k|<pi/2, 0<theta<pi/2, positive eigenphase, fixed gap when
differentiating k. Physical SI restoration requires a specified
lattice spacing and step duration; no imposed equality to measured c.
T02 and T05 assume first-order affine shares constant across speeds.
T03 lambda>0 sufficiently small for central zone, p,m dimensionless
scale inputs and m>0. T04 P differentiable, sign/domain and
P'=0 handled separately, rate as partial derivative at fixed k.
No empirical clock or particle identification.
One proof or explicit obstruction and independent exact symbolic
or 50-digit numerical check per target; normalized tolerance 1e-8.
Test invalid data, rest, b=1, theta→0 on appropriate domains,
and finite lattice departure. Retain source status and failed routes.
Three gpt-6-luna high agents, distinct evidence files. No commits by agents.

Pinned time-matters 4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1:
proofs/D1-043.md, D1-060.md, D1-065.md, D1-068.md, D1-069.md,
D1-084.md; SEED 04680c8c23ed664c83dd51f4ec4219f6e90e0322:
docs/dispersion-control.md. R69 and R71 are conditional prior results.
