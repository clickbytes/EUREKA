# R327 · Order and duration: notes

**Summary.** "Matter" is taken to mean a non-vacuum system whose stress trace T is not zero; rest mass and "has a stress tensor" are different notions. Light propagation alone cannot fix the scale of the metric, and in flat space no finite, isolated system of traceless fields can stay together, though its spreading still counts time. The stronger claim, that without matter there is no duration, does not hold among the solutions of general relativity if duration means the metric's proper time: generic vacuum solutions fix all ratios of durations. A plane gravitational wave is an exception where the vacuum equations do not fix the scale factor. These are one author's results and need review; no novelty is claimed.

Units c = 1, signature (-+++), T = trace of the stress tensor. STO text read at commit 27f8d86.

## F01 · Words

**Order.** The relation "p can send a signal to q". With the space-time manifold given, it fixes the metric g up to a positive factor: g and Ω²g have the same light cones. The converse (order determines the conformal class, for causally well-behaved space-times) is a standard result (Hawking; Malament), source not opened.
- Example: emission of a pulse precedes its reception.
- Non-example: "one second passed between them".

**Duration.** A positive, additive, parametrisation-independent measure on segments of timelike curves. In general relativity it is proper time, τ = ∫√(-g(dx,dx)). Premise P-met: duration means this τ. A second premise says which metric g: the one in which Newton's constant is constant. In a form with a dilaton φ written Weyl invariantly, the vacuum fixes φ²g, not g. Another choice of measure or metric is another reading of duration.
- Example: τ between two events on a given worldline.
- Non-example: a coordinate time t; the length of a light ray (it is zero).

**Clock.** A system with a worldline and a count N such that N(b) - N(a) = k τ(a,b), with one constant k for that system, within a stated error.
- Example: an unperturbed atom counting its Compton or transition phase.
- Non-example: a pendulum moved to another height (k depends on the surroundings); the phase along a light ray.
- As written, the definition does not ask a clock to be bounded or periodic. A spreading light packet therefore meets it (W1).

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
| vacuum black hole (mass M) | no | no | no (T_mn = 0) |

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

### S0 · Order does not give proper time
g and Ω²g have the same order for every Ω(x) > 0, and different τ. **Proved** (algebra; E1 for constant Ω). No matter enters.

**Remark: order alone can still define a local scale.** Where C² = C_abcd C^abcd (Weyl tensor) is not zero, the metric g_C = |C²|^(1/2) g is unchanged by g → Ω²g, so it depends on the conformal class only. Checked for Schwarzschild with a general Ω(r) (check.py item 7); in general it follows from the conformal weight of C (standard result, source not opened). Its interval is a pure number and is not the proper time clocks show: ds_C = |C²|^(1/4) ds = 48^(1/4) (M/r³)^(1/2) dτ in Schwarzschild (G = c = 1). The factor is constant on a circular orbit, differs between static observers at different r, and changes along a fall. g_C does not solve the vacuum equations. It is undefined where C² = 0 (flat space, plane waves). So S0 is about proper time, not about every positive measure on worldlines; P-met is what excludes g_C.

### W0 · Light propagation alone cannot measure duration
Premises: source-free Maxwell fields or null rays, four dimensions, given solution of the metric up to Ω. Maxwell's equations and null geodesics are unchanged by Ω, so no observation made only of them depends on Ω. **Known; in STO** as T3, E11 (flat FRW) and in part E8 (static metrics).
Not covered: light together with gravity's field equations (see W3); quantum fields, where the trace anomaly breaks the symmetry.

