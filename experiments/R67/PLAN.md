# R67 · Endpoint, peak energy and sensor constraints

Frozen 2026-12-21 following the R66 analytic and numerical controls.
Baseline plan d168db3536f5036f6099a50ca787bf683bbb1257.
R66's P019 registry will assign F01–F05 to the corresponding results.
All proposed relations are development targets. No empirical data.

```mermaid
flowchart TD
    A["R66/T01 proper acceleration"] --> T1["T01 · unequal endpoint distance range"]
    B["R66/T02 reachability"] --> T1
    T1 --> T2["T02 · constrained maximum clock"]
    C["R66/T03 maximum clock"] --> T2
    D["R66/T04 minimum clock"] --> T3["T03 · peak kinetic energy interval"]
    C --> T3
    E["P001/F02 dispersion"] --> T3
    F["R66/T05 gradient cone"] --> T4["T04 · one-sensor pressure interval"]
    F --> T5["T05 · two-dimensional plate peak"]
    G["P016/F01 reconstruction"] --> T4
```

| Target | Hypothesis or question | Completion |
|---|---|---|
| T01 | Nonzero prescribed endpoint w0,w1 restrict the profile between pointwise lower and upper Lipschitz envelopes | Exact feasible D range including endpoint compatibility; equality and counterexample to ignoring endpoints. |
| T02 | Clipping a constant speed between the two envelopes maximizes proper time at fixed D | Global proof or obstruction; threshold existence and equality. |
| T03 | Rest-to-rest peak w is sharply constrained by the distance and duration; monotone relativistic kinetic energy maps that interval into a peak energy interval | Explicit endpoints, witnesses, dimensions and low-speed limit; distinguish peak kinetic energy from cumulative work. |
| T04 | Given an exact point pressure sensor plus total force and gradient cap, additive cone envelopes give an exact feasibility test for each proposed peak | Sharp feasible peak set, its extrema and attainable range or precise obstruction. |
| T05 | Nonnegative pressure on a rectangle, global Euclidean Lipschitz constraint and free boundary: forced cone integral minimized at a corner | Establish corner minimum, sharp inverse peak bound and at least one tractable regime, including the small-support limit. |

T01–T02 use w>=0, cap C>0 or infinity, |w'|<=a, finite T>0, fixed
0<=w0,w1<=C, flat forward rectilinear ideal-clock model. T03 uses
R66 rest endpoints and constant inertial mass m>0 with standard
relativistic dispersion, free support to supply force, SI.
T04 uses T05 strip assumptions from R66 with one point value q>=0
at x0 in [0,L]. Exact F, gradient G>=0, free boundary. T05 changes
to a two-dimensional L by b rectangle, no width-uniform assumption,
Euclidean distance, isotropic gradient bound G>=0, total force as
area integral. No additional boundary conditions.

Budget one analytic proof or explicit obstruction per target,
one independent check using symbolic identities or 50-digit quadrature
and normalized absolute error 1e-8, include invalid inputs and
degenerate limits. Document adaptations separately. Literature screen
with target-specific queries and source passages; novelty unresolved
unless demonstrated. Three Luna high agents execute in separate
evidence files. Coordinator verifies and integrates all five. Stop
each at proof, counterexample or precise obstruction.
