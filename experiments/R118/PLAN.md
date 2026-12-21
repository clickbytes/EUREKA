# R118 · How much convexity does the rate norm need?

Coordinator protocol, 2026-12-21. P071. Baseline a5e826b and docs/pins.json. Record freeze SHA and any later dependencies in RUN-001.md. All supplied examples and hypotheses are development controls. No blind evaluation or priority assessment.

P001, P022/F03, P046 and pinned SEED dispersion control. Dimensionless z=pc/U≥0, even extension, f(0)=1 and f′(0)=0. Fix k=1−b in (0,1]. Assume an exact squared norm of speed and observed affine response on a connected interval. Compare C² and C¹ convexity, including flat segments and endpoints. No division by curvature on unproved nonzero sets. No inferred microscopic clock law.

~~~mermaid
flowchart TD
 A[Observed record]
 A --> B[1 Reduce norm to a tangent equation]
 B --> C[2 Test constant-slope branches]
 C --> D[3 Classify C1 gluing or exhibit obstruction]
 D --> E[4 Restore smoothness and test uniqueness]
 E --> F[5 Probe approximate norm controls]
~~~

Prove classification or mark its precise limits. Check flat, root, finite tangent join, attempted delayed onset, signed response branches and an asymptotic speed premise. Test whether a small norm residual alone assures global closeness on the half-line. Independent symbolic and direct piecewise substitutions.

Use .venv/bin/python experiments/R118/check.py. Exact algebra or absolute error ≤1e-10 on stated finite controls. Budget eight minutes of worker time. Stop at proof or explicit obstruction, executable controls and a working paper. Record failed controls and amendments separately. A failed identity blocks that claim.
