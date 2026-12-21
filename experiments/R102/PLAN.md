# R102 · Stable angular information from finite moving absorber scans

Five targets, normalized angular measure on [-1,1], ideal calibrated absorber P050. Fixed lab energy and axial first and second moments. Source pins docs/pins.json; read P049–051, SIRA N13 and MATTER context. All known results are development controls. No empirical claims. Frozen protocol before work. Budget 8 minutes. Exact residuals or independent numerical tolerance 1e-10. Preserve atom conventions and sensor speed domain (-1,1).

~~~mermaid
flowchart TD
 A["P050 F05 finite null space"] --> T1["Sharp band instability at fixed moments"]
 A --> T2["Smooth acceptance envelope"]
 B["P050 F02 kernel inversion"] --> T3["Uniform scan stability"]
 T2 --> T4["Exact finite-probe certificate"]
 T1 --> T5["Noise and next sensor design"]
 T3 --> T5
 T4 --> T5
~~~

T1 construct positive equal-moment pairs straddling a band edge with uniformly vanishing scan discrepancy and nonvanishing band mass contrast. T2 derive bounds for continuous acceptance from piecewise-quadratic approximation and scan errors. T3 derive quantitative stability for smooth observables using integration by parts and handle endpoints. T4 characterize exact representability of acceptance by finite scan kernels plus known moments; provide explicit examples. T5 compare adaptive versus uniform acquisition with finite error, identify impossibility and constructive guarantees. Controls: constant, linear, quadratic acceptance; point atoms; zero noise; finite grid. No regularity of unknown measure assumed. No direct measurement of target as a proposed solution. Report proof, counterexample, scope and reproducible independent checks.
