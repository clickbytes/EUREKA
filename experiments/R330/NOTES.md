# R330 · Light in a box: notes

**Summary.** In an isolated box the light has zero trace and the stressed walls carry ∫(-T)d³x = M_walls + E_light; for a vibrating box this holds as an average over a period. The light clock ticks by c but takes its length, and so its constant, from matter. The trace integral equals a mass times proper time, and that mass is not fixed by the count, so this is a relation only up to one constant calibrated for each clock. A finite spreading light packet has zero trace and meets R327's definition of a clock (W1), so readings M and U fail here as frozen; the light ring is a second case, with gravity, and only for bounded clocks in flat space without self-gravity does the claim hold, as a narrowed form. These are one author's results and need review; no novelty is claimed.

Units c = 1 unless written, signature (-+++), T = trace of the stress tensor. STO read at commit 27f8d86. "Matter" is M-trace with the vacuum term set apart (R327 F01).

## F01 · Budget

**Premises.** Flat space, no self-gravity (B-flat). The whole system is isolated: ∂_m T^mn = 0 and no flux at infinity (B-iso). The light is Maxwell's field or any gas with T = 0 (B-rad). Rest frame: total momentum zero. M is the total energy there.

**Identity (standard, from conservation; proved by two integrations by parts).** With I = ∫T^00 |x|² d³x,

  ∫ΣT_ii d³x = ½ I″,  so  ∫(-T) d³x = M - ½ I″.

**Static box.** I″ = 0, so ∫(-T)d³x = M = M_walls + E_light. The light's share of ∫(-T) is zero. So ∫T_ii over the walls is -E_light: the walls are in tension. Here M_walls includes the elastic energy of the loaded walls.

- Sphere: p = E_light/3V, wall tension pR/2 (Laplace), ∫ΣT_ii over the shell = -pR·4πR² = -E_light (check 1).
- The walls' trace integral counts the light's energy. The light itself counts nothing (STO P3, E6c).

**Vibrating or breathing box.** The instantaneous ∫(-T)d³x is not M. Over any full period the average of I″ is zero, so

  ∫_period dt ∫(-T)d³x = M · period.

Over any time t: |∫(-T)d⁴x - M t| ≤ max |dI/dt|. The error stays bounded while M t grows. So the statement is true on average and within a stated error.

**Explicit model (check 2).** Two walls, or one wall and one light pulse (mass zero), joined by a string of constant tension k (energy k·D, stress -kD). Exactly: M - ∫(-T)d³x = d/dt (x1 p1 + x2 p2). This is the virial identity with no approximation. Negative control: leave out the string's stress and the identity fails.

**Box moving uniformly.** ∫(-T)d⁴x is a scalar. For a box static inside, the space integral at fixed laboratory time is M/γ, so the integral over laboratory time t is M t/γ = Mτ. For a vibrating box this holds on average.

**Where it needs more.** A periodic box without walls is stationary but not isolated: its trace integral is zero (STO E6c). With self-gravity, ∫(-T)N dV = M - 6∫pN dV (STO E10). A box that radiates is not isolated.

## F02 · Light clock

Count: N = number of round trips. In the rest frame, flat space, ideal mirrors in vacuum: N = cτ/(2L). So k = c/(2L). By R327's definition this is a clock only while L is constant.

**What fixes L.**

- *Solid rod.* L = n η a_B, with n atoms, a_B = ħ/(m_e c α) and η a pure number set by the material (standard atomic physics, source not opened; η depends weakly on nuclear masses). So the period is 2nη · ħ/(m_e c² α). The unit is the electron's Compton time divided by α. c supplies the ticks, matter supplies the length.
- *Walls under load.* Take a shell with surface energy σ holding light whose energy is A/R (fixed photon number, slow change). M(R) = 4πσR² + A/R has its minimum at R³ = A/8πσ (check 4). With σ = 0, or walls whose energy also goes as 1/R, there is no preferred R: M = C/R has no stationary point for C ≠ 0. So wall mechanics needs a dimensionful constant in the walls. This is the scale-breaking again.
- *Casimir-type self-support.* It would give energy proportional to ħc/R, again with no preferred R (from memory).

