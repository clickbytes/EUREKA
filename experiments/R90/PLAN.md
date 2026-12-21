# R90 · Clock phase from a transition Hamiltonian

Five-target continuation of R89/T03/T05 and time-matters phase conventions. Candidate P043. Develop explicitly specified two-level quantum clocks in externally prescribed fields. Compare common mass scale, transition energy, proper time and operational readout. Use natural units only where declared; retain h and hbar conversion whenever reporting full cycles. Hilbert space C², Pauli matrices standard, positive gap Delta>0, smooth real time-dependent coefficients, ideal unitary evolution, known readout settings. Use pinned time-matters D1-065/D3-001/D3-008, STO E3/E6 and SEED norm context, Objectivity S1–S3, P001 offset and P033 phase conversion at docs/pins.json. Read source equations in place. External literature only for context, log actual extent. No empirical approximation asserted. One-hour session continues; budget 10 minutes for first derivations, exact symbolic and numerical independent matrix evolution checks at 50 digits and tolerance 1e-8 (absolute and normalized), preserve failures. One proof/counterexample/obstruction each.

~~~mermaid
flowchart TD
  A["R89 two-level gap slope / P001 offsets"] --> T1["T01 common mass and gap derivative"]
  B["STO E3 and P033 angular vs full cycle"] --> T2["T02 exact diagonal clock phase"]
  T1 --> T2
  C["time-matters accumulated phase"] --> T3["T03 noncommuting equal-gap witness"]
  T2 --> T3
  D["D3-001/D3-008 local ratios"] --> T4["T04 finite trajectory calibration"]
  T2 --> T4
  T3 --> T5["T05 readout ambiguity and additional sensor"]
  T4 --> T5
~~~

| Target | Procedure and controls |
|---|---|
| T01 | For H(psi)=M0 exp(s psi/psi_ref) I + Delta0 exp(K psi/psi_ref) sigma_z/2, derive eigenenergy and gap sensitivities at psi=0. Check same mean energy and reference gap with different K, state-specific mass derivative, mixture weights, energy offset and identity unitary phase. Compare universal A scaling and P001 energy zero. Verify units and distinction of observable global phase, relative phase and physical energy transfer. |
| T02 | Diagonal commuting H(t)=Ebar(t)I+Delta(t)sigma_z/2. Solve exact time evolution and Ramsey probability for preparation/readout in x or y basis, use integrals over proper time versus coordinate time with prescribed lapse and trajectory. Compare STO E3 angular phase with full cycles; demonstrate equal time-weighted integral yields same diagonal readout, modulo phase wrapping. Controls rest, constant gap, common energy shift, zero gap limit, phase sign convention. |
| T03 | For H(t)=Delta/2 [cos(omega t)sigma_z+sin(omega t)sigma_x] with constant Delta>0 and omega>0, derive exact rotating-frame propagator; compare a fixed-axis Hamiltonian with same instantaneous eigenvalues over a full rotation T=2pi/omega. Construct explicit distinct operational occupation or Ramsey readout, check omega→0 limit of nonadiabatic transition probability and fast-drive limit, compare directly integrated Schrödinger ODE at selected dimensionless Delta/(hbar omega) values. Preserve global spinor sign and phases. No claim universal physical clock model. |
| T04 | Compare two diagonal clocks with prescribed local gaps Delta_i=A(psi)Delta_i0 under common universal factor and lapse N. Derive local frequency ratio versus accumulated phase ratio for different histories; explicit equal endpoint/coordinate duration but different weighted lapse or A records. Add conditional distinct response exponents and show confounding between field history and sensitivity; compare D3-008 prediction of zero differential exponents. Include simultaneous local comparison and co-moving equal-history control. |
| T05 | Operational Ramsey record (cos Phi,sin Phi) has modulo-2pi ambiguity even if phase integral unique. Show two calibrated frequencies with irrational ratio injective on real duration under ideal noiseless readout, but unbounded duration has arbitrarily close records (Dirichlet or constructive rational approximants). For finite duration bound and bounded measurement error derive a finite alias test, exact obstruction and local stability on a declared interval. Include rational ratio degeneracy, one quadrature reflection, and small numerical example. No claim minimality outside specified measurement class. |

Three Luna High agents with disjoint T01/T02, T03, T04/T05; coordinator independently checks rotating frame, phase/cycle and rank, reviews any false inference. Record source hashes, plan SHA, environment, commands, full outputs, errors, PDF/PNG/SVG and registry check. Choose next graph from noncommuting clock witness or operational alias obstruction. Keep hypotheses conditional and prior results visible.
