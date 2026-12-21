# R107 · Angular stability when moment calibration is noisy

Follow R106 and R102; P060 reserved. Pair of normalized probability laws P,Q on [-1,1], absolute scan difference bound delta at all speeds or known finite grid; first and second moment differences <=eta1, eta2. Classical ideal absorber. Dimensionless. Use P050 and R106 known controls, pin SIRA/MATTER. Budget 8 min, independent controls 1e-10.
~~~mermaid
flowchart TD
 A["R106 compact scan extension"] --> T1["Boundary polynomial correction"]
 T1 --> T2["CDF BV estimate with moment mismatch"]
 T2 --> T3["Finite grid uncertainty"]
 T1 --> T4["Recover moments from endpoint scans"]
 T3 --> T5["Noise calibration design"]
 T4 --> T5
~~~
T01 derive exact K(t) outside [-1,1] with unequal moments; bound extension over stencil region. T02 adapt W1 upper rate to scan+moment errors. T03 finite grid interpolation with K'' bounded; compare endpoint gaps. T04 infer m1,m2 from K(+/-1) limits and bound extrapolation from accessible speeds +/-b, b<1; no endpoint measurement presumed. T05 combine independent moment vs two endpoint probes, explicit conservative formula and sample test. Controls atoms, matched moments, finite cap, noise, impossible records. No empirical claim. Full proof, check.py, paper package and registry.
