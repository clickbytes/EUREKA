# R104 · Finite noisy Legendre reconstruction

Five targets from P046/F01/F02 and P044 phase calibration, motivated by finite-scan observation versus inverse stability. Let dimensionless convex differentiable f on real z or declared compact interval, g(beta)=inf_z(f(z)-beta z) with beta in a specified compact slope interval. Compare known P001 root/logcosh and P022 conditional share, SEED dispersion control and time-matters D1-068 at pins. No assumption g is an operational clock without coupling. Exact or independent numerical controls 1e-10, budget 8 min.
~~~mermaid
flowchart TD
 A["P046 dual inversion"] --> T1["Finite sample lower envelope"]
 T1 --> T2["Bound upper envelope with curvature"]
 T1 --> T3["Discrete inverse ambiguity"]
 T2 --> T4["Momentum reconstruction and errors"]
 T3 --> T4
 T4 --> T5["Root/share model discrimination"]
~~~
T01 derive discrete finite noisy sample bounds on restricted-domain f. T02 give explicit approximation error using slope-grid gap and known z range or curvature. T03 construct different dual laws at finite equal sample records preserving convexity, evenness and positive branch if possible. T04 derive secant bounds on z=-g' with bounded noise and optional known curvature. T05 choose discriminating measurement for root and conditional share or logcosh, compare finite inverse error. Controls exact constant/linear limits, missing slope coverage, endpoints, infeasible data. Separate known from assumed and no novelty claim. P056 reserved. Deliver proof, reproducible checks and paper if verified.
