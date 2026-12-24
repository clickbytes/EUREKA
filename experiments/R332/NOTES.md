# R332 · Gate K1 and the narrowed claim: notes

**Summary.** Claim Z as frozen fails: constant masses do not suffice if α drifts. One reviewer rules that it fails; the other that it lacks a premise on pure numbers. A single cancelling pair does not fail Z, because the frozen refuter asks for every pair. A corrected wording is an untested candidate for a new roadmap; nothing here is claimed as new.

ħ = c = 1. Einstein frame: G = 1/M² fixed (M is the Planck mass), masses m_i move slowly. x is the slow parameter; a_i = d ln m_i/dx. a_c is the same for the rate of the matter clock. "Ticks" N means period times the clock rate.

## F01 · Gate K1

Filled by the coordinator after the first reviews and the [second review of the gate](review-K1.md).

| Reading of the strong claim | B1 black hole | B2 wave | B3 light in a box | B4 early universe | Result |
|---|---|---|---|---|---|
| **D** no matter, no fact about duration | fails, exact | fails, exact for smooth profiles on the whole space-time | not tested | fails, idealised model | **fails** |
| **M** every clock contains matter | fails, leading-order binary | fails for a packet, linearised; holds for one plane wave | walled box holds with conditions; fails for a spreading packet, if that is a clock | weak failure, depends on the word *clock* | **fails**, mainly through B1 |
| **U** only matter gives a unit | fails, exact in one solution | fails in the Khan-Penrose collision; holds for one plane wave | fails on the same condition as M | weak failure | **fails**; the reference is initial data, not a law |

The plan says "fails in all four hard cases". That is too strong. The plan is frozen and stays as it is; this table replaces the sentence.

**Gate answer: narrowed.** The one narrowed claim Z was then tested in F02 to F05. It fails as frozen, so the roadmap stops.

Duration here means proper time in the frame where Newton's constant is constant. STO's own sentence O2 is weaker than the strong claim and is not refuted.

## F02 · Weak field

**Premises.** Newtonian two-body orbit. Einstein gravity with G fixed. Particle numbers conserved. The field moving the masses is uniform, and changes little in one period. The scalar force is absent or gives a constant factor in G_eff (same α1 α2 at all times), which drops out of d ln N/dx. No radiation loss. α fixed. Ratios between the masses are fixed, except where a_c, a1, a2 are written as different.

**Derivation (proved here; standard mechanics).** H = P²/2M_t(t) + p²/2m_r(t) − G m1 m2/r. P is conserved. Take P = 0 in the frame where the field is uniform, or a1 = a2. Otherwise the mass share w1 moves and adds a force −P dw1/dt to the relative motion. L is then exactly conserved, because the force is central. The radial action J_r is an adiabatic invariant (standard result, source not opened). With J = J_r + L, E = −G²(m1 m2)² m_r/2J², so

**P = 2π J³ M_t / (G² m1³ m2³).**

The eccentricity, e² = 1 − L²/J², stays fixed, so circular and eccentric orbits obey one law. With w_i = m_i/M_t:

**d ln N/dx = a_c − (3 − w1) a1 − (3 − w2) a2.**

**One common factor** (all a = 1, x = ln(m/M)): P ∝ m⁻⁵, N ∝ m⁻⁴. The mean motion counted by atoms, n, obeys **ṅ/n = +4 d ln(m/M)/dt**.

**Jordan form.** In atomic units the masses are fixed and G_J ∝ G m². So Ġ_J/G_J = 2 ẋ, Ṗ/P = −2 Ġ_J/G_J and r ∝ 1/G_J. This agrees with the standard LLR form (Uzan eq. 132, opened) and with R310/F02 (−5a plus the tick exponent). R310 found that one Ġ does not fit radius and period. That is for unequal a; for one common factor it does fit.

**Cancelling pair (counterexample to "only when").** N is constant when a_c = (3 − w1) a1 + (3 − w2) a2. Test body with a1 = a2 = a: a_c = 5a. Example with two-origin masses (STO S2): electron clock a_c = p = d ln v/dx, bodies a = f p + (1 − f) q with q = d ln Λ/dx. Then q = p (1 − 5f)/(5(1 − f)) cancels the drift at one epoch. The share f then moves. A law over a range needs a chosen function Λ(v) with body mass proportional to v^(1/5), for example Λ = (K v^(1/5) − c v)/c' where this is positive. Masses move in Planck units, v/Λ moves too, yet this clock and this orbit agree. It is a chosen model, not a known one. It needs m_e/m_body to move as (m_body/M)⁴. With all mass ratios fixed there is one exponent and no cancelling pair. Matter clocks of another composition still drift against it.

**Not every pair** (uses F03). Take one atom clock, one vacuum hole and one orbit of two bodies with exponent a. Atom and hole agree only if a_c = 0. Atom and orbit agree only if a_c = 5a. So a = 0. All three agree only if both the clock mass and the body mass are constant. The plan's second refutation condition is not met.

**Extra terms.** A scalar that moves the masses also carries a force. Then G_eff = G(1 + 2 α1 α2) in one normalisation (standard result, source not opened). If α1 α2 drifts, it adds its own term to the period. Dipole radiation, proportional to (α1 − α2)², is a loss to be corrected. Neither was derived here.

## F03 · Strong field

**Premises.** Einstein frame. An isolated hole. The masses are moved by a scalar φ that couples to matter and not directly to curvature, normalised so that T_vv = φ̇²/4πG. No accretion other than φ.

