# What can a detector recover? · 21 December 2026

Ten working papers, R101–R110, each with five formula targets. All results are conditional mathematical deductions. [Evidence register](EVIDENCE.md) · [Literature scope](../docs/LITERATURE-2026-12-21-03.md)

**A third of the radiation can move across a hemisphere boundary while the entire ideal pressure scan changes arbitrarily little.** Both distributions have zero flux and normalized axial stress 1/3. With any positive uniform error, the worst-case absolute error in hemisphere fraction is at least 1/6. [P054](../papers/P054/paper.pdf)

Three ways to improve the question follow.

- Measure a smooth acceptance. Weighted centroids give second-order quadrature bias under the specified partition model. [P058](../papers/P058/paper.pdf)
- Measure the distance between angular distributions. With equal moments and full scan discrepancy δ the one-dimensional transport distance satisfies W₁ ≤ 6δ^(1/3). Repeated four-atom pairs prove the exponent optimal. Calibration errors enlarge the bound. [P059](../papers/P059/paper.pdf) · [P060](../papers/P060/paper.pdf)
- Establish an independent angular density cap L. Three speeds −h, 0, h give absolute hemisphere error at most Lh/3 + ε/h². For L=1 and normalized force error ε=10⁻⁶, h≈0.01817 gives a certified error below 0.00909. The exponent 1/3 is optimal for fixed L>1/2. [P063](../papers/P063/paper.pdf)

**Clock records also depend on what was measured.** The proper-time interval collapses at the two feasible moment boundaries. Close to light speed the uniform continuity exponent in speed-law transport distance is 1/2. Finite slope observations leave different convex dispersion laws possible. [P055](../papers/P055/paper.pdf) · [P062](../papers/P062/paper.pdf) · [P056](../papers/P056/paper.pdf)

For the three-photon example, order 312 minimizes proper time and 321 minimizes stipulated mass action, with identical final four-momentum. The equal-velocity energy gap needs the spatial phase correction ΔE−vΔp. A measured transition requires an explicit coupling and reference. [P057](../papers/P057/paper.pdf) · [P061](../papers/P061/paper.pdf)

## Next five questions

~~~mermaid
flowchart TD
 A[P057 fixed list] --> B[Optimize subsets]
 A --> C[Derive adjacent swap test]
 B --> D[Check greedy ordering]
 C --> D
 B --> E[Constrain partial order]
 D --> F[Identify an order sensor]
 E --> F
~~~

[R111](../experiments/R111/PLAN.md) and [R112](../experiments/R112/PLAN.md) are proposed. Scientific priority remains open.
