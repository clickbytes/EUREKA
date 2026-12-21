# R91 · Internal transition phase of a moving carrier

Five-target continuation of R90 diagonal/noncommuting clock records and P024 finite-transfer rates. Candidate P044. Pinned SEED dispersion control, time-matters D1-065 and native walk dispersion D1-043/060/069/084, STO E3/E6 and Objectivity mass response at docs/pins.json. Read actual source formulas; do not identify free energy as an emission model. Use SI momentum p, energies U0,x,d,M,H in joules, c speed, hbar angular phase unit; lattice variables k,theta,omega dimensionless with unit site/step conventions. Common share b in [0,1], M=U0+(1-b)x>0, H=b x+sqrt((pc)^2+M²). Positive finite gap d with positive endpoint masses. Classical plane-wave phase and ideal quantum diagonal momentum wavepacket controls. No empirical clocks. Frozen five-target development plan; exact symbolic and 50-digit quadrature error tolerance 1e-8, report convergence and domain; time budget 12 minutes of ongoing session. Three Luna High branches, independent coordinator checks.

~~~mermaid
flowchart TD
  A["P024 F03 finite energy response"] --> T1["T01 finite secant and velocity mismatch"]
  B["R90 phase / STO E3"] --> T2["T02 comoving phase and momentum transfer"]
  T1 --> T2
  T1 --> T3["T03 packet visibility and motional entanglement"]
  C["time-matters lattice / P026"] --> T4["T04 fixed-speed lattice phase integral"]
  T2 --> T5["T05 phase calibration and lattice-vs-continuum"]
  T3 --> T5
  T4 --> T5
~~~

| Target | Procedure and controls |
|---|---|
| T01 | At fixed p derive exact finite gap Delta H/d for endpoints x,x+d; compare derivative b+(1-b) M/E and midpoint expansion through second order in d. Prove endpoint bounds and group velocity difference signs. Include b=0, b=1, p=0, high p, d→0. Explain separate branch velocities and no common classical trajectory premise. Compare P024/F03 and native D1-065. |
| T02 | At matched nonzero speed v use momenta p_i=gamma M_i v/c² and plane phase H_i t−p_i x_path along x_path=v t. Derive phase rate difference divided by d, compare coordinate energy difference at fixed speed and fixed momentum secant. Check b=0 proper-time ratio, b=1 and rest, phase cycles conversion. State preparation needs momentum exchange and external reference; no energy-transfer law from phase alone. |
| T03 | For coherent two internal states sharing a Gaussian momentum distribution with mean p0 and standard deviation sigma_p, reduced coherence factor C(t)=integral prob(p) exp(−i DeltaH(p)t/hbar) dp. Derive linearized gap visibility exp[−(sigma_p Delta v t/hbar)^2/2], controlled Taylor remainder using bounded second derivative on truncated interval and Gaussian tails. Use dimensionless c=hbar=1 for numerical controls, m-like energies 3 and 4, p0=2, sigma=.01,.1, t=1,10. Independent 50 digit integral and quantitative approximation bound. b=1 or p0=0 limiting slope; p0=0 quadratic phase can still dephase. Keep source position measurement and ideal internal partial trace separate. |
| T04 | Native walk omega=arccos(cos k cos theta), positive branch 0<theta<pi/2, |k|<pi/2. For fixed |v|<cos theta, solve k(theta,v) from group velocity exactly; derive d/dtheta[omega−v k]=partial_theta omega=D and express D² from P026/F03. Finite matched-speed gap phase secant is average of D across theta interval, compare continuum invariant factor sqrt(1−v²). Check rest, theta→0, velocity at allowed endpoint, finite gaps and independent quadrature; no identification of physical momentum absent calibration. |
| T05 | Use phases at rest and two matched speeds to compare continuum share model b+(1-b)/gamma and native lattice finite-gap rate. With known gap and branch calibration derive share inverse and residual if continuum rate fit to lattice generated synthetic record. Explicit rest degeneracy, b=1, finite phase wrapping, group speed domain and finite-noise interval. Combine P026's lattice speed calibration with R90's operational phase readout; specify measurement class and distinguish visible contrast from source dispersion evidence. |

Three Luna High agents: T01/T02, T03, T04; coordinator T05 and independent phase/visibility cross-check. Record source hashes, plan SHA, environment, commands, full outputs, corrected failures. Publish working paper and atlas only on passing controls. Next graph selected based on coherent wavepacket difference, lattice finite-gap correction or calibration alias. No source modification, no empirical claim.
