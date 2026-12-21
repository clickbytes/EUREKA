# A08 · R134 · Can a spectrum distinguish a clock change from population mixing?

21 Dec 2026 UTC. Candidate P087. Known development inputs P022/F04, P051, R129, time-matters D1-068 and newly available ASAP README and selected line-flux context at docs/pins.json. One observed aperture. Independently stipulated optically thin additive signals, positive reference tracer flux and normalized process readout, dimensionless ratios. Separate an actual line diagnostic from a hypothetical coupling to process time.

~~~mermaid
flowchart LR
 A[1 Normalize additive fluxes] --> B[2 Remove total intensity]
 B --> C[3 Compare varying population fractions and common rates]
 C --> D[4 Give indistinguishable populations]
 D --> E[5 Derive an independent tracer condition]
~~~

For a finite two-population mixture with known endpoint responses and an unknown common process factor, test exact inversion from one ratio versus a second independently characterized tracer. Require explicit ambiguity, positivity and boundary checks, equal tracer endpoint, no population, and mismatched reference weights. Do not interpret spectra as direct clock readings, use point estimates as calibrations, run survey code or infer astrophysical time dependence. Exact proof and rational symbolic checks only. Command .venv/bin/python experiments/R134/check.py. Budget ten minutes plus review. Log plan commit, source scope, pins and corrections. Stop with proof or precise obstruction.
