# R327 · Order and duration: notes

**Summary.** "Matter" is taken to mean a non-vacuum system whose stress trace T is not zero; rest mass and "has a stress tensor" are different notions. Light propagation alone cannot fix the scale of the metric, and in flat space no finite, isolated system of traceless fields can stay together as a clock. The stronger claim, that without matter there is no duration, does not hold among the solutions of general relativity: many vacuum solutions fix all ratios of durations. A plane gravitational wave is an exception where the vacuum equations do not fix the scale factor. These are one author's results and need review; no novelty is claimed.

Units c = 1, signature (-+++), T = trace of the stress tensor. STO text read at commit 27f8d86.

## F01 · Words

**Order.** The relation "p can send a signal to q". With the space-time manifold given, it fixes the metric g up to a positive factor: g and Ω²g have the same light cones. The converse (order determines the conformal class, for causally well-behaved space-times) is a standard result (Hawking; Malament), source not opened.
- Example: emission of a pulse precedes its reception.
- Non-example: "one second passed between them".

**Duration.** A positive, additive, parametrisation-independent measure on segments of timelike curves. In general relativity it is proper time, τ = ∫√(-g(dx,dx)). Premise P-met: duration means this τ. Another choice of measure would be another theory.
- Example: τ between two events on a given worldline.
- Non-example: a coordinate time t; the length of a light ray (it is zero).

**Clock.** A system with a worldline and a count N such that N(b) - N(a) = k τ(a,b), with one constant k for that system, within a stated error.
- Example: an unperturbed atom counting its Compton or transition phase.
- Non-example: a pendulum moved to another height (k depends on the surroundings); the phase along a light ray.

**Ratio and unit.** A ratio τ1/τ2 is a pure number. A unit is the choice of one reference process, "τ1 := 1". Order plus all ratios gives g up to one constant factor. The constant is the unit. No physics can give it a value; it can only name the reference.
- Example: "this hole's ringing period is 3 times that one's".
- Non-example: "this period is 1 ms" with no reference system.

**Matter.** Three candidates:

| | Meaning |
|---|---|
| M-rest | constituents with nonzero rest mass |
| M-trace | T ≠ 0 |
| M-stress | any nonzero stress tensor |

They differ (check.py items 2 to 4):

| Case | M-rest | M-trace | M-stress |
|---|---|---|---|
| point mass | yes | yes; ∫(-T)d⁴x = mτ (P1) | yes |
| light inside a box, the light itself | no | no (ρ = 3p) | yes |
| the whole box, light plus walls | walls yes | yes; ∫(-T)d³x = M_walls + E_light (E6) | yes |
| massless-quark QCD plasma | no | yes; ρ - 3p = T⁴β F′ (A3) | yes |
| vacuum energy, T_mn = -ρ_v g_mn | no | yes; T = -4ρ_v | yes |
| gravitational wave in exact vacuum | no | no | no (T_mn = 0) |

In the box, the trace sits in the walls, yet its integral counts the light's energy too. A spherical shell shows it exactly: the tension pR/2 needed to hold the gas gives walls ∫(-T) = M_walls + 3pV.

**Decision.** *Matter* means M-trace with the vacuum term -ρ_v g_mn set apart. The vacuum term has no worldline and no rest frame, so it cannot be a clock, though it can set a scale (de Sitter). M-rest is too narrow (plasma, and most proton mass is not quark rest mass; standard result, source not opened). M-stress is too wide: light would be matter, and the split "light: order, matter: duration" would be empty. The choice follows STO's O1 and O2. Cost: a lump of pure light can have invariant mass and still not be matter.
- Example: an atom; the plasma of A3.
- Non-example: a light pulse; Λ.

**Carrier.** "Matter carries duration" can mean:

- **C-define (i).** Without matter there is no fact about τ.
- **C-measure (ii).** There may be a fact, but only a material system can reveal it.
- **C-unit (iii).** Order, dynamics and ratios do not need matter; only the unit is taken from a material system.

(i) is a statement about what exists, (ii) about observers, (iii) about a convention plus the existence of a suitable reference.
- Example of (iii): the SI second names a caesium transition.
- Non-example of (i): "we use atoms as clocks". That is true under all three and does not tell them apart.

