# R87 · Matched geometry pressure modulation and field discrimination

Five-target continuation of R86 corrected spherical charge and R85 boundary accounting. Candidate P040. Known development inputs from R86 and source pins docs/pins.json. Read STO E6/E8/E10/TC1–TC2, Objectivity S2/S3, SIRA pressure inversion context and time-matters D3-008 at recorded gitlinks. No source modifications. Natural units c=hbar=1, -+++; linearized weak static gravity in asymptotically flat prescribed coordinates, G>0, scalar mediator mu>=0, real g. Complete static spherical thin shell and uniform isotropic interior in flat leading-order stress balance. Treat gravitational and scalar backreaction on preparation as higher order; require independent calibration for a real configuration. The mediator is a separate conditional model. Five targets, frozen before tests; 10-minute development budget, three Luna High agents, independent coordinator review. Exact symbolic and 50-digit quadrature controls, absolute and normalized tolerance 1e-8. No observational data or novelty claim.

~~~mermaid
flowchart TD
  A["R86 spherical Yukawa charge"] --> T1["T01 fixed radius and energy pressure variation"]
  B["STO E10 Tolman stress"] --> T2["T02 linearized exterior metric"]
  T1 --> T2
  T1 --> T3["T03 sharp contrast and DEC bound"]
  C["STO E8 metric vs scalar optics"] --> T4["T04 differential acceleration and clock ratios"]
  T2 --> T4
  T3 --> T5["T05 modulation reversal, range and gain inverse"]
  T4 --> T5
~~~

| Target | Procedure and controls |
|---|---|
| T01 | Construct matched radius a, interior energy Ei and shell energy Es with constant positive energy densities but two different uniform isotropic pressures p. Shell tension sigma=pa/2, shell energy density eta=Es/(4pi a²). Derive complete trace radial source and Yukawa charge Qmu using ball and shell form factors. Compare p=0, p=epsilon/3, and two nonzero pressures satisfying interior and shell DEC. Show exact mu=0 cancellation and finite-mu difference. Treat pressure as constitutive input and require force balance; existence of an actual material path remains open. |
| T02 | Derive weak linearized Einstein time potential from static conserved T with source T00+sum Tii. Using spherical Green integral and R85 wall stress, compare exterior potential of matched-E, matched-a pressure variants. Cross-check source signs, missing-wall control, and shell contribution to radial potential inside. Use equal total energy, fixed reference time at infinity. Work to first order in G, no full nonlinear metric or self-gravitating equilibrium claim. |
| T03 | Under p>=0, p<=epsilon and eta>=sigma, derive sharp admissible p interval and maximal difference in Qmu at fixed Ei,Es,a. Optimize Ei/Es split at fixed total E and fixed a; show equality and cases with pressure cap. Check small mu a series, large mu a exterior attenuation at r>a (avoid interpreting growing Q alone as growing detector signal), mu=0, Es=0, Ei=0. |
| T04 | Compare weak GR potential U with finite-range scalar local mass and transition couplings from R86 T05. For two matched-E pressure configurations at fixed radius and observation position outside, compute differential massive acceleration and ratio gradient under calibrated s_i and K_i. Conditional optical metric-only readout from STO E8, common-gain clock and force probes. Explicit degeneracies when sensitivities vanish, unknown common scale and unequal species sensitivity. No claim a particular scalar model is empirically realized. |
| T05 | Design reversible two-pressure modulation at fixed radius and energy plus two exterior observation radii. Derive offset-cancelling difference for log clock ratio, Yukawa range inverse and force derivative ratio (which differs from frequency ratio). Solve for identifiable amplitude product; include unknown drift correlated with pressure, pressure mismatch, radius uncertainty and measured E mismatch as nuisance arms. Quantify deterministic noise or interval amplification near zero pressure difference and mu=0. Propose a next graph based on surviving contrast/obstruction; no blind or empirical claim. |

Stop after one proof, counterexample or explicit obstruction per target and the specified controls. Preserve failures and corrections, source hashes and plan SHA. Agent assignments T01/T02, T03, T04/T05; review across branches. Coordinator verifies force balance, form-factor normalization and noise rank. Publish paper, registry, final PDF/PNG/SVG, tests, findings and next graph after checks.
