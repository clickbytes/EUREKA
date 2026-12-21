# R83 · Local field trace, improvement and finite-time accumulation

Frozen 2026-12-21 from STO/objectivity trace.py T1–T3, O2 and E6,
and R69/R81 boundary-aware trace studies. Parent 8fa159511d7fcf479c8f14f269b340c4f8dbb1b0.
Target direct source formula boundaries and possible overgeneralizations.

~~~mermaid
flowchart TD
    A["objectivity/STO T2 massive scalar trace"] --> T1["T01 · pointwise vs identically zero trace"]
    A --> T2["T02 · harmonic mode average"]
    A --> T3["T03 · massless nonconformal counter-control"]
    A --> T4["T04 · improvement boundary term"]
    B["STO E6 / R69 finite-time trace"] --> T4
    A --> T5["T05 · general potential trace"]
    C["R81 constant vacuum shift"] --> T5
~~~

| Target | Direct transformation | Completion |
|---|---|---|
| T01 | Source T2 conformal trace -m² phi² | Re-derive on-shell stress trace with correct improvement sign, distinguish pointwise zeros of phi from identically traceless nontrivial field; explicit massive harmonic node witness. |
| T02 | Real massive harmonic mode in flat spacetime and STO E6 trace/rest-energy ratio | Compute time/space averaged trace and energy for rest and traveling mode; distinguish ratio to lab energy from ratio to invariant mass for a specified periodic/mean model, and boundaries from localized isolated systems. |
| T03 | Source T1 broad matter-without-rest-mass wording vs T2 nonconformal scalar and T3 Maxwell | Construct massless standing wave with nonzero canonical trace locally, show conformal improvement and Maxwell n=4 zero. Identify exact premise needed. |
| T04 | Compare trace at two improvement coefficients xi; R69 finite-interval estimator | Derive difference as box(phi²) boundary flux, integrate finite time slab, exact periodic-cycle cancellation and nonzero subinterval witness. |
| T05 | General differentiable scalar potential V(phi), conformal improvement xi=1/6 in four dimensions | Derive on-shell trace phi V'−4V, monomial cases, mass+quartic+constant shift, connect classical vacuum shift to R81. Distinguish quantum trace anomaly beyond this classical calculation. |

Natural units c=hbar=1 for scalar field in flat four-dimensional
Minkowski, signature (-,+,+,+), on-shell box phi=V'(phi).
Canonical kinetic term and source improvement sign
+xi(eta_mu_nu box−partial_mu partial_nu)phi².
m>=0, real smooth fields, no curvature term. Use periodic
finite spatial domain or specified slab for harmonic controls;
do not infer operational clock coupling or localized mass unless
system boundaries are explicit. T02 if using plane wave, use
averaged densities and periodic model; total four-momentum must
be declared before identifying an invariant mass. T03 standing
wave solves massless equation; local trace can vanish at special
points without global identity. T04 boundary formula for finite
domain and time; require smooth solution and prescribed boundary
conditions. T05 positive or signed potential terms considered
algebraically, no stability claim for arbitrary potentials.
One proof or explicit obstruction and symbolic/50-digit control
per target; normalized tolerance 1e-8. Include field zero,
m=0, xi=1/6, slab endpoint signs, homogeneous quartic and
constant term. Three Luna high agents, distinct evidence files.
No source changes or empirical claim.

Pinned objectivity fa10bc3c638e98bb2607ba72ccc7e8e1f99a477d
proofs/trace.py, README O1/O2; STO
27f8d868ed16cc121bd908dd641cb5859611d6a4
proofs/trace.py, docs/moving-calorimeter.md; R69, R81.
