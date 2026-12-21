# R105 · Sensor allocation for smooth angular acceptance

Follow R102 T02–T03, provisional P058. Known ideal P050 kernel K, probability angular law on [-1,1], fixed first two moments, A in C^3[-1,1] specified and known. Dimensionless beta and A. Absolute per-probe error epsilon, budget n; no unknown-measure regularity. Read pinned SIRA inverse and MATTER context. Prior R102 results development controls, exact derivation plus independent numerical controls 1e-10. Budget 8 min.
~~~mermaid
flowchart TD
 A["R102 cell weights"] --> T1["First-order quadrature"]
 T1 --> T2["Second-order weighted barycenters"]
 T2 --> T3["Signed acceptance derivative"]
 T3 --> T4["Optimized allocation by derivative weight"]
 T4 --> T5["Sharp or conditional finite-design comparison"]
~~~
T01 derive forward estimate for one probability law with known moment baseline, separate pair-difference errors. T02 exploit K' Lipschitz since |K''|<=2 for a probability law (<=4 difference) to cancel first-order term at A'''-weighted cell barycenters. T03 handle sign-changing A''' by splitting positive/negative weights; zero weights, endpoint atoms, actual probe speed domain. T04 optimize explicit bound using nonuniform cell sizes and compare midpoint/equal allocation, with assumptions if needed. T05 numerical controls on cubic/quartic acceptance, point beams, known moments, near band edge; compare same budget and bounded calibration error, give failure/limitations. No empirical claim. Full proof, checks and working paper.
