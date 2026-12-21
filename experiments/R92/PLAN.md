# R92 · Exact common clock rates and the kinematic domain

Five-target continuation of R91 finite matched-speed phase and native time-matters carrier comparison. Candidate P045. Pinned SEED docs/dispersion-control.md, time-matters D1-065/D1-078 and native lattice formulas, Objectivity S1–S3, EUREKA P001/P024/P026/P044 and P016. Read source statuses and pins in docs/pins.json. Classical differentiable Hamiltonians, SI p momentum, U positive energy coordinate, H energy, v=partial_p H, R=partial_U H dimensionless, z=pc/U. Clock-rate comparison interpreted operationally only in a specified diagonal phase model. Use same coordinates and units for all derivatives. Domain U>0, real p, stated subdomains for finite intervals. No empirical claims. Frozen plan, exact algebra and numerical controls at 50 digits and tolerance 1e-8, report domain and failures. Budget 12 minutes of ongoing hour. Five targets.

~~~mermaid
flowchart TD
  A["time-matters D1-065 / R91 phase secant"] --> T1["T01 exact common finite-gap functional equation"]
  B["SEED norm and P001 alternative dispersion"] --> T2["T02 fixed-p vs fixed-v homogeneity"]
  T1 --> T2
  C["P016 measurement fibres"] --> T3["T03 approximate affine recovery and hidden oscillations"]
  D["R91 lattice finite matched-speed phase"] --> T4["T04 native lattice common-rate obstruction"]
  T2 --> T5["T05 finite rectangle integrability test"]
  T3 --> T5
  T4 --> T5
~~~

| Target | Procedure and controls |
|---|---|
| T01 | At fixed p suppose every finite interval [U,U+d] has secant R(p) independent of endpoints, derive H(p,U)=R(p)U+C(p). With bounded |v|<=c for all U>0 show R'(p)=0 at fixed p; if H(0,U)=U then R=1. Compare finite bounded U domain where nonconstant R allowed, and single calibrated d only (hidden smooth periodic term). For two incommensurate gaps on full real domain, continuous periodic remainder and dense translates force constant; state why positive half-line requires extension and boundary assumption. No claim independent-offset law actually physical. |
| T02 | For homogeneous H=U f(z), derive R=f−zf', v=c f'. Exact common fixed-p rate in U implies f''=0 away from z=0; even smooth rest f'(0)=0 gives trivial f constant. At matched coordinate speed with invertible f', fixed-speed plane phase H−pv=U[f−zf'] yields exact common gap rate for any such homogeneous model. Compare root and 1+log cosh z at matched v, derive distinct rate function and low-speed expansion through fourth order, domain |v|<c, standard proper-time factor and SEED norm hypothesis kept separate. |
| T03 | Given derivative-rate spread on a bounded energy interval or finite set of secants, derive affine-band bound relative to midpoint or secant reference from integral; show what bound on curvature follows only with additional smoothness/convexity. Construct explicit smooth sine perturbation vanishing at all equally spaced energy measurements but altering derivatives between them. Include a bounded velocity domain and verify zero rest perturbation/positive rate on restricted interval. Distinguish lack of identifiability from uncertainty. |
| T04 | Use native Dbar(v;theta1,theta2) from R91 T04. For matched v!=0, derive monotonic derivative of D(theta,v) and strict ordering of averages on non-overlapping coin intervals. Check gap→0 and v→0 controls, low-v expansion and bounded speed domain. Independent share b gives R=b+(1-b)Dbar; only b=1 or v=0 can make every interval rate equal in this specific native-model class, with same b fixed and positive coin-angle increments. Compare continuum homogeneous model at fixed v and time-matters D1-078 scope. |
| T05 | Use v=H_p,R=H_U and integrate along a p,U rectangle; exact H differences around loop sum zero. Derive finite measurement compatibility of energy-transfer secants and integrated velocities, compare P024 hybrid SEED root velocity plus affine share rate. Construct explicit nonzero loop via direct integration for p1=0,p2>0,U1,U2>U0, b>0, check b=0, zero sides, sign and mixed partial. Include bounded independent measurement errors and phase modulo ambiguity: finite gaps require unwrapped angular phase and calibrated energy transfer. Identify which observable must be independently measured for meaningful inconsistency. |

Three Luna High agents disjoint T01/T02, T03, T04; coordinator T05 and independent mathematical audits. Record plan commit, source hashes and full outputs. No source modifications, no observed rate anomaly. Next graph selected from finite-domain recovery, native-vs-continuum disagreement or experimental closure. Publish results, evidence, registry and final forms after independent controls.