**What is held fixed.** The hole has no particle number that fixes its mass. Its horizon area (entropy) stands in. The flux of the drifting scalar into the horizon is dM/dv = A T_vv = 4 G M² φ̇², so Ṁ/M = 4 G M φ̇². This is second order in the drift, and the small time GM multiplies it. So to first order M is constant in Planck units. This needs 4 G M |dx/dt|/β² ≪ 1, with β = dx/dφ the coupling of the matter mass; a very weak coupling with a fast field would break it. The same holds for the area, and likewise the area (flux estimate; the adiabatic invariance of area is known from Bekenstein, source not opened). For a rotating hole, A and the spin J fixed give M fixed.

**Ringing.** Period = k G M with k a pure number (16.8 for the l = 2 Schwarzschild mode, R328). So **d ln N/dx = a_c**. For an electron clock and one common factor, the hole drifts as +1. The material orbit drifts as −4.

**Binary of two holes:** P ∝ J³ M_t/(G² M1³ M2³), again d ln N/dx = a_c.

**Hole and star** (total momentum zero assumed, see F02; a_hole = 0, so the shares move): d ln N/dx = a_c − (3 − w_s) a_s, w_s the star's mass share. For one common factor this is w_s − 2, between −2 and −1. It is never zero.

**Result.** All these drift against atoms when the masses move. They also drift against each other. "A clock made of gravity" in the plan's sense (G and a gravitating mass) is not one time. Only clocks whose gravitating mass holds no matter count the vacuum gravity time.

**Limit.** Time dependence can give a hole a small scalar charge (first order in φ̇; recalled, source not opened). It was not included.

## F04 · New case: neutron star spin

**Premises.** N baryons fixed. J fixed (no magnetic, wave or accretion torque). Slow rotation. All nuclear scales (nucleon and pion masses, ranges) follow one mass m, couplings fixed, so the equation of state is m⁴ p(n/m³). Heating from shifting equilibrium does not change N or J.

**Exact scaling (proved here by dimensions of the structure equations).** Length M/m², mass M³/m², N in units (M/m)³. So I = (M⁵/m⁶) i(z), z = N (m/M)³ = (N^(2/3) m²/M²)^(3/2). Spin period P = 2π I/J. With η = d ln i/d ln z:

**d ln(period in ticks)/dx = a_c − 6a + 3aη.** For a_c = a it is a(3η − 5).

| Body | η | drift per a |
|---|---|---|
| gravity negligible, constant density | 5/3 | 0: a matter clock |
| radius independent of N (middle of the range, rough) | 1 | −2 |
| Newtonian star of nonrelativistic degenerate neutrons | 1/3 | −4: like the material orbit |

The three rows are limiting examples, not bounds: η need not lie between 1/3 and 5/3 for every equation of state. So a neutron star is neither kind. Its drift depends on N through the equation of state. Check against an opened source: at fixed particle masses the same scaling gives 2 d ln I/d ln G = −5 + 3η, which is Goldman's relation as quoted by Uzan (section 4.2).

**Does Z survive?** For a_c = a and fixed couplings and mass ratios, the star agrees with atoms if the masses are constant. With moving masses it drifts unless η = 5/3. Whether a relativistic star reaches η = 5/3 at some special N was **not** checked (conjecture: open). Even then z moves with m, so the agreement would hold at one epoch, not by law, unless η = 5/3 on a range. If the nuclear scale and the clock mass move differently, the cancellation of F02 is available again.

## F05 · Verdict

**Z as frozen fails**, through constant masses with a drifting α. The two reviews differ. One ([review-2](review-2.md)) rules that it fails. The other ([review](review.md)) rules that it lacks a premise on pure numbers. Adding that premise now would be a second narrowing, which the roadmap forbids.

**Toy model** (from memory, source not opened): a Bekenstein-type scalar–α model. Einstein gravity and a slow scalar that changes α, with the electron mass held constant. A gross atomic frequency goes as α² m_e. A vacuum hole of fixed area rings with a period set by GM. The two drift apart by law, with no loss to correct. Constant masses are a premise of the toy model. In a full theory, composite and radiatively corrected masses also shift with α; those shifts are not expected to cancel the atom's α² (not computed here).

**What does not fail Z.**
- A single cancelling pair (F02). The frozen refuter asks for every pair.
- Holes, material orbits and mixed pairs drifting against each other (F03). Gravity clocks are not one time once masses move. This limits what Z says but is not one of its frozen refuters.
- The neutron star (F04). The new case did not break Z. A frozen refuter did.
- Emptiness. A vacuum clock (R328) is defined by the metric alone, not by agreement with matter. Loss corrections must come from a model fixed in advance.

**Candidate for a new roadmap (untested; not to be used in Roadmap 1):**

> Atoms can carry duration, and so can Einstein gravity alone, through a vacuum black hole or a binary of holes. Take isolated clocks with known losses removed, Einstein gravity, and constant α and other couplings. If every mass of matter and every mass ratio is constant in Planck units, atomic clocks, black holes and orbits keep one time. If the masses that make up both the atoms and the orbiting bodies change in Planck units, by a nonzero rate, atoms and material orbits and holes cannot all keep one time; a chosen single pair may still agree. Whether the masses are constant is a question for measurement.

It assumes the models above (weak-field orbits, first order in the drift). The case of unequal species needs a check.

**Earlier authors.** The idea is old and Z adds nothing to the physics.
- Dirac 1937: a ratio of electric to gravitational force that changes with cosmic age (read through Uzan's account).
- Jordan and Fierz: made it a field theory and noted that atomic spectra then vary (same account).
- Dicke 1962: a change of units moves the Brans-Dicke theory to the Einstein form, with the scalar as a matter field (abstract).
- Uzan, section 4: solar-system bounds compare a gravitational time scale with an atomic one.
- Shapiro, Smith and Ash 1971: radar ranging against a caesium clock (read through Uzan).
- Canuto and others, 1977: gravitational and atomic units as two scales (memory, not opened).
