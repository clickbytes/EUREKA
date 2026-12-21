# R116 follow-up · Is the composed one-sixth exponent sharp?

Coordinator, 21 December 2026, following the R116 draft at 10e3eb3 (worker files in progress). P069/F04 supplement. Baseline P054, P059 and P062 at a5e826b. This is a new post-comparison question. All proposed examples below are development controls. Single dimensionless probability law on [0,1] with matched first two moments, full calibrated kernel K(t)=integral (u-t)|u-t| dP. Mathematical transfer only. No physical identification of direction cosine with speed.

~~~mermaid
flowchart TD
 A[Composed one-sixth bound] --> B[1 Smooth the endpoint square root]
 B --> C[2 Optimize direct scan error]
 C --> D[3 Construct four nearby atoms with matched moments]
 D --> E[4 Test massive-only support and fixed moments]
 E --> F[5 Translate the exponent to minimax error]
~~~

Test h_r=sqrt(1+r-u²) and a signed third difference at 1-jd for j=1,2,3,4. Use derivatives and exact scan suprema at polynomial extrema. Compare the candidate quarter-power exponent with the composition result. Check if a shared compensating mixture can hold moments fixed across scales. Exact or 1e-10 controls, rational spacings 1/8, 1/16, 1/64, 1/256 and 1/1024. Include moment-boundary singleton and vanishing scan controls. Command .venv/bin/python experiments/R116/direct/check.py. Budget five minutes. Stop at proof, counterexample or explicit gap. No claim of optimal constants.