### W1 · No bounded or periodic clock of light alone
Premises: flat space, no external walls or compact directions, no gravity; conserved symmetric T_mn, traceless, ρ ≥ 0, finite energy E, fall-off fast enough to drop surface terms.
**Proved here** (known virial argument, standard result, source not opened). With I(t) = ∫x²ρ d³x, conservation gives I″ = 2∫ΣT_ii d³x = 2∫ρ d³x = 2E. So I = E t² + bt + c. (check.py does not test this step; it is the two-line integration by parts.) If E > 0 the system spreads without bound. It cannot be stationary or periodic.
**Not excluded: a monotone count.** For a finite source-free Maxwell field with nonzero invariant mass, in the zero-momentum frame I = I_min + E(t - t0)². With L² = I_min/E the count N = (I/I_min - 1)^(1/2) equals (t - t0)/L exactly after t0. The worldline is the centre of energy, T = 0 everywhere, and the unit L comes from initial data. This meets F01's clock. Limits: the flat metric must be given (under g → Ω²g the count is unchanged and τ is not, W0), and reading N needs the whole field, not a local reader. check.py item 6 checks the count on a ray model (six light rays), not on a Maxwell solution.
Failed wider form: "light never yields a periodic process". Two opposite plane waves of frequency ω make a standing wave with a period fixed in their rest frame, with T = 0. It has infinite energy; finite packets overlap only for a while. On a closed space of radius R light is periodic with period set by R. So the premises "finite" and "not compact" are needed. The standing wave's unit also comes from initial data, not from a law.
**Open:** gravity included (self-bound light), quantum fields.

### W2 · Every clock contains something with broken scale
W2a, stationary isolated bound clock, no self-gravity: ∫(-T)d³x = M. **Proved in STO** (E6 classical, E6b and E6d for hydrogen and the Dirac electron). With W1: a finite *bounded* clock in flat space needs T ≠ 0 somewhere. A monotone count does not (W1).
W2b, point clocks: ∫(-T)d⁴x = Σmτ. **Proved in STO** (P1, P2); a massless particle gives zero (P3). Note that τ = ∫(-T)d⁴x / m uses the constant m: the integral is a duration only after division by a property of the clock.
W2c, self-gravitating clock: ∫(-T)N dV = M - 6∫pN dV (E10). The trace is still there but is no longer the mass.
W2d, all clocks: **open and doubtful.** A vacuum black hole has T = 0 everywhere and a ringing period proportional to its mass (standard result, source not opened). It is a counterexample to W2 if it counts as a clock. It decays, so it counts only within a stated error. This is box B1.
**Also open:** field in a general quantum state (STO says so).

### W3 · The scale factor of the metric is determined by matter
W3a, matter is *sufficient*: a known-mass particle's phase mτ gives τ along its worldline. **Proved** given P1 and quantum phase (E3, an identity). To get the metric everywhere one needs clocks everywhere, or field equations.
W3b, matter is *necessary*: **not true in general relativity.** Premises: vacuum Einstein equations, Λ = 0, both g and g̃ = u⁻²g solve them.
- The conformal rule for the Ricci tensor gives R̃_ab = 2∇_a∇_b u/u + g_ab(□u/u - 3(∂u)²/u²) (standard formula, source not opened). So ∇_a∇_b u = λ g_ab.
- Differentiate and use the commutator: R_abcd ∇^d u = g_cb ∂_a λ - g_ca ∂_b λ, up to the sign convention. Contracting with Ricci = 0 gives ∂λ = 0. So R_abcd ∇^d u = 0.
- If no nonzero vector is annihilated by the Riemann tensor, then du = 0 and Ω is constant. Schwarzschild is such a case: in its static frame every component R_abab is nonzero and all other components vanish (check.py item 7).
- So there order plus the vacuum equations fix all ratios of durations, with no matter anywhere. **Proved here; known type of result** (conformally related Einstein spaces, Brinkmann; source not opened). Needs review.
- **Exception.** For a plane-fronted wave with null coordinate U, ∇_a∇_b U = 0 and (∂U)² = 0, so g and g/U² are both vacuum (check.py item 5, on the region U > 0). Here order plus vacuum equations do not fix the ratios. Flat space is another exception. This bears on box B2.
- **For Λ = 0 these are the only exceptions** (argument from the review, rechecked). The trace condition gives (∂u)² = 2λu. If du is neither zero nor null, the Riemann tensor lives on the three directions orthogonal to du, and a Ricci-flat tensor in three dimensions vanishes. If du is null then λ = 0 and du is a parallel null vector, so the space is a pp-wave (standard result, source not opened).
- The price of the premise: the vacuum equations are themselves not invariant under g → Ω²g. The scale information sits in the dynamics of space-time, not in the causal order and not in matter.

