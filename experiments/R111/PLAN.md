# R111 · Photon order optimization and finite observations

Follow R101 prefix feasibility and P053 phase functional; P064 reserved. Fixed future null list, fixed pre-emission waiting slots, initial and final future timelike. c=1 unless restored. Model free coasting between pulses. Source STO moving calorimeter, mass-confusion context and time-matters calibration pins. No dynamical preparation claim. Exact and numerical 1e-10, 8 min.
~~~mermaid
flowchart TD
 A["R101 all prefixes feasible"] --> T1["Subset dynamic programming"]
 T1 --> T2["Two-photon swap criterion"]
 T2 --> T3["Greedy policy counterexample"]
 T1 --> T4["Partial order constraints and uncertainty"]
 T3 --> T5["Independent order-sensitive observables"]
 T4 --> T5
~~~
T01 derive subset recursion for minimum/max mass phase and proper time, O(n2^n) complexity under fixed slots. T02 derive local adjacent swap criterion with prefix E,p, energy and direction, compare objectives. T03 find exact list where naive energy ordering or greedy objective fails or prove special case. T04 bounds with partial order/timing info and photon list, show feasibility rejection. T05 derive minimal additional order sensor for explicit example, compare final momentum/recoil and time-integral, operational phase conditional. No novelty claim. Full proof/check/registry and paper.
