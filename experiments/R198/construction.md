# R198/F03 · Alternating cycles and a constructive fit

Use the [frozen model](PLAN.md). Let $y_{ij}$ be the natural log of a positive observed count in cycles, divided first by one cycle. The null permits any positive product of row and window factors. Write $r_i$ for the log row factor and $s_j$ for the **negative** log window factor in a fixed normalization. The required inequalities are

$$
y_{ij}-\varepsilon\le r_i-s_j\le y_{ij}+\varepsilon.
$$

The row factors absorb unknown but time-independent channel calibration. They must be free here. Known relative row responses impose further restrictions.

## Necessary and sufficient threshold

For distinct rows $i_1,\ldots,i_k$ and distinct columns $j_1,\ldots,j_k$ with $k\ge2$, put $i_{k+1}=i_1$. Around this simple cycle the fitted differences telescope. The $2k$ residuals each have magnitude at most $\varepsilon$. Thus every admissible tolerance is at least

$$
\varepsilon_* =
\max\left(\{0\}\cup\left\{
\frac{1}{2k}\left|\sum_{a=1}^k
(y_{i_a j_a}-y_{i_{a+1} j_a})\right|
\right\}_{\rm cycles}\right).
$$

To construct a fit, give each row and column its own vertex. An edge $v\to w$ of length $d$ imposes $p_w\le p_v+d$. Use the following lengths.

| Edge | Length |
|---|---|
| Column $j$ to row $i$ | $y_{ij}+\varepsilon$ |
| Row $i$ to column $j$ | $-y_{ij}+\varepsilon$ |

At $\varepsilon\ge\varepsilon_*$ every simple directed cycle has nonnegative length. Indeed each orientation has length $2k\varepsilon$ plus or minus the displayed sum. The two-edge return on one cell costs $2\varepsilon$. Any repeated-vertex walk that closes splits into such cycles.

Add a source with zero-length edges to every vertex. Choose for each potential the minimum length of a path from the source. These minima exist because deleting a cycle cannot increase length and the graph has finitely many simple paths. Appending a single edge proves all potential inequalities, including tied minima and zero cycles. Read $r_i,s_j$ from these potentials and use row factors $\exp(r_i)$ and window factors $\exp(-s_j)$. A common potential shift merely exchanges normalization. One row or one column admits an exact fit at zero tolerance.

## Why rectangles do not suffice with errors

For the three log rows $(1,-1,0),(0,1,-1),(-1,0,1)$, each distinct row difference has range 3. Thus the largest four-edge test is $3/4$. The diagonal entries sum to 3 while entries $(1,2),(2,3),(3,1)$ sum to $-3$. These form a single six-edge cycle requiring $6/6=1$. At 1 all potentials can be zero. At zero error, by contrast, vanishing rectangles suffice on a complete array since $y_{ij}=y_{i1}+y_{1j}-y_{11}$.
