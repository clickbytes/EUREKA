# R79 · Radial-acceleration relation and optical-versus-dynamical inference

Frozen 2026-12-21 from mass-confusion C-0004/C-0005 and STO E8.
Parent 2234a5ba7867c30ae381edc9b4a6db5b8e405bf9.
Use the historical reported fitted formula, not a new empirical fit.
Compare exact consequences and missing physics in differing observables.

~~~mermaid
flowchart TD
    A["mass-confusion C-0004/C-0005 RAR fit"] --> T1["T01 · invert and condition"]
    A --> T2["T02 · spherical effective source"]
    A --> T3["T03 · acceleration and surface-density geometry"]
    B["SEED iter-114 null scale coincidence"] --> T4["T04 · dimensionless scale uncertainty"]
    A --> T4
    C["STO E8 metric vs conformal scalar"] --> T5["T05 · same acceleration, different lensing"]
    T2 --> T5
~~~

| Target | Transformation | Completion |
|---|---|---|
| T01 | Historical RAR y=g_bar/(1-exp(-sqrt(g_bar/g†))) | Prove monotone inverse and sharp log-elasticity range, derive small/large acceleration limits and reconstruct equal contribution crossing. |
| T02 | Interpret given radial acceleration as spherical Newtonian effective source outside finite baryonic point mass | Derive apparent enclosed mass and density profile, sign and far-field circular-speed limit. Distinguish effective mass from dark matter detection. |
| T03 | C-0004 surface density g†/(2pi G) | Specify planar sheet versus spherical projected-average geometry and exact factors, compare equal-contribution scale to g† itself. |
| T04 | C-0004 g†/(cH0) and SEED iteration 114 negative result | Recompute historical ratio/uncertainty from source numbers, compare 1/(2pi) and note prior null p=.86 with scope; no new fit or numerical coincidence claim. |
| T05 | RAR dynamical acceleration coupled to STO E8 optical split | Construct two weak static model potentials on a finite radial domain with identical slow radial acceleration but different optical metric: all excess as metric potential vs all excess as conformal scalar acceleration. Give lensing functional and explain boundary/weak-field limits; no empirical identification. |

SI g_bar,g†,g_obs in m/s², positive baryon M and radius r outside
its support. T02 Newtonian spherical effective source, with finite
radial domain for weak-field interpretation because asymptotic
isothermal mass extends unbounded if extrapolated. T03 infinite
planar sheet or defined spherical projected mean, do not infer
geometry from acceleration. T04 historical input g†=1.20e-10
with random ±0.02 and systematic ±0.24 in same units, H0=67.4
km/s/Mpc held fixed for comparison. No current observational claim.
T05 first-order static dimensionless potentials U_m,U_s and
common conformal scale as in E8; gradient signs explicit.
Lensing along line confined to declared finite weak-field
domain; a point-mass idealization may be compared in the standard
weak limit with additional boundary assumption. No assertion
that these are complete field-theory solutions.

One analytic proof or obstruction and exact or 50-digit control
per target; normalized tolerance 1e-8. Include zero/large limits,
infeasible inputs, geometry and units; log literature queries
and source status. Three Luna high agents, separate files, no
source modifications or empirical claims.

Pinned mass-confusion 81f9c6d0a154d31adfbe349c9c9fe3fd56e9613f
claims/C-0004.md, C-0005.md, analysis/scales.py;
SEED 04680c8c23ed664c83dd51f4ec4219f6e90e0322
docs/iterations/iter-114-report.md;
STO 27f8d868ed16cc121bd908dd641cb5859611d6a4
proofs/correspondence.py E8, E8c; P016 and R78.
