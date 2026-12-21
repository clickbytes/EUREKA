# R117 · Which energy offsets survive transfer between states?

Coordinator protocol, 2026-12-21. P070. Baseline a5e826b and docs/pins.json. Record freeze SHA and any later dependencies in RUN-001.md. All supplied examples and hypotheses are development controls. No blind evaluation or priority assessment.

P022/F03, P044/F01–02, P046 and pinned SEED dispersion control, time-matters and STO moving calorimeter. Compare homogeneous observed-norm dispersion (constant share across states) with additive excitation of a fixed base (constant partition across excitations). Use SI, one inertial frame, U=rest energy in J and M=inertial rest scale in J. Single body plus separate transfer ledger. No absolute energy calibration from motion, no assumption U=M, no equating a stipulated readout with a physical phase.

~~~mermaid
flowchart TD
 A[Observed record]
 A --> B[1 Normalize both dispersions]
 B --> C[2 Match inertia at one state]
 C --> D[3 Compare offset changes over two states]
 D --> E[4 Derive fixed-p and fixed-v gap tests]
 E --> F[5 Identify a discriminating transfer measurement]
~~~

Derive necessary and sufficient matching conditions under a single common additive zero and common momentum calibration. Check shared curvature, zero share, nonzero share, rest versus motion and a signed finite-gap example with bounded calibration error. State whether drifting shares or offsets can absorb the test. Independent check by direct energy differences.

Use .venv/bin/python experiments/R117/check.py. Exact algebra or absolute error ≤1e-10 on stated finite controls. Budget eight minutes of worker time. Stop at proof or explicit obstruction, executable controls and a working paper. Record failed controls and amendments separately. A failed identity blocks that claim.
