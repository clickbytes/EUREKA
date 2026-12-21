# R101 · Proposed next graph: energy-momentum histories and clock inference

Status proposed and unexecuted. This continues P052/P053 and revisits P017, P024, STO E3/E6 and time-matters D1-065. Use pinned repositories at docs/pins.json. Freeze a detailed protocol before any new test. The R100 relaxed sharp bounds and order witness motivate testing emission reachability and operational transition models. No empirical conclusion presumed.

~~~mermaid
flowchart TD
  A["P053 F04 relaxed phase bound"] --> T1["T01 reachable under photon emission constraints"]
  B["P052 F04 and P053 F01 order witness"] --> T2["T02 optimize emission-order phase"]
  A --> T3["T03 finite noisy recoil sensors"]
  C["P044 phase and STO E3/E6"] --> T4["T04 mass phase versus transition action"]
  T1 --> T4
  T2 --> T5["T05 full system / target record test"]
  T3 --> T5
  T4 --> T5
~~~

| Target | Question and suggested control |
|---|---|
| T01 | Add causal future null photon increments, nonincreasing target lab energy and timelike mass constraints to the relaxed P053 profile class. Determine whether the sharp bounds stay attainable or need narrower reachable bounds. |
| T02 | Given a finite list of lab photon four-momenta and emission times, optimize permutation of order for proper time and mass phase with timelike admissibility. Test two/three photons exactly; distinguish signed direction, energy and time allocation. |
| T03 | For measured lab energy, momentum and uncertainty at finite times, derive certified interval for integrated E−c²p²/E, using step/monotone emission assumptions or explicit interpolation obstruction. Compare R74 sensor methodology. |
| T04 | Compare two internal transition masses on histories with known velocity and recoil preparation. Determine whether stipulated Compton mass phase and diagonal relative transition phase are distinguishable with one independent clock reference, including phase wrapping and visibility. |
| T05 | Use STO E6 moving-calorimeter boundary identity and energy-momentum conservation to compare whole isolated system phase proxy with target-only history. Identify measurable boundary readouts necessary to test a proposed relation. Compose results through P016 fibre criterion. |

Use three Luna High agents and coordinator as in R100. Each graph must retain actual source conventions, domains, units, explicit proof or obstruction, independent checks and a dated freeze. New material dynamics and clock couplings must be declared. Select subsequent graph based on tested reachability or measurement rank. No result or execution is claimed yet.
