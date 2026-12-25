# R394 · Independent rank and calibration review

E-349 · 2026-12-25 UTC. The R369 worker read [the note](NOTES.md) and [the plan](PLAN.md) and ran `.venv/bin/python -B experiments/R394/check.py` at 02:51:00. Passed. At 02:51:07 a separate SymPy test built cycle matrices for lengths one through seven and checked a weighted closure with unequal gaps. Passed.

**Rank.** Subtract two candidate log-rate assignments. Every edge imposes zᵢ=−zⱼ. Alternating signs along a cycle return zᵢ=(−1)^n zᵢ, which kills the common amplitude for odd length n. Each connected bipartite component has one scalar kernel parameter, including a singleton. The independent test used I plus a cyclic permutation matrix, which counts the self-loop twice and repeats a pair for n=2. Odd cases gave determinant 2, even cases rank n−1. For a disconnected graph one needs independent information spanning all unconstrained amplitudes. An anchor can be a signed difference only on an actual edge between distinct vertices. The singleton needs direct calibration or a new informative edge.

**Level control.** With positive rest gaps in ratio 2:3 and short-line factors 5/2,1/2, the long-line response is 13/10. The two products squared are 13/4 and 13/20. Their 2:3 weighted mean is 169/100, yielding the same unique positive response. A zero gap or incompatible state preparation would invalidate this use of the level relation. At rest all calibrated rates are already one by definition. Unrestricted rate counting applies to nonzero-speed comparisons.

**Uncertainty.** For the triangle a common log offset contributes once to every inferred rate because the signed row sums to one. A perturbation confined to one reference line appears in its two incident edges, hence exactly in its own reconstructed rate with opposite sign. Arbitrary box errors can align with the signed row, while an error model with shared systematic calibration can reduce the admissible set. No source establishes that a particular ion supplies the needed triangle.

**Verdict.** Conditional pass for reduced frequency products and explicitly stated extra level structure. No equation correction required.