### W4 · Without matter no duration exists (sense C-define)
Two premises carry this: **P-met** (duration is proper time of a metric) and **which metric** (the one in which Newton's constant is constant). Under both, D is false for vacuum solutions of general relativity: each has τ on every timelike curve, and by W3b generic ones leave no free ratio. The first half assumes what D denies; a defender of D says the vacuum metric's τ is not duration until something counts it. The non-trivial part is W3b, which uses the vacuum equations, not order alone. Both are premises about meaning. Only material clocks test that this metric's τ is duration, so no observation settles it in an empty world. **Conditional, partly by premise**; subject to a second review.

### U · Only matter fixes the unit (sense C-unit)
With Λ = 0 vacuum, g → k²g maps solutions to solutions, so the theory names no unit. But one hole's M can serve as the reference for another, and a light packet's L (W1) can serve as one too. F04 forbids calling a hole matter after the fact, so its collapse history does not count. "Only matter" is then **not supported** (conditional on the same two premises for the hole, on a given flat metric for the packet). With Λ ≠ 0 the vacuum sets a length by itself. **Open:** whether every physically formed reference traces back to matter; that is a different claim.

### What STO itself says
O2 says: where T = 0 "there is order but no duration **carried by matter**". That is weaker than W4 and close to a definition. O2 is called a theorem for classical point matter (P1 to P3). The roadmap's sentence "duration is carried by matter" is safe as W3a. It is unproved as W2d, and it fails as W4 and as a general form of W3b.

| Claim | Sense | State |
|---|---|---|
| S0 | | proved |
| W0 | ii | known, in STO (T3, E11) |
| W1 | ii | bounded or periodic clocks excluded (flat, no gravity); monotone count not excluded |
| W2a-c | ii | in STO under premises |
| W2d | ii | open; black hole is the test |
| W3a | ii | proved in STO for point matter |
| W3b | i | false for generic vacuum GR; holds open for plane waves and flat space |
| W4 | i | false for GR vacuum solutions under two premises; partly by premise |
| U | iii | "only matter" not supported |

**Weakest steps.** P-met and the choice of metric carry the refutation of W4. For M, the weak point is that F01 puts no bounded or periodic requirement on a clock. The vacuum argument is for Λ = 0 and uses standard formulas from memory.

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

### After the review (2026-12-24)

The text above is unchanged. The [review](review.md) found that these conditions were written after F02 and its evidence, and that several were already met before boxes B1 to B4 ran.

- **D:** its failure condition was met by F02 (W3b on Schwarzschild), conditionally on P-met and on which metric. It is not tested again by the boxes.
- **M:** its failure condition is met by the spreading light packet (W1), under F01's clock as written and with the flat metric given. The same case meets the B3 "Failed" entry (a finite system with zero trace everywhere is a clock). No bounded-or-periodic requirement is added here; adding one now would be a change made after seeing the case.
- **U:** its failure condition is met by one hole's M as reference for another, and by the packet's L. Collapse history does not count (see "Not allowed").
- **Gate "Yes" was unreachable,** and so was "Survives: D, M and U all hold" for B1.
- Rows that are weak as written: B2 "narrowed" is known from W3b (plane waves are not fixed, other non-flat vacuum solutions are). B3 "survives" is E6, already in STO. B4 names no mass or scale to divide ∫(-T) by, and its "Failed" entry is automatic under P-met wherever T = 0.
- Gate "Narrowed" or "No": "could refute it" is not defined (observation, model or failed premise), so that choice is a judgement.

## F05 · Rivals

See [LITERATURE.md](LITERATURE.md).
