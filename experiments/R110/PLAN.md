# R110 · Stable band reconstruction with density constraints

R102 instability and R106 transport rate motivate asking which independent regularity constraint repairs band mass. P063 reserved. Angular probability densities bounded 0<=f<=L on [-1,1], no atoms, known first two moments if stated, ideal normalized scan K. Fixed band [0,1] and interior thresholds; compare arbitrary measures. P050 and P054/P059 controls, pin SIRA inverse and MATTER context. Exact and numerical tolerance 1e-10, 8 min.
~~~mermaid
flowchart TD
 A["R102 band instability"] --> T1["CDF smoothing error"]
 B["R106 transport metric"] --> T2["Compare transport-to-band estimate"]
 T1 --> T3["Density-limited matching lower witness"]
 T3 --> T4["Optimal noise exponent"]
 T2 --> T5["Finite stencils and design"]
 T4 --> T5
~~~
T01 derive bounded-density CDF recovery from triangular second differences and scan noise, optimize h. T02 compare weaker transport-based bound from W1. T03 construct nonnegative piecewise-constant densities with common baseline and signed zero first three moment perturbation localized around threshold, density cap independent of h. T04 show matching exponent via scaled perturbation if feasible (e.g. L>1/2), fixed moments and fixed band. T05 finite stencil near endpoints, known endpoint convention, noise factors and explicit controls. No unmeasured regularity inferred. Full proof/check/registry and rendered paper.