## F02 · Claims

In rising strength. "Proved" means under the listed premises only.

### S0 · Order does not give duration
g and Ω²g have the same order for every Ω(x) > 0, and different τ. **Proved** (algebra; E1 for constant Ω). No matter enters.

### W0 · Light propagation alone cannot measure duration
Premises: source-free Maxwell fields or null rays, four dimensions, given solution of the metric up to Ω. Maxwell's equations and null geodesics are unchanged by Ω, so no observation made only of them depends on Ω. **Known; in STO** as T3, E11 (flat FRW) and in part E8 (static metrics).
Not covered: light together with gravity's field equations (see W3); quantum fields, where the trace anomaly breaks the symmetry.

### W1 · There is no clock made of light alone
Premises: flat space, no external walls or compact directions, no gravity; conserved symmetric T_mn, traceless, ρ ≥ 0, finite energy E, fall-off fast enough to drop surface terms.
**Proved here** (known virial argument, standard result, source not opened). With I(t) = ∫x²ρ d³x, conservation gives I″ = 2∫ΣT_ii d³x = 2∫ρ d³x = 2E. So I = E t² + bt + c. (check.py does not test this step; it is the two-line integration by parts.) If E > 0 the system spreads without bound. It cannot be stationary or periodic.
Failed wider form: "light never yields a periodic process". Two opposite plane waves of frequency ω make a standing wave with a period fixed in their rest frame, with T = 0. It has infinite energy; finite packets overlap only for a while. On a closed space of radius R light is periodic with period set by R. So the premises "finite" and "not compact" are needed. The standing wave's unit also comes from initial data, not from a law.
**Open:** gravity included (self-bound light), quantum fields.

### W2 · Every clock contains something with broken scale
W2a, stationary isolated bound clock, no self-gravity: ∫(-T)d³x = M. **Proved in STO** (E6 classical, E6b and E6d for hydrogen and the Dirac electron). With W1: a finite bound clock in flat space needs T ≠ 0 somewhere.
W2b, point clocks: ∫(-T)d⁴x = Σmτ. **Proved in STO** (P1, P2); a massless particle gives zero (P3). Note that τ = ∫(-T)d⁴x / m uses the constant m: the integral is a duration only after division by a property of the clock.
W2c, self-gravitating clock: ∫(-T)N dV = M - 6∫pN dV (E10). The trace is still there but is no longer the mass.
W2d, all clocks: **open and doubtful.** A vacuum black hole has T = 0 everywhere and a ringing period proportional to its mass (standard result, source not opened). It is a counterexample to W2 if it counts as a clock. It decays, so it counts only within a stated error. This is box B1.
**Also open:** field in a general quantum state (STO says so).

### W3 · The scale factor of the metric is determined by matter
W3a, matter is *sufficient*: a known-mass particle's phase mτ gives τ along its worldline. **Proved** given P1 and quantum phase (E3, an identity). To get the metric everywhere one needs clocks everywhere, or field equations.
W3b, matter is *necessary*: **not true in general relativity.** Premises: vacuum Einstein equations, Λ = 0, both g and g̃ = u⁻²g solve them.
- The conformal rule for the Ricci tensor gives R̃_ab = 2∇_a∇_b u/u + g_ab(□u/u - 3(∂u)²/u²) (standard formula, source not opened). So ∇_a∇_b u = λ g_ab.
- Differentiate and use the commutator: R_abcd ∇^d u = g_cb ∂_a λ - g_ca ∂_b λ, up to the sign convention. Contracting with Ricci = 0 gives ∂λ = 0. So R_abcd ∇^d u = 0.
- If no nonzero vector is annihilated by the Riemann tensor, then du = 0 and Ω is constant. Schwarzschild is such a case: in its static frame every component R_abab is nonzero.
- So there order plus the vacuum equations fix all ratios of durations, with no matter anywhere. **Proved here; known type of result** (conformally related Einstein spaces, Brinkmann; source not opened). Needs review.
- **Exception.** For a plane-fronted wave with null coordinate U, ∇_a∇_b U = 0 and (∂U)² = 0, so g and g/U² are both vacuum (check.py item 5, on the region U > 0). Here order plus vacuum equations do not fix the ratios. Flat space is another exception. This bears on box B2.
- The price of the premise: the vacuum equations are themselves not invariant under g → Ω²g. The scale information sits in the dynamics of space-time, not in the causal order and not in matter.

