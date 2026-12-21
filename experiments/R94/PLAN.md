# R94 · Pressure reconstruction, rest-energy ambiguity and lapse

Cross-domain continuation of R93 Legendre inverse and P001 energy-origin ambiguity. Candidate P047. Read pinned STO E9/E9b/E10 from proofs/correspondence.py, SIRA research/notes/R74-rate.md and pressure inversion, MATTER docs/PHYSICS.md and physical-sector-separation.md, mass-confusion C-0003 and P029. Pins docs/pins.json. Cold one-species perfect fluid initially, n>0 particle number density, epsilon total local energy density, P pressure, mu_ch=∂epsilon/∂n chemical potential (distinct from scalar range), natural units c=G=1 for hydrostatic equations, SI dimension checks for densities and sound speed. Thermodynamic identity P=n epsilon'−epsilon from fixed particle count and reversible volume change, zero temperature and no composition changes. Positive enthalpy per volume assumed where dividing. Fixed spatial metric or declared static spherical TOV model only. No empirical claim. Frozen five-target development plan; exact symbolic and 50-digit quadrature residual tolerance 1e-8, report domains and failures. Budget 12 minutes of ongoing hour. Compare missing rest-energy data with P001 and information-recovery criteria P016.

~~~mermaid
flowchart TD
  A["R93 Legendre inverse / P001 offsets"] --> T1["T01 cold pressure to energy density"]
  B["STO E9b Klein relation / SIRA R74"] --> T2["T02 recover missing constant from clock lapse"]
  T1 --> T2
  T1 --> T3["T03 DEC and sound-speed caps"]
  C["SIRA TOV pressure inverse / P027"] --> T4["T04 local geometric calibration"]
  T2 --> T4
  D["MATTER composition and PSS"] --> T5["T05 multi-species null directions"]
  T1 --> T5
  T3 --> T5
~~~

| Target | Procedure and controls |
|---|---|
| T01 | Derive cold pressure identity from E=epsilon(n)V at fixed N=nV. Solve epsilon/n=C+integral P(n)/n² dn, show Cn term leaves pressure unchanged but changes chemical potential, trace and total rest energy. Compare P001 additive free energy offset vs per-particle physical contribution. Test P=0, polytropic K n^Gamma, Gamma=1 log, ultrarelativistic Gamma=4/3 vs nonrelativistic 5/3; dimension check. |
| T02 | Static hydrostatic dP/(epsilon+P)=−d ln N_lapse, dP=n d mu_ch gives Klein N_lapse mu_ch const. For pressure/n curve known up to C, derive C from two lapse ratio and density readings; compare SIRA R74 integral and STO E9b. Exact formulas, positive chemical potential, equal lapse degeneracy, equal density and constant-pressure controls. Propagate small bounded ratio error and show poor conditioning as ratio→1; known mu_ch at one point alternative calibration. |
| T03 | For P=K n^Gamma, K>0, Gamma>1 and epsilon=Cn+P/(Gamma−1), derive DEC (epsilon>=|P|) and causal stable barotropic sound speed dP/d epsilon in [0,1] bounds on C over finite n interval. Compare Gamma=4/3,5/3,2,3, cold mass-confusion motivation only, not stellar stability claim. Show one calibrated local sound speed at n>0 identifies C under assumptions. Include infeasible C and zero pressure derivative degeneracy. |
| T04 | In static spherical TOV, use local r>0, m, P, P' and untrapped radius to invert epsilon when active coefficient nonzero. Combine with T01 P(n) family to identify C from calibrated m/r and pressure gradient, compare exact TOV vs SIRA empirical Newtonian widening from R72–R74. State limits: m itself is integrated energy and cannot be inferred merely from P,n without additional assumption. Include P'=0, vanishing active coefficient, near horizon conditioning, positive density and gradient consistency. Test known constant-density interior or local algebraic control. |
| T05 | Multi-species cold mixture with n_i, pressure P=sum n_i ∂epsilon/∂n_i−epsilon. Along density rays n_i=n x_i, derive general null epsilon→epsilon+n C(x), arbitrary smooth composition function. Show pressure across all compositions cannot identify C(x). Chemical potential differences and common energy reference calibration needed; exact two-species witnesses with same P(x,n) and different trace/composition equilibrium. Distinguish frozen composition vs chemical equilibrium; MATTER metadata and SIRA observation planning context. Compare one independent measurement per fixed composition vs full composition family, no minimality beyond allowed class. |

Three Luna High agents disjoint T01/T02, T03/T04, T05; coordinator cross-reviews and independent exact/numerical checks. Source files read only, log full pins, plan SHA, output and failure corrections. Publish only supported derivations as a working study. Next graph selected from pressure/lapse conditioning, EOS causal bounds or multi-species inverse ambiguity. No full stellar solution or actual matter parameter inferred.
