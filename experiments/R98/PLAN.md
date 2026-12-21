# R98 · Spectral information, Doppler selection and photon recoil

Five-target continuation of R96–R97 and MATTER PSS directional/spectral proposal. Candidate P051. Read pinned MATTER docs/physical-sector-separation.md and PHYSICS.md, SIRA N13 and physical-sector-separation, STO E3 and E6c, EUREKA P001/R01 and P033. Classical radiation energy measure over direction cosine mu∈[-1,1] and positive frequency nu, lab energy density E>0, normalized distribution w weighted by energy. Photon energy h nu, momentum h nu/c. Detector moves normally at calibrated beta with ideal instantaneous rest-frame absorption probability a(nu')∈[0,1] (no reflection/reemission in declared model), nu'=gamma(1−beta mu)nu. Spectral and angular measurements refer to fixed detector and lab frames. For recoil use isolated initial rest target and photons, SR exact four-momentum. Source pins docs/pins.json. No empirical claim. Frozen 5 targets, exact/50-digit controls abs/normalized tolerance 1e-8, report domains and failures. Budget 10 minutes of remaining hour.

~~~mermaid
flowchart TD
  A["R97 Lorentz absorber kernel"] --> T1["T01 spectral response transform"]
  B["MATTER PSS spectral/directional information"] --> T2["T02 same stress and photon count / opposite selective force"]
  T1 --> T2
  T2 --> T3["T03 correlation rank and hidden joint spectrum"]
  T1 --> T4["T04 Doppler spectral scan"]
  C["P001/R01 mass-energy transfer"] --> T5["T05 exact recoil and path accounting"]
  T2 --> T5
  T3 --> T5
~~~

| Target | Procedure and controls |
|---|---|
| T01 | Derive frequency-selective moving absorber force per area E gamma²∫ a(gamma(1−beta mu)nu)(mu−beta)|mu−beta|dw. Rest-frame absorbed energy flux transform and photon count flux as separate observables. Check grey a=1 recovers R97, zero a=0, monochromatic opposing beams, threshold endpoints, dimensions h versus hbar. |
| T02 | Construct two equal opposing lab energy beams of two distinct frequencies with frequencies exchanged between directions. Full stress tensor, angular marginal, spectral marginal, total photon count and grey absorber force identical. A frequency-selective absorber at rest has opposite signed force. Verify energy flux and force, high/low threshold choices and exact rational frequency/count example. Distinguish joint correlation from marginals. |
| T03 | General finite angle/frequency grid with fixed energy marginals, derive transportation null space dimension and constraints. Add total photon number (already determined by spectral energy marginal) and grey stress/force (angular marginal). Show an explicit 2x2 checkerboard perturbation preserving those records with distinct selective readings; characterize separable response matrix and cross-difference condition for invariance under all coupling perturbations. Noise bound for selected observable with marginals or one joint sensor; do not claim empirical detector efficiency. |
| T04 | For collinear ± beams, nu' equals nu exp(∓eta) with eta=atanh beta. Ideal step frequency response a=1_(nu'>nu_c), separate direction-resolved energy/force readings normalized by known Doppler factors. Derive cumulative spectral energy as threshold is swept by rapidity, atoms and finite scan limits. Show unsigned or combined channel ambiguities: one measured combination of two spectral tails unless independent separation/prior. Check monoenergetic threshold, shifted frequencies, finite velocity interval and grey limit. |
| T05 | Exact absorption of one photon of lab energy e by initially resting target M: invariant final mass and recoil kinetic energy from four-momentum. Compare small e/(Mc²) expansion, and two photons with same total energy but different order and directions when all absorbed in one isolated process. Show total final four-momentum fixes invariant mass independent of partition/order, while sequential resets/recoil observables differ and require external energy accounting. Compare R01 recoil-free symmetric emission and STO E3 phase/cycle convention. Explicit rational/50-digit controls, no unrestricted emission model. |

Three Luna High branches T01/T02, T03/T04, T05; coordinator exact checks and source comparisons. No source modifications or empirical data. Record plan commit, source hashes and full evidence, corrections and paper/registry. End with next five questions, likely from recoil and spectral information. Publish supported outcomes only.
