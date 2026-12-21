# A04 · R130 · Remove both time variables from a network of process clocks

21 December 2026 UTC. Coordinator and worker. Candidate P083. Known controls at b74aa41 P019, P022/F04, P016, P067, P071, pinned SIRA and time-matters via docs/pins.json. No empirical claim.

~~~mermaid
flowchart TD
 A[1 Shared integrated rates] --> B[2 Eliminate trip times]
 B --> C[3 Reconstruct relative shares across trips]
 C --> D[4 Expose remaining affine freedom]
 D --> E[5 Find minimal independent anchors]
~~~

Use C_ij=b_i T_j+(1-b_i) tau_j, readings and times in seconds, 0<=b_i<=1 stable, T_j>=tau_j>0. Allow several complete trips in one lab with neither absolute time supplied. Test exact feasibility, rank after differencing, positive reality constraints and identifiability of share geometry up to transformations, including equal rows, equal times, missing anchors, permutations and infeasibility. Compare one versus two independently calibrated shares or other anchors. Distinguish endpoint restrictions from linear rank. Do not import an external time, known proper time or uncalibrated direction silently. Exact proof and rational/symbolic controls, no fitting or simulation. Command .venv/bin/python experiments/R130/check.py. Budget 12 min plus review. Stop with proof or obstruction. Log plan SHA, failures, sources and limitations.
