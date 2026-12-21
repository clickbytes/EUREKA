# R126 · Spectral channel calibration

21 Dec 2026, B04 coordinator. Candidate P079. Development inputs 524b1b8 P065/F01–05, R112 and cited pinned sources per docs/pins.json. No observations or priority claim.

~~~mermaid
flowchart TD
 A[1 Two directional readings] --> B[2 Separate channel and common gains]
 B --> C[3 Add a reference line]
 C --> D[4 Project bounded errors]
 D --> E[5 Find sign and discrimination thresholds]
~~~

Stay within P065's specified lab and conditional readout. Use positive frequencies in Hz and dimensionless gains or log ratios. Compare one common gain, unknown independent gains, a stable reference observed in one or both channels, and bounded relative drift. State whether sequential reference shares the same gain. Identify which contrast is actually accessible. Do not import an absolute source clock or identify a calibrated shift with a unique dynamics. Derive a sharp finite error interval or obstruction, find explicit indistinguishable states, and determine a gain tolerance for guaranteed discrimination. Check exchange symmetry, equal gains, zero drift, touching intervals, nonpositive readings and missing channel. Use at least two synthetic controls and a separate numerical or symbolic check with relative error <=1e-10 on stated nonzero values. Budget 15 min plus review. Run .venv/bin/python experiments/R126/check.py. Record plan commit, dates, commands, limitations and failures. Stop with proof or explicit gap and reproducible controls.
