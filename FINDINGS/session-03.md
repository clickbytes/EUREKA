# What can a detector recover? · 21 December 2026

Ten working papers, R101–R110, each with five formula targets. All results are conditional mathematical deductions. [Evidence register](EVIDENCE.md) · [Literature scope](../docs/LITERATURE-2026-12-21-03.md)

**A third of the radiation can move across a hemisphere boundary while the entire ideal pressure scan changes arbitrarily little.** Both distributions have zero flux and normalized axial stress 1/3. With any positive uniform error, the worst-case absolute error in hemisphere fraction is at least 1/6. [P054](../papers/P054/paper.pdf)

Three ways to improve the question follow.

- Measure a smooth acceptance. Weighted centroids give second-order quadrature bias under the specified partition model. [P058](../papers/P058/paper.pdf)
- Measure the distance between angular distributions. With equal moments and full scan discrepancy δ the one-dimensional transport distance satisfies W₁ ≤ 6δ^(1/3). Repeated four-atom pairs prove the exponent optimal. Calibration errors enlarge the bound. [P059](../papers/P059/paper.pdf) · [P060](../papers/P060/paper.pdf)
- Establish an independent angular density cap L. Three speeds −h, 0, h give absolute hemisphere error at most Lh/3 + ε/h². For L=1 and normalized force error ε=10⁻⁶, h≈0.01817 gives a certified error below 0.00909. The exponent 1/3 is optimal for fixed L>1/2. [P063](../papers/P063/paper.pdf)

**Clock records also depend on what was measured.** The proper-time interval collapses at the two feasible moment boundaries. Close to light speed the uniform continuity exponent in speed-law transport distance is 1/2. Finite slope observations leave different convex dispersion laws possible. [P055](../papers/P055/paper.pdf) · [P062](../papers/P062/paper.pdf) · [P056](../papers/P056/paper.pdf)

For the three-photon example, order 312 minimizes proper time and 321 minimizes stipulated mass action, with identical final four-momentum. The equal-velocity energy gap needs the spatial phase correction ΔE−vΔp. A measured transition requires an explicit coupling and reference. [P057](../papers/P057/paper.pdf) · [P061](../papers/P061/paper.pdf)

## Study index

Each row links the frozen protocol, execution record and working paper. The paper directory also contains its registry, LaTeX source and final sheet in PNG and SVG. R101 used an [execution amendment](../experiments/R101/AMENDMENT.md) after the initial proposal.

| Evidence | Study | Protocol | Run | Paper |
|---|---|---|---|---|
| E-041 | Angular band instability | [R102](../experiments/R102/PLAN.md) · `51750ea` | [Log](../experiments/R102/RUN-001.md) | [P054](../papers/P054/paper.pdf) |
| E-042 | Moment boundaries | [R103](../experiments/R103/PLAN.md) · `70cf3db` | [Log](../experiments/R103/RUN-001.md) | [P055](../papers/P055/paper.pdf) |
| E-043 | Finite dual reconstruction | [R104](../experiments/R104/PLAN.md) · `70cf3db` | [Log](../experiments/R104/RUN-001.md) | [P056](../papers/P056/paper.pdf) |
| E-044 | Emission order | [R101 plan](../experiments/R101/PLAN.md) · [amendment 9083b28](../experiments/R101/AMENDMENT.md) | [Log](../experiments/R101/RUN-001.md) | [P057](../papers/P057/paper.pdf) |
| E-045 | Smooth sensor allocation | [R105](../experiments/R105/PLAN.md) · `add4f1e` | [Log](../experiments/R105/RUN-001.md) | [P058](../papers/P058/paper.pdf) |
| E-046 | Transport stability | [R106](../experiments/R106/PLAN.md) · `add4f1e` | [Log](../experiments/R106/RUN-001.md) | [P059](../papers/P059/paper.pdf) |
| E-047 | Calibration errors | [R107](../experiments/R107/PLAN.md) · `103ea91` | [Log](../experiments/R107/RUN-001.md) | [P060](../papers/P060/paper.pdf) |
| E-048 | Transition phase | [R108](../experiments/R108/PLAN.md) · `103ea91` | [Log](../experiments/R108/RUN-001.md) | [P061](../papers/P061/paper.pdf) |
| E-049 | Near-light proper time | [R109](../experiments/R109/PLAN.md) · `103ea91` | [Log](../experiments/R109/RUN-001.md) | [P062](../papers/P062/paper.pdf) |
| E-050 | Density-limited recovery | [R110](../experiments/R110/PLAN.md) · `1fb66a2` | [Log](../experiments/R110/RUN-001.md) | [P063](../papers/P063/paper.pdf) |

## Reading the bounds

The scan variable is detector speed divided by light speed. The force per area is normalized by lab energy density and the squared Lorentz factor. The error ε bounds one normalized reading. For two laws compatible with the same readings, the sample discrepancy is at most 2ε. A finite grid also introduces interpolation error.

In P060, let δ bound the full scan discrepancy and η₁, η₂ bound the first and second moment differences. Then W₁ ≤ min(2, 6(δ + η₂ + 4η₁)^(1/3)). In P062, W₁ instead compares time spent at normalized speeds. The normalized proper-time difference is at most √(2W₁). The two W₁ distances describe different distributions.

P057 uses the positive accumulated phase convention. P061 writes the action as S = px − Et. Along x = vt these agree through phase = −ΔS/ℏ. Two events remove a stable phase offset, leaving mass-gap aliases spaced by 2πℏ/(c²Δτ).

## Reproduction and audit

The [complete integrated output](../experiments/R110/integrated.txt) records 59 passing groups through R110, including the gitlink check. The checked scientific tree was b8bec14. Documentation and research scheduling updates are in 3295391. The tested environment used Python 3.12.16, SymPy 1.14.0 and NumPy 2.5.5. Follow the [setup instructions](../README.md#reproduce-the-integrated-checks) from the repository root.

~~~sh
python -u tools/check.py --pins
python experiments/R64/check.py
python experiments/B01/check.py
python experiments/B02/check.py
~~~

R64 rejected all four invalid fixtures. B01 exercised a deliberately malformed worker response, so its successful log includes one failed fixture. B02 verified provenance, comparisons, ranking and frozen packets. All ten plan hashes matched their run logs. The ten PDFs contain 21 pages in total. Each final page contains all five registry IDs, and each paper has a PNG and parseable SVG.

The audit corrected the R105 centroid variance argument, the R106 second-derivative stencil notation and the R110 translated-cell explanation. The R101 log retains the original phase error alongside the corrected control output. The checks exercise selected formulas and provenance. Empirical validation and priority assessment remain open.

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
