# R69 · Direct inter-project transformations of clock and energy equations

Frozen 2026-12-21 following author steering during the coordinated
research window. The five targets use checked or explicitly conditional
formula families from the author's pinned laboratories. Mathematical
scope and scientific status of each source are carried forward.
Baseline f7f4fc967bc93a6306e83fcb2ec17d47515d24ee.

## Genealogy

```mermaid
flowchart TD
    A["STO E6 moving-calorimeter · trace and centroid"] --> T1["T01 · corrected centroid clock"]
    A --> T2["T02 · spread norm slack"]
    B["SEED dispersion-control · beta²+g²=1"] --> T2
    B --> T3["T03 · common-share transformed norm"]
    C["time-matters D1-065, D1-068 · rate and inertia"] --> T3
    C --> T4["T04 · integrated clock shares"]
    D["P019/F03–04 · proper-time interval"] --> T4
    E["time-matters moving-calorimeter · finite transfers"] --> T5["T05 · invert transfer signal"]
    F["P018/F03 · fixed-p calorimetry"] --> T5
    T3 --> T5
```

| Target | Transformation and question | Completion |
|---|---|---|
| T01 | STO finite-time E6: eliminate virial cross moment G from trace estimator correction using R and dR/dt, compare with proper time of energy centroid | Derive exact endpoint correction, units and observability. Show why isolated centroid is inertial and cannot directly follow an accelerated point-particle trajectory. |
| T02 | STO causal-flux spread inequality versus SEED postulated norm: express the slack as energy-weighted squared residual plus local flux deficit | Equality conditions and a counterexample to identifying dR/dt with a clock derivative. |
| T03 | SEED homogeneous H=Uf(pc/U) and time-matters affine common-share R=b+(1-b)g. Candidate norm (f')²+R²=1 with g=f-zf' | Solve for f and g conditional on b in [0,1), strictly positive f'', f(0)=1,f'(0)=0. Identify whether global nonnegative g and limiting speed constrain b. Compare original norm and measured-clock norm, without promoting either. |
| T04 | Extend time-matters first-order continuum control with explicitly assumed adiabatic rate integration across a variable-speed history | Integrated readings C_i=b_i T+(1-b_i)tau, sharp range under unknown constant shares and P019 bounds, calibration conditions and degeneracies. |
| T05 | Exact finite-transfer candidate in time-matters moving-calorimeter note: delta=b^T s, DeltaH=delta+F(U-delta)-F(U), F(U)=sqrt(U²+(pc)²) | Invert DeltaH for delta at fixed p nonzero, valid U-delta>0; examine identifiability and conditioning near p=0; compare with D1-065 rate and common-share null. |

## Physical premises and controls

T01–T02 use exactly STO's isolated symmetric conserved stress-energy
tensor in flat spacetime, finite moments, vanishing boundary flux,
positive total energy, timelike total four-momentum. x^0=ct,
signature (-,+,+,+), density e=T00 and g_vec=T0i/c. For T02 require
e>=0, |c²g_vec/e|<=c and R>0. No causal inference about release or
physical clocks without a coupling model. T03 uses conditional
scale-homogeneous free Hamiltonian and normalized affine rate,
positive U,c, z>=0, differentiable strictly convex f. b=1 is a
degenerate case to test separately. The observed-rate norm is a
new development hypothesis. No substitution of U=mc² before deriving
curvature, no forced identification of g with physical aging.
T04 uses only the continuum/Dirac control of time-matters, first-order
rates, shares b_i in [0,1], shared lab time and an explicitly assumed
local integration over a forward ideal-clock trajectory. The
discrete walk and actual clocks require additional calibration.
T05 is a conditional finite-state Hamiltonian model with conserved
rest-calibrated internal label sum, no hidden channels, and p fixed.
The same transfer protocol must be independently specified.

One analytic route plus independent symbolic or 50-digit numerical
control per target, normalized tolerance 1e-8. Include rest and zero
share limits, invalid domains, finite vs infinitesimal transfer,
vanishing local-flux spread, and known speed. Record source status,
failed routes and comparisons. No empirical data are claimed.
Literature search record for each branch. Three Luna high agents
execute in separate R69 files. Coordinator audits and integrates.

## Immutable source inputs

- SPECIAL-THEORY-OF-OBJECTIVITY 27f8d868ed16cc121bd908dd641cb5859611d6a4:
  docs/moving-calorimeter.md, docs/correspondence.md (E6).
- time-matters 4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1:
  proofs/D1-065.md, proofs/D1-068.md, reviews/moving-calorimeter.md,
  reviews/middle-ground-clock-boundary.md.
- SEED 04680c8c23ed664c83dd51f4ec4219f6e90e0322:
  docs/dispersion-control.md, norm and logarithmic negative control.
- SEED-G 82e26171e497316cfe1476108a5b18db5456cf46:
  typed genealogy and provenance.
- EUREKA P018/F03, P019/F01–F04.
