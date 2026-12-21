# R74 · Finite-sensor pressure inversion audit and certified alternative

Frozen 2026-12-21 from R72 regular-center counter-controls and R70 exact TOV identity.
Parent 1ecf525014e8f3f6404d1223fcb2b900b7c845d9.
SIRA's factor is empirical by source declaration. Test its documented
scope and derive a conditional alternative within EUREKA only.

~~~mermaid
flowchart TD
    A["R72/T02 regular TOV prefix"] --> T1["T01 · independent autonomous ODE"]
    A --> T2["T02 · sampled pressure enclosure"]
    B["SIRA profile_bounds and pair widening"] --> T2
    C["R70/T05 exact Q correction"] --> T3["T03 · self-bounded compactness"]
    C --> T4["T04 · layerwise corrected pressure interval"]
    T3 --> T4
    T2 --> T5["T05 · finite-sensor paired route demonstration"]
    T4 --> T5
~~~

| Target | Question or transform | Completion |
|---|---|---|
| T01 | Re-express constant-w TOV in autonomous log-radius variables and independently integrate regular-center profiles | Check start-radius convergence and alternative ODE vs R72, control compactness, normalized tolerance 1e-8. |
| T02 | Reproduce documented sampled pressure lower/upper integral using exact monotone pressure readings | Show whether SIRA's 2.6 guard misses the regular TOV mass at finite sample resolution; record sample counts and gap. |
| T03 | Use m(r)<=m_N(r) to bound chi(r) by pressure-derived compactness, with independently known w cap and nonincreasing density | Derive rigorous self-contained lower bound where chi_N<1; no finite improvement promised if bound fails. |
| T04 | Replace global correction caps with local layerwise bounds on chi,w,eta and finite monotone pressure intervals | Derive certified lower and upper mass enclosure under stated layer assumptions; distinguish exact from interval unknowns. |
| T05 | Synthetic same regular prefix pressure and density records under exact and interval-valued sensors | Compare interval overlap with empirical and certified factors and specify proposed correction in EUREKA evidence. Preserve source's empirical status. |

Normalized G=c=1, fixed w=.05 for primary controls and optional .01,.1
for comparison, eps_c=1. Positive-pressure finite prefix at R=e^4,
regular center, no horizon, isotropic static TOV. No claim of vacuum
surface matching. Use exact synthetic samples of integrated solution,
not observations. T02 finite sample grid includes centre m=0,
r exact, monotone pressure. Reproduce relevant expressions from
pinned SIRA models.py/profile_bounds and pair code independently;
do not execute or edit upstream. T03-T04 require known positive
epsilon where P/epsilon used; nonincreasing epsilon for eta<=3w.
Caps and energy-density intervals supplied independently where needed.
T05 first use exact samples, then bounded synthetic measurement
interval widths declared before test. Pressure masses in kg in SI;
normalize in tests and restore dimensions. Numerical integration
refinement tolerance 1e-8 normalized, exact inequalities for finite
samples; report actual convergence and failures. One proof and
one independent check per target. Luna high agents in separate files.
No remote publication or sibling modifications.
Pinned SIRA c3aba9c3d5674c2bb3574b4199a6ba1ce8501b3f;
STO 27f8d868ed16cc121bd908dd641cb5859611d6a4; R70 and R72.
