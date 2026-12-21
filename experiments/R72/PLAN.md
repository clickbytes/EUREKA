# R72 · Stress-test the pressure-route relativistic correction

Frozen 2026-12-21 from R70/T05 and STO E9/E10. Parent
30f7b79a9f21f267a19833760b9c62620a0fae0a.
A potential discrepancy is targeted explicitly: SIRA's 2.6 pressure
guard is labelled empirical. Investigate whether it can be exceeded
by a self-consistent relativistic profile within stated assumptions.

~~~mermaid
flowchart TD
    A["R70/T05 exact TOV correction"] --> T1["T01 · constant-w singular control"]
    B["SIRA empirical 2.6 guard"] --> T1
    T1 --> T2["T02 · regular-core numerical counter-control"]
    C["STO E9 lapse"] --> T3["T03 · constant-w lapse and boundary"]
    T1 --> T3
    T2 --> T3
    D["STO E1 units and MATTER record context"] --> T4["T04 · TOV scaling family"]
    A --> T4
    E["STO E10 Tolman and trace"] --> T5["T05 · pressure-ratio trace bounds"]
    C --> T5
~~~

| Target | Question | Completion |
|---|---|---|
| T01 | For the singular self-similar TOV profile eps proportional to r^-2 and P=w eps, derive compactness and exact pressure-route mass ratio | Compare to SIRA factor 1/(1+2.6w), identify any discrepancy with the singular-centre exclusion explicit. |
| T02 | Integrate regular-center constant-w TOV solutions for w=.01,.05,.1 over finite radial ranges | Independently refine numerical ODE integration and test pressure-only correction, density mass, and actual regularity. Locate a valid profile where empirical guard fails or mark unresolved. Nonzero boundary pressure allowed for a profile prefix; external boundary/domain explicit. |
| T03 | Integrate E9 for P=w eps and compare with T01–T02 | Determine lapse ratio from pressure ratio, central and outer-limit behavior, missing normalization, and vacuum-boundary obstruction. |
| T04 | Scale actual TOV equations and the SIRA pressure and density inversions under a common density scale lambda at fixed G,c | Derive r,m,eps,P scaling, decide invariant compactness and lapse and distinguish physical homologous families from changes of units. |
| T05 | Transform E10 trace/Tolman mass ratio to a weighted average of (eps-3P)/(eps+3P) | Derive sharp algebraic bounds with pressure-ratio cap, compare uniform-star sign in R70 and identify when bounds alone imply nonnegative trace. |

GR static spherical isotropic perfect fluid, G,c fixed in SI; use
G=c=1 for normalized ODEs and restore units. P=w eps, w>0 for
T01–T03; T01 singular at centre and infinite if extended, serve
as development control only. T02 regular eps(0)>0 and m(0)=0,
m=4pi eps(0)r³/(3c²)+O(r⁵), positive pressure, no trapped surface
over analyzed prefix. Integrate actual TOV and mass ODE as well as
Newtonian integral accumulator. Verify one refinement series and
an independent formula using Q from R70/T05, tolerance 1e-8 for
normalized final quantities or state failure and tighten. Use
finite log-radius range and monitor errors, report actual commands,
units, input w and stopping criteria. T04 use scale lambda>0 and
same EOS form with appropriately scaled parameters; no data fit.
T05 assume N>0, eps>0 in matter, P>=0, finite integrals in E10
static domain. Avoid claiming all algebraic equality cases solve
global TOV. No observational data.

One analytic route plus independent check per target; explicitly
retain failures and source native status. Three high-reasoning
gpt-6-luna agents; no remote publication.
Pinned STO 27f8d868ed16cc121bd908dd641cb5859611d6a4
(proofs/correspondence.py E1 E9 E10); SIRA
c3aba9c3d5674c2bb3574b4199a6ba1ce8501b3f
(models.py, research/notes/N32-regime.md and A94-readers.md);
MATTER bd4b4f2ed3e8a3b8c352ec05f1108e9a30c46323 context;
R70/T01,T03,T05 conditional transformations.
