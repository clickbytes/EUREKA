# R194 · Independent hand review

2026-12-23 · [Plan](PLAN.md) 80afc4a · [Run record](RUN-001.md). The controls were visible. These conclusions assume memoryless local responses on one proper-time path and ideal unwrapped cycles.

**F01 · Pass with a graph wording correction.** On each bin the substitution v = ns divides the measure by n and multiplies the number of periods by the same factor. This works for every continuous f. For the graph's fixed two and four cycles at amplitude 1/2, eight bins give the same first mean 1+1/π. The second means are 1+1/π and 1−1/π. The original first-bin rule fails here. The corrected run, graph description and display logic pass. The first-bin equality condition cos(4π/K) ∈ {0,1} allows precisely K = 1, 2, 8 among positive integers. Only K = 8 needs a second-bin comparison.

**F02 · Pass.** After partitioning at all window boundaries, doubling a loop inside one cell preserves each integral separately. The [smooth construction](construction.md) retains positivity and permits a positive slope cap by reducing amplitude with free equal endpoints. A reversal alone cannot double the frequency. The counterexample depends on the specified windows.

**F03 · Pass.** Integrating D times the proper-time distance gives the claimed local envelope. Its difference from DΔ/2 is D(t−a)(b−t)/Δ. A positive cone attains the pointwise absolute error and the midpoint bound DΔ/4. Opposite ramps with a sufficiently high common mean attain profile separation DΔ at an edge. These bounds are across positive means without additional endpoint restrictions. A zero cap forces constancy and an empty bin has no mean.

**F04 · Pass.** The paired graph in seconds is continuous and its secants converge to x by continuity, one-sided at endpoints. The same constant gain cancels from the derivative. Known duration restores the scale from the terminal A value, while relative gain uncertainty changes the slope. Without labels or A, both B/T = s and B/T = s+(s−s²)/2 have range [0,1] with different positive derivatives.

**F05 · Pass.** The two sine profiles give 1+d² sin²(2πs) at every event. The separate [reciprocal control](sources.md) also agrees pointwise on opposite branches. Injectivity or branch information is needed for general recovery. Proper-time reconstruction leaves any external coordinate-time map unspecified.

Exact replay `.venv/bin/python -B experiments/R194/check.py` passed. The graph description exception is a separate hand check.
