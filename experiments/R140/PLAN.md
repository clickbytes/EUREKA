# R140 · Shared rest reading · P093

Session 07, EUREKA coordinator, 2026-12-21. Frozen design, development examples only.
Base 639f62d1fdd44cf8b1db9395e2ee8a09959996c7, P092/F01–05. SEED 04680c8c23ed664c83dd51f4ec4219f6e90e0322 docs/dispersion-control.md root control. time-matters 4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1 proofs/D1-068.md normalized affine rate. Pins for all five targets in baseline.txt.

~~~mermaid
flowchart TD
 A["P092 + SEED + time-matters · bounded errors"] -->|derive feasible scales| B["P070 + moving calorimeter · test transfer"]
 C["P080 + P088 + MATTER + mass-confusion · additive offsets"] -->|check energy origin| B
 D["P071 + P082 + time-matters · norm selection"] -->|challenge root premise| A
 E["P085 + P086 + SIRA · pressure vs stress"] -->|check closure| B
~~~

One lab, one state. Compare exact inversion with independent finite closed intervals on positive gaps a,b (J, require a<b) and readings (common detector units). One shared rest value. Assume stable affine response to M/(M+K), M=m_i c²>0 J, S>0. Exclude inferred gaps, separate copies of rest and independent treatment of I and feasibility. Expect a possible open infinity. Try to refute by vanishing contrast, touching bounds and a fourth point. Cross-check by eliminating affine parameters in a different order. Stop after one exact projection or explicit gap. One proof and exact SymPy controls, zero tolerance, .venv/bin/python experiments/R140/check.py. No simulation, fit or claim of empirical validity. Later targets require separate plans.
