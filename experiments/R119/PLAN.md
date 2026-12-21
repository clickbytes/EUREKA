# R119 · Which finite clock measurements calibrate a share?

Coordinator protocol, 2026-12-21. P072. Baseline a5e826b and docs/pins.json. Record freeze SHA and any later dependencies in RUN-001.md. All supplied examples and hypotheses are development controls. No blind evaluation or priority assessment.

P046/F05, P056, R114 plan and time-matters. On a calibrated finite speed grid 0=β0<…<βn<1 measure normalized rates R_i and normalized momenta z_i, z0=0. R(0)=1, R′=−k z, unknown constant k in (0,1], continuous strictly increasing z. Distinguish exact readings from independent bounded rate errors with exact momenta. No prescribed dispersion or exact derivative sample. Dimensionless, one body at fixed state in one frame.

~~~mermaid
flowchart TD
 A[Observed record]
 A --> B[1 Test adjacent secants]
 B --> C[2 Construct an admissible interpolant]
 C --> D[3 Project noisy rate boxes onto shares]
 D --> E[4 Design one extra calibrated sample]
 E --> F[5 Diagnose false certainty]
~~~

Establish sharp feasibility including open endpoints, shared interior readings and empty intersections. Test exact and noisy records with at least two cells, redundant and inconsistent samples, rest, and a control where independent cell tests mislead. Quantify a next-sample decision under an explicit finite design class and declared loss. Check against direct constructed profiles or independent elimination.

Use .venv/bin/python experiments/R119/check.py. Exact algebra or absolute error ≤1e-10 on stated finite controls. Budget eight minutes of worker time. Stop at proof or explicit obstruction, executable controls and a working paper. Record failed controls and amendments separately. A failed identity blocks that claim.