**Motion (premise F-LI: matter's laws are Lorentz invariant, so a rod contracts).** Longitudinal arm: (L/γ)/(c-v) + (L/γ)/(c+v) = γ 2L/c (check 3). The count equals proper time. Without the rod's contraction it would not. The contraction is a property of the matter holding the mirrors.

**Acceleration and static gravity.** In Rindler coordinates, counted at the lower mirror at proper height L: round trip = (2c/a) ln(1 + aL/c²) = (2L/c)(1 - aL/2c² + ...). So the box defines proper time only up to aL/c²: k depends on which point of the box the time is taken at. Identical boxes at different heights have the same k at their own lower mirrors. The rod also sags: strain about aL/c_s², with c_s the sound speed (estimate). For a box at rest under fixed a this is a fixed offset; it matters when k is compared between different a. The strain is larger by (c/c_s)². Tidal curvature gives further terms of order R_abcd L². So the count equals proper time at the counting mirror within a stated error, smaller for a shorter and stiffer arm. The same is not true of an arbitrary violent motion.

## F03 · No walls

| Candidate | Trace of fields | Scale comes from | Ticks? | State |
|---|---|---|---|---|
| flat space, finite, no gravity | 0 | initial data | monotone count only, no periodic ticks | R327 W1 |
| closed static S³ with radiation | radiation 0; vacuum term -4ρ_v ≠ 0 | Λ | few orbits or e-folds, but arbitrarily many wave periods for short waves; limited by instability or damping | known (Einstein static); exact below |
| light ring of a black hole | 0 everywhere | M (integration constant) | few orbits or e-folds, but arbitrarily many wave periods for short waves; limited by instability or damping | standard geometry |
| Einstein-Yang-Mills solitons | 0 everywhere | √G / g | static; unstable | existence known; clock use is conjecture |
| pure Yang-Mills solitons, no gravity | 0 | none | no | virial theorem |
| quantum glueball | ≠ 0 (trace anomaly) | dimensional transmutation | yes | matter, not a counterexample |

**Closed space.** A static universe with radiation exists if Λ = κρ, with R² = 3/2Λ. The lowest Maxwell mode has ω = 2c/R (from memory). It is unstable: δ̈ = (4Λ/3)δ (check 5). For the lowest mode one e-fold lasts 1/(π√2) ≈ 0.23 of a light period, and with initial error δ0 and tolerance ε the count is about 0.23 ln(ε/δ0). Mode n (ω = nc/R) holds n/(2√2 π) periods per e-fold, which grows without limit with n (check 8). There is also no redshift factor between static observers. It has no matter in the M-trace sense, but it rests on the vacuum term, which R327 sets apart and which is not zero trace. Without Λ a radiation universe is not static, and light then counts conformal time, not τ.

**Light ring.** Schwarzschild r = 3M, test light, G = c = 1. One orbit lasts 6√3 πM of static time. A static worldline at any r0 > 2M counts N = τ/(N(r0)·6√3 πM), so k is constant. The worldline is defined by the geometry, but reading the count needs a detector. The orbit is unstable with λ·period = 2π (check 6): the count is about ln(ε/δ0)/2π. For ε/δ0 = 10⁶ that is about two orbits, for a ray used as an orbit counter. A short wave is different: in the eikonal limit (from memory) ω ≈ [(l + ½) - i(n + ½)]/(3√3 M), so for n = 0 it makes (l + ½)/π cycles per amplitude e-fold (check 8). This is a damped oscillator of large Q and needs no exponential fine tuning. The light ring counts Killing time; it counts a static observer's proper time only after that worldline and N(r0) are given from outside. Trace is zero everywhere. Λ = 0, so no vacuum term. The system has finite mass. The same hole's ringing is box B1, so this is not independent evidence against the claim.

**Spreading packet (R327 W1).** A finite Maxwell field in flat space, T = 0 everywhere, has I = E(t - t0)² + I_min. So N = (I/I_min - 1)^(1/2) = (t - t0)/L after t0, with L² = I_min/E. This meets R327's definition of a clock, which asks for neither a bounded nor a periodic system. Limits: the flat metric is given; reading N needs the whole field; L comes from initial data.

**Fields as their own mirror.**

- Without gravity: any traceless field with finite energy E ≠ 0 has I = E t² + bt + c, so it cannot be periodic. This includes nonlinear Yang-Mills. It matches the known "no classical glueballs" results (Coleman 1977; Deser 1976; from memory, not opened).
- A small remark: non-periodicity needs only E ≠ 0 and the fall-off premise, not ρ ≥ 0. With ρ ≥ 0, E = 0 means vacuum.
- With gravity the virial argument ends. Bartnik and McKinnon (1988) found regular static particle-like Einstein-Yang-Mills solutions; the abstract page of the Volkov-Gal'tsov review was opened and confirms the subject, the details here are from memory. T = 0, the size is set by √G/g, and they are unstable. STO E10 then reads 0 = M - 6∫pN dV: the mass is carried by pressure and the trace integral is zero although M ≠ 0. Such an object could serve as a length reference. Whether it holds a periodic process that counts τ (a perturbation mode or a trapped wave) is a **conjecture**; no mode was computed. This is the sharpest open case.
- Gravitational-electromagnetic geons are similar: long-lived at best, and not established here (from memory).

**Quantum case.** Pure Yang-Mills has T = (β/2g)F² ≠ 0 and is expected to have massive glueballs (mass gap unproved; from memory). That supports reading M. Conversely, if scale symmetry is unbroken, dilatations map P² to e^{2λ}P², so the spectrum of P² is only zero or continuous: there is no isolated massive particle to serve as a Compton clock (standard argument, premise: the vacuum is scale invariant). It does not exclude clocks built from states whose unit is set by the initial state.

## F04 · The same number twice

What is true: for an isolated system at rest, on average, ∫(-T)d⁴x = Mτ (F01), and a clock in it has N = kτ. So N = (k/M) ∫(-T)d⁴x.

- M and k are independent in general (in the σ-shell M = 12πσR², so this needs σ to differ). Two shells with equal M and different L tick at different rates. Equal L and different M tick alike (check 7). So the trace integral does not produce the count and does not predict it.
- Any conserved rest-frame quantity times τ grows the same way: energy, or baryon number for dust. STO E6 is von Laue's theorem, which is why the trace integral has this value.
- What -T adds: it is a scalar, needs no chosen velocity field, and vanishes for light. So it tells which part of the system has a rest frame to contribute. That is a criterion for matter. It is not a second measurement of time.
- A relation of physics appears only where the clock frequency is fixed by the same mass: the Compton phase Mτ/ħ (STO E3, an identity).

The identity also holds for a box in which nothing ticks. Its time variable is the rest-frame t, which is already given. It does not produce or test a duration.

So in B3 the phrase "the count equals the trace integral" means: proportional, with one constant per clock, calibrated.

## F05 · Verdict

**Who is the clock?** Neither alone. The light gives the ticks; the walls, loaded by the light, give the length (in the shell R³ = A/8πσ). The walls and the loaded tension carry the whole trace integral, including a share equal to the light's energy.

**Walled box, flat space.** Survives **with named conditions**: isolated; no self-gravity; L constant within tolerance; average over a period if vibrating; proportionality with a calibrated constant. In R327's table this is "narrowed". No bounded or periodic flat-space counterexample exists under W1's premises. A monotone one does: the spreading packet of R327 W1.

**Without walls.** The frozen "failed" line reads: a finite system with zero trace everywhere is a clock. The spreading packet meets it in flat space, without gravity, instability or tuning. Further cases:

- The black-hole light ring (gravity; limited by instability or damping; its ringing is box B1, so not independent).
- The radiation in the static S³. It is matter-free under R327, which sets the vacuum term apart, so it is a second counterexample to M if unstable clocks count. It needs a compact space and Λ.

| Reading | B3 result |
|---|---|
| D | already fails (R327 W4); nothing new here |
| M | **fails** as frozen (spreading packet) |
| U | **fails** as frozen: the packet's L can be a unit reference (R327 U) |

**Box B3: failed for M and U on R327's definition as written.** If a clock must be bounded, the box is **narrowed**. That is added after seeing the case and spends the single retry of R327 F04. Gravity and compact space then stay as open escapes. A second reviewer should decide whether a monotone count, read from the whole field against a given flat metric, is a clock, before any conclusion about STO.

**Candidate sentence: withdrawn.** The first run proposed "every finite isolated clock contains something with T ≠ 0". R327 W1 refutes it. The only form left is: "In flat space without self-gravity, every finite isolated **bounded** clock contains something with T ≠ 0, and its time-averaged ∫(-T)d³x equals its mass." It is recorded as the narrowed form for gate K1, not as a claim that survived B3 as frozen.

**Weakest steps.** (1) Whether a monotone count read from the whole field is a clock. (2) The soliton row is partly conjecture and from memory. (3) Contraction of the rod is assumed, not derived. (4) The quantum statements are not proofs.
