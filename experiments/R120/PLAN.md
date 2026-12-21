# R120 · Can phase resolve order with unknown calibration?

Coordinator protocol, 2026-12-21. P073. Baseline a5e826b and docs/pins.json. Record freeze SHA and any later dependencies in RUN-001.md. All supplied examples and hypotheses are development controls. No blind evaluation or priority assessment.

P016, P057, P044 and protocols R111, R113, R116. Finite known candidates on free-coast slots in a single frame, action in energy times time, or declared dimensionless units with ℏ=1. Compare final momentum, path closure, phase quadratures at one and two calibrated gains, common unknown phase offset and bounded deterministic errors. Conditional coherent measurement only, with declared overlaps and boundary. No recovery of absolute phase or coherence from final momentum alone.

~~~mermaid
flowchart TD
 A[Observed record]
 A --> B[1 Restrict to an admissible candidate set]
 B --> C[2 Quotient the common phase offset]
 C --> D[3 Compute exact record separation]
 D --> E[4 Choose a gain pair under noise]
 E --> F[5 Translate remaining aliases into target risk]
~~~

Derive a sharp pairwise discrimination threshold for independent complex disks, including zero overlap, exact alias and touching sets. Test a physically kinematic candidate pair with closure or state needed recombination controls, compare one and two gains, optimize over a small finite menu and propagate to a real target by minimax intervals. Independent numerical checks by direct phasor rotations or geometry. Separate engineered controls from empirical predictions.

Use .venv/bin/python experiments/R120/check.py. Exact algebra or absolute error ≤1e-10 on stated finite controls. Budget eight minutes of worker time. Stop at proof or explicit obstruction, executable controls and a working paper. Record failed controls and amendments separately. A failed identity blocks that claim.
