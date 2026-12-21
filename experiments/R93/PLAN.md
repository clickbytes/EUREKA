# R93 · Reconstruct a dispersion law from calibrated moving phase rates

Continuation of R92/T02, P001 alternatives and R91 finite phase calibration. Candidate P046. Read pinned SEED dispersion control and actual f root/logcosh formulas; time-matters D1-065/D1-078, Objectivity S1/S3, P001, P024, P044/P045 and P016. Model H=U f(z), z=pc/U, U>0, f even C² strictly convex on real line, f(0)=1, f'(0)=0, f''(0)=1 (Newton calibration), |f'|<1 and range (-1,1) unless a boundary arm explicitly changes domain. SI c speed, beta=v/c=f'(z), dimensionless g=f−z f' is a phase-rate response only under the R91 matched-speed diagonal plane-wave model and known calibration. Do not equate unrestricted biological/atomic clock rates with this derivative. No empirical claim. Frozen five-target development plan; exact symbolic and 50-digit quadrature checks normalized/absolute tolerance 1e-8, report infeasible domains and limits. Budget 12 minutes of ongoing hour. Source pins docs/pins.json.

~~~mermaid
flowchart TD
  A["R92 fixed-speed rates root & logcosh"] --> T1["T01 Legendre inverse from g(beta)"]
  B["P016 measurement fibres"] --> T2["T02 finite sensor / convex dual reconstruction"]
  C["time-matters affine share / P024"] --> T3["T03 unknown rate share and calibration rank"]
  T1 --> T3
  T1 --> T4["T04 interpolating conditional dispersions"]
  T2 --> T5["T05 derivative-free finite consistency test"]
  T3 --> T5
  T4 --> T5
~~~

| Target | Procedure and controls |
|---|---|
| T01 | Derive z=−g'(beta), f=g−beta g' with beta=f'(z), inverse for smooth strictly concave g and proper endpoint map. Prove f recovered via supremum beta z+g(beta), track sign, units, origin and speed limit. Root g=sqrt(1−beta²), logcosh g=1−.5 ln(1−beta²)−beta atanh beta; recover native f both exactly. Check finite derivative domain, nonconcave candidate rejection, g''(0) normalization. |
| T02 | Show uniform rate-function error translates to uniform convex-dual energy error on common beta domain, while derivative-based momentum inference may be unstable without regularity. Derive finite-grid lower bound from taking max of beta_j z+g_j^lo; upper bound via concavity or Lipschitz bound when known slope cap on compact beta interval. Include measurement intervals, endpoints, out-of-domain z, root/logcosh controls and explicit two distinct g fitting same sparse records but different f. |
| T03 | Conditional measured R=b+(1−b)g(beta), common b unknown and calibrated Newton f''(0)=1: derive b from curvature R''(0) and contrast if rest independent, dimensional momentum scale unknown or finite samples only. Compare exact lattice calibration in P026 and R91; continuum fit alone insufficient. Construct two b/dispersion pairs consistent with finite measured rate records under relaxed origin curvature, and show independently measured slope/kinematic calibration removes ambiguity in stipulated class. b=1, beta=0 degeneracies. |
| T04 | Convex mixture g_lambda=(1−lambda)g_root+lambda g_logcosh for lambda in [0,1]. Check strict concavity and endpoint slope; obtain implicit f via z inverse, same Newton expansion and speed cap, common-rate at fixed beta. Derive expansion g through beta^4, high-speed limits and SEED norm residual. Independent real numerical inverse and energy checks at beta=.1,.6,.95; show which lambda satisfy SEED norm for all beta and whether measured clock factor can distinguish. This is a declared candidate family, novelty open. |
| T05 | From g'=−z derive finite identity g(beta2)−g(beta1)=−integral z(beta)d beta, comparison with P024 integrability and R92 loop. If z monotone, endpoint rectangle gives sharp interval; finite measurement errors broaden it explicitly. Test synthetic root and logcosh with calibrated pairs and a hybrid root momentum/logcosh phase curve. Distinguish exact derivative mismatch and finite interval obstruction; choose a concrete beta grid and precision where failure detectable or not. Propose next graph based on recovery, calibration or hybrid inconsistency. |

Three Luna High agents disjoint T01/T02, T03, T04; coordinator T05 and independent numerical audits. Source file hashes, plan SHA, output and failures retained. No upstream scripts or source modifications. Publish supported derivations and controls with PDF/registry/atlas. Next graph selected from actual mathematical records, not an asserted clock measurement.
