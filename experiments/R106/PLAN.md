# R106 · Stability of angular measure in transport distance

Follow R102 fixed-moment instability and smooth recovery; P059 reserved. Probability laws on [-1,1] matched m1,m2, ideal calibrated detector kernel K. Investigate W1 distance of axial measures (dimensionless Euclidean cost), full scan discrepancy <=delta. Exact endpoint conventions. P050 and R102 development controls, pinned SIRA and MATTER context. Analytic plus independent numerical tolerance 1e-10. Budget 8 min.
~~~mermaid
flowchart TD
 A["P050 K'''=-4w"] --> T1["CDF and transport metric"]
 T1 --> T2["Smoothing upper bound"]
 T2 --> T3["Fixed-moment lower witness"]
 T3 --> T4["Rate optimality"]
 T2 --> T5["Finite noisy scan metric"]
 T4 --> T5
~~~
T01 derive W1=integral absolute CDF difference and explain atom/boundary conventions. T02 obtain upper rate O(delta^(1/3)) via triangular second differences and bounded variation translation; extend K by zero outside under moment match. T03 repeat scaled local quadratically cancelling positive pairs on disjoint intervals, check equal moments and normalization, fixed-moment via shared endpoint mixture if possible. Establish scale of W1 and sup scan. T04 determine matching exponent or correction, distinguish band indicator. T05 finite equally spaced scans with bounded noise using Lipschitz or piecewise linear interpolation bound, distinguish possible improvements. Controls identical law, endpoints, R102 cluster, high-frequency witness. No empirical or priority claim. Full proof, executable checks and working paper.
