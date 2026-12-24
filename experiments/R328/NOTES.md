# R328 · A black hole as a clock without matter: notes

**Summary.** In a Schwarzschild solution the light cones and the vacuum equations fix all ratios of durations, so reading D fails. A wide binary of two holes gives a count of proper time within a stated error; a ringing hole and light on the circular orbit are weaker candidates. One hole can serve as a reference for another, though each hole is an individual standard and not a law-given one. By the frozen failure conditions of R327 F04, box B1 is **failed**: D, M and U all fail. This is one author's result, the clock and unit steps use known approximations, and it needs two reviews; no novelty is claimed.

G = c = 1, signature (-+++). *Matter* means T ≠ 0 with the vacuum term set apart (R327 F01). Evidence reservation: E-283. [Plan](PLAN.md), [check](check.py), [sources](sources.md), [run](RUN-001.md).

## F01 · Facts without matter

**Premises.** A connected open region of a four-dimensional manifold. Its order is the light-cone relation of g = Schwarzschild with M ≠ 0. A second metric g̃ on it has the same cones, so g̃ = u⁻²g with smooth u > 0. g̃ solves R̃_ab = Λ̃ g̃_ab for some constant Λ̃ (vacuum is Λ̃ = 0). Duration is proper time (P-met).

**Claim.** u is constant. So g̃ is g up to one number, and all ratios of durations agree.

**Proof.**
1. For g̃ = u⁻²g and R_ab = 0: R̃_ab = 2∇_a∇_b u/u + g_ab(□u/u - 3(∂u)²/u²). Checked with sympy for Schwarzschild and an arbitrary u(t,r,θ,φ) (check.py 1).
2. R̃_ab = Λ̃u⁻²g_ab is proportional to g_ab. Hence ∇_a∇_b u = λ g_ab for some function λ.
3. Differentiate and commute: R_abcd ∇^d u = g_cb ∂_a λ - g_ca ∂_b λ, up to the sign convention. Contract c with b. The left side is a Ricci component, so zero. The right side is 3∂_a λ up to sign. So λ is constant and R_abcd ∇^d u = 0. (By hand; standard identity.)
4. The only nonzero components are the six R^{ab}{}_{ab} (no sum): 2M/r³ for (tr) and (θφ), -M/r³ for the other four (check.py 2). So R^{ab}{}_{cd}v^d = 0 gives, for (c,d) = (a,b), v^b = 0. Every b occurs. So du = 0. ∎

The region may lie outside or inside r = 2M; the chart must be regular there, and continuity covers the rest. The same holds after a diffeomorphism: a pulled-back vacuum metric is vacuum.

**Exceptions and extent.**
- The only step that uses the solution is 4. In vacuum (Λ = 0) Riemann equals Weyl. **Type D, Kerr included:** in a principal frame E + iB = (a + ib) diag(-2,1,1), and C_abcd v^d = 0 forces v = 0 when a² + b² ≠ 0 (check.py 3). For Kerr a + ib is proportional to M/(r - i a cos θ)³, never zero (standard result, source not opened).
- **Type N and flat space** have annihilated vectors (check.py 4: the plane wave, its null vector, and g/U² also vacuum). There the argument says nothing, and for plane waves the ratios are not fixed (R327 W3b). That a nonzero Weyl tensor of a vacuum solution annihilates a vector only in type N is a standard result, source not opened.
- A constant M = 0 is flat space and is excluded.

**State:** proved here under the premises; the type of result is known (conformally related Einstein spaces).

## F02 · A clock

The definition (R327 F01) asks for a worldline and a count N with ΔN = kτ within a stated error. No material object is needed to *name* a worldline here: a static observer's curve at area radius r is fixed by the geometry (Killing field and r). Whether a curve with nothing on it can "count" is taken up in F04.

