# R100 · Recoil histories, proper-time and phase reconstruction

Five-target continuation of R99 and P017/P033, original Einstein mass-energy comparison P001/R01, STO E3/E6 and time-matters D1-065. Candidate P053. Classical special-relativistic lump with positive timelike four-momentum, piecewise coasting between ideal photon emission impulses, prescribed lab emission energy/directions. Full closed system includes escaped radiation; target is open during emission. SI units c, h, hbar; use dimensionless c=1 only in declared controls. Conditional Compton angular phase Phi=(c²/hbar)∫M d tau, full cycles Phi/(2pi); no operational transition clock derived from this ansatz. Source pins docs/pins.json. Frozen development plan with exact symbolic and 50-digit quadrature residual tolerance 1e-8, report domains and failures. Budget 6 minutes of remaining one-hour session for derivations, reserve final verification. Use known zero-recoil source laws only as controls. No empirical claim or source modifications.

~~~mermaid
flowchart TD
  A["R99 asymmetric emission invariant"] --> T1["T01 order-dependent intermediate recoil"]
  B["R99 mass-time integral / STO E3"] --> T2["T02 phase and proper-time along two histories"]
  T1 --> T2
  T2 --> T3["T03 exact history integrand in lab variables"]
  C["P017 moment bounds"] --> T4["T04 sharp integral bounds from reduced records"]
  T3 --> T4
  D["STO E6 moving calorimeter / R85 boundary"] --> T5["T05 complete-system vs open-target phase budget"]
  T4 --> T5
~~~

| Target | Procedure and controls |
|---|---|
| T01 | Construct two emission histories with same initial and final target four-momentum and same two lab photon momenta, opposite order; initial M c²=10 in normalized units, photons e1=1 +z, e2=2 −z, at t=0 and t=T (or shared separated times). Verify intermediate timelike masses and velocities, final invariant and total radiation equality. Equal-photon symmetric order control and explicitly exclude impossible masses. This is kinematic preparation, not a microscopic lifetime law. |
| T02 | Compute rest proper-time interval and stipulated integrated mass phase for intermediate coasting states in T01, plus identical pre/post intervals if present. Compare unequal emission orders at fixed lab duration, proper-time difference, mass-phase difference and final endpoints. Exact formulas, numerical values, signs, recoil-free and equal-energy symmetric controls. Distinguish proper time from mass-weighted phase and full cycles. |
| T03 | For instantaneous target lab energy E>0, vector momentum p, M²c⁴=E²−c²|p|², d tau/dt=Mc²/E. Derive integrand M c² d tau=(E−c²|p|²/E)dt. Compare free homogeneous relativistic action H−p v, P044 matched path phase, mass history measured in wrong coordinate time, fixed momentum/velocity cases. Dimension checks and limits p=0, speed→c, finite positive M. |
| T04 | Given time T, integrated lab energy A=∫E dt and integrated momentum B=∫p dt, derive upper bound for mass-phase energy integral using weighted Cauchy/Jensen, equality fixed velocity. With |v|<=V<c obtain sharp lower bound (1−V²/c²)A in class of unrestricted measurable instantaneous E,p profiles with fixed A,B and feasible |B|<=V A/c²; verify units and feasibility. Explicit balanced endpoint mixtures and constant-velocity upper witness. Distinguish reachability under physical emission law from relaxed profile class. Add measured ∫c²p²/E as exact sensor. |
| T05 | Compare STO E6/E6c finite isolated moving-calorimeter integral and R85 boundary relation to piecewise open target. State when each closed coasting segment yields the same mass-phase integrand under full stationary support stress and when emission boundary/endpoint terms are needed. Derive phase of entire isolated source+radiation if treated as invariant total mass and fixed centroid velocity, compare target history order. Construct distinction through T01 witness, retain no operational clock conclusion without transition law. End with next five proposed questions, unexecuted. |

Three Luna High agents disjoint T01/T02, T03/T04, T05; coordinator independent checks and final synthesis. Record SHA, source hashes and full outputs. Publish only supported derivations and controls; mark incomplete tasks OPEN when deadline approaches. No empirical claim.