### W4 · Without matter no duration exists (sense C-define)
Under P-met a vacuum solution has a metric, so it has τ on every timelike curve. With W3b its ratios are not even a free choice. **Refuted as a statement about solutions of general relativity**, subject to review. It can be kept only by adding a premise such as "a vacuum region or a vacuum world has no physical metric", or "τ is meaningful only where a material clock is". The first contradicts the theory used by STO (E1 to E5 take GR with its vacuum solutions). The second is C-measure, not C-define. No observation can test either in an exactly empty world.

### U · Only matter fixes the unit (sense C-unit)
With Λ = 0 vacuum, g → k²g maps solutions to solutions, so the theory names no unit. One hole's M can serve as the reference for another. Matter is then **one possible** source of a unit, not the only one, unless a black hole's mass is counted as matter (for example through its collapse history). With Λ ≠ 0 the vacuum sets a length by itself. **Open:** whether every physically formed reference traces back to matter.

### What STO itself says
O2 says: where T = 0 "there is order but no duration **carried by matter**". That is weaker than W4 and close to a definition. O2 is called a theorem for classical point matter (P1 to P3). The roadmap's sentence "duration is carried by matter" is safe as W3a. It is unproved as W2d, and it fails as W4 and as a general form of W3b.

| Claim | Sense | State |
|---|---|---|
| S0 | | proved |
| W0 | ii | known, in STO (T3, E11) |
| W1 | ii | proved here, flat space, no gravity |
| W2a-c | ii | in STO under premises |
| W2d | ii | open; black hole is the test |
| W3a | ii | proved in STO for point matter |
| W3b | i | false for generic vacuum GR; holds open for plane waves and flat space |
| W4 | i | refuted for GR solutions (needs review) |
| U | iii | open; "only matter" not supported |

**Weakest steps.** P-met (duration is the metric's proper time) carries the whole refutation of W4. The vacuum argument is for Λ = 0 and uses standard formulas from memory.

## F03 · Earlier authors

See [LITERATURE.md](LITERATURE.md).

## F04 · Failure conditions

Written after F01 to F03 and before boxes B1 to B4. F02 already suggests how B1 will end, so that box is not blind.

**The claim under test, in three readings.**

| Reading | Statement | Fails if |
|---|---|---|
| **D** defines | without matter there is no fact about duration, not even about ratios of durations | one matter-free solution of the accepted theory fixes ratios of durations |
| **M** measures | every physical system that counts proper time contains matter (T ≠ 0, vacuum term set apart) | one matter-free system counts proper time within a stated error, by its own dynamics |
| **U** unit | only matter can supply a reference for the unit | one matter-free system can serve as a reference that others can be compared with |

**Per box.**

| Box | Survives | Narrowed | Failed |
|---|---|---|---|
| B1 black hole | D, M and U all hold | D fails, but M or U holds with an exact extra condition | D, M and U all fail |
| B2 gravitational wave | no fact about duration without an outside clock | ratios fixed only for some waves; the condition is named | a wave alone is a clock |
| B3 light in a box | the count of the clock equals the trace integral, walls included | holds only with named conditions | a finite system with zero trace everywhere is a clock |
| B4 early universe | the trace gives a duration that agrees with cosmic proper time | the trace is nonzero but does not count proper time | duration has a fact there while the trace vanishes |

**Gate K1.**

- **Yes:** all three readings survive all four boxes.
- **Narrowed:** at least one reading fails, and one sentence can be written that no box contradicts, that is not a definition, and that names something that could refute it.
- **No:** no such sentence exists, or it says only that clocks are clocks.

A narrowed sentence is tested once more in one new case that was not used to write it. If it fails there, the roadmap stops.

**Not allowed.** Calling a black hole or a wave "matter" after the fact. If the word is widened, the widened claim counts as the narrowed one and uses up the single retry.

## F05 · Rivals

See [LITERATURE.md](LITERATURE.md).