### a) Ringing
The fundamental l = 2 mode has Mω = 0.3737 - 0.0890i ([Berti, Cardoso, Starinets](https://arxiv.org/abs/0905.2975), eqs. 84-85 and text).
- Period at infinity 2πM/0.3737 = 16.8M. Damping time 11.2M. Amplitude falls to 0.224 per period. Quality factor 2.1 (check.py 6).
- Along a static worldline the proper period is 16.8M √(1 - 2M/r). It is one constant for that worldline.
- **For whom:** each static worldline, with its own k. **For how long:** a few periods.
- **Error.** Damping does not spoil timing: a pure damped cosine has equally spaced zeros. What spoils it is everything else in the signal. If the signal is e^(-t/τ_d)[cos ωt + ρ(t)] with |ρ| ≤ ε < 1, every zero lies within arcsin ε/(2π) periods of a zero of the cosine; a count of one per half period further needs a threshold rule or a bound on ρ′ (the first part is proved here: at a zero, |cos ωt| ≤ ε). Early overtones and the late power-law tail (standard result, source not opened) limit the window. Its length depends on the initial data and was **not** derived.
- The mode is linear perturbation theory. Its accuracy improves as the perturbation gets smaller. Classical vacuum theory sets no smallest amplitude.

So ringing is a candidate clock. No error bound was derived, so the verdict on M does not rest on it.

### b) Light on the circular orbit
At r = 3M a null geodesic circles with coordinate period 6√3 πM (check.py 7). A static observer at radius r_o measures 6√3 πM √(1 - 2M/r_o) per turn, exactly, for ever. A test light pulse has T = 0, so it is not matter.
Limits: it is a test field, not part of the vacuum solution. The orbit is unstable, with e-folding time 3√3 M (standard result, source not opened), and a finite wave packet disperses. An exact clock exists mathematically; it is not a robust one.

### c) Two holes far apart
The best candidate. At leading order (quasi-circular orbit, separation R ≫ M, total mass M, η = m1 m2/M²), the Peters formula ([Blanchet](https://arxiv.org/abs/1310.1528), eq. 12) gives:
- fractional drift of the period per orbit (192π/5) η (M/R)^(5/2);
- orbits left before merger R^(5/2)/(64πηM^(5/2)) (check.py 8).
Count the wave cycles (two per orbit) at a distant worldline at rest in the centre-of-mass frame. For any number of counts N and any tolerance ε, a large enough R keeps the accumulated period drift N(192π/5)η(M/R)^(5/2) below ε. Example: η = 1/4, R = 1000M gives a drift of 9.5·10⁻⁷ per orbit, so about 10⁴ orbits within 1%.
Each R gives its own solution with a finite count; no single solution counts for ever. The period is in the proper time of the distant observer.
Premises: the post-Newtonian approximation, and the existence of a vacuum solution that it approximates. Neither is proved here.

### d) The centre of an equal-mass binary
Take two equal, non-spinning holes on a wide circular orbit. The midpoint is a regular vacuum point, fixed by the symmetry of the system, so its worldline belongs to the system. At Newtonian order the tidal tensor there is E_ij = (8M/R³)(δ_ij - 3n_i n_j), with M the total mass and n the line joining the holes (check.py 9). Against a parallel-carried frame it turns with the orbit and repeats every half orbit, π√(R³/M). So the system counts its own proper time by the curvature at its own centre. The period drifts as in c). Leading order only: frame precession and O(M/R) terms were not computed. (Argument from [review 1](review.md), rechecked here.)

### What cannot exist
A smooth asymptotically flat vacuum solution that is periodic in time is stationary near infinity ([Alexakis and Schlue](https://arxiv.org/abs/1504.04592), abstract; their regularity assumptions). So no exactly periodic, radiating vacuum clock of that class can be read far away. Every clock made of the radiation itself has an error. The frozen reading M allows a stated error.

## F03 · Unit

**Rescaling.** k²g(M) is g(kM) after t → kt, r → kr (check.py 5). Vacuum equations with Λ = 0 are unchanged by constant rescaling. Every period and damping time scales with M. So the theory names no unit and no preferred M.

**Comparison.** In one spacetime with two well separated holes, signals from both reach one worldline. The ratio of their periods is M1/M2 (times redshift factors fixed by geometry, near 1 far apart). Rescaling the whole solution scales both and leaves the ratio. So the ratio is an observable without matter, and hole 1 can be the reference: τ := its period. This uses two nearly isolated holes, an approximation, not an exact two-hole solution. U does not need it: in one exact Schwarzschild solution the circular light period 6√3πM √(1 - 2M/r_o), read on a static worldline, is a reference, and by F01 every other duration there is a fixed multiple of it. Holes in two separate solutions cannot be compared, just as two clocks in separate worlds cannot.

**What a hole is not.** Caesium atoms are alike by law. Holes are not: each M is initial data. A hole is an artefact standard, like a prototype, not a reproducible natural one. It also changes if it absorbs something. Reading U as frozen asks only for "one matter-free system" as a reference. That exists.

## F04 · Ways out

| Reply | Kind | Result |
|---|---|---|
| "A real hole formed from matter." | Physics about our holes | Does not help. Black holes form in pure vacuum general relativity from focused gravitational waves ([Christodoulou](https://arxiv.org/abs/0805.3880), abstract). The Kruskal solution is vacuum everywhere. A claim about all clocks fails on one such case. |
| "The mass of a collapsed star is matter's trace left behind." | Definition | Exterior vacuum has T = 0. Calling the hole matter after the fact is barred by R327 F04. |
| "M is only an integration constant." | True, and physics | It is initial data, not a law-given scale. This is why there is no preferred unit (F03). It does not remove the fact of a period, nor the ratio M1/M2. |
| "Someone has to count, and observers are material." | C-measure, true in practice | All our measurements use matter. It does not test D, M or U: M speaks of the system that counts, and U of the reference. |
| "A count is only a count if it is stored in a memory." | Definition | Adding this to *clock* makes M true by wording. A finite vacuum system with a lasting record was not constructed, and none is claimed. |
| "A worldline with nothing on it is not a clock." R327's clock is a system *with* a worldline; a distant or static curve is not part of the wave or binary, and a light ray has τ = 0. | Has a point | Answered by the midpoint of an equal-mass binary, a worldline fixed by the system itself (F02 d, leading order). |

## F05 · Verdict

| Reading | Frozen failure condition | Met by | Result |
|---|---|---|---|
| **D** | one matter-free solution fixes ratios of durations | F01, exact | **fails** |
| **M** | one matter-free system counts proper time within a stated error, by its own dynamics | the binary: F02 c (stated error, any N), and F02 d for a worldline of its own | **fails**, given the approximations named |
| **U** | one matter-free system can serve as a reference others are compared with | F03, exact in one solution | **fails** |

By the B1 table of R327 F04 the box is **Failed**: D, M and U all fail. The "narrowed" row needs M or U to hold with an exact extra condition; one candidate condition exists, a law-given reference (classical vacuum, Λ = 0, against quantum matter). Only its vacuum half is shown here, so it does not fill the Narrowed row. It goes to gate K1 as a candidate narrowed sentence. A second reviewer should confirm this reading of the table.

What is still true, and is **not** a rescue of the three readings: no vacuum theory with Λ = 0 names a unit; every actual measurement so far uses matter; vacuum clocks of the radiating kind are not exactly periodic. Sentences built on these ("only matter gives reproducible, law-given units"; "only matter gives an unlimited clock") would be new, narrowed claims. They were not tested here. If one is adopted at gate K1 it uses up the single retry and needs a new case.

**Weakest step.** M rests on a post-Newtonian binary, assumed to be approximated by a true vacuum solution. D and U are exact and rest on P-met.

**Not covered.** Quantum effects (Hawking radiation, evaporation), Λ ≠ 0 clocks, an explicit error bound for the ringing window or for the binary approximation.
