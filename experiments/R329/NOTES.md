# R329 · A gravitational wave in empty space: notes

**Summary.** One exact plane wave supplies no unit of duration and is not a clock by itself; order plus the vacuum equations leave a freedom in its durations on a part of the wave, but never on a wave whose profile is smooth for all u. Two waves do supply a unit: the collision of two impulsive waves has a finite proper time from collision to singularity, with no matter. A finite wave packet counts proper time for a limited number of cycles (this part rests on linearised theory and recalled results). By the frozen table box B2 is failed: D and U on exact solutions (U by the collision), M only at the linearised level with recalled results. These are one author's results and need two reviews; no novelty is claimed.

Units c = 1, signature (-+++). Plane wave: ds² = 2 du dv + A_ij(u) x^i x^j du² + dx² + dy², A symmetric and traceless (vacuum). h² = P² + Q² with A = ((P,Q),(Q,-P)).

## F01 · One wave

**Premises.** Given order on the manifold R⁴ (or a connected region M of it); both g and g̃ = g/φ², φ > 0, solve vacuum Einstein with Λ = 0; A smooth and not identically zero on M.

**Conformal partners (proved here; known type, Brinkmann, source not opened).**
1. Both Ricci-flat gives ∇a∇b φ = λ g_ab with (∂φ)² = 2λφ. Ricci-flatness of g and the commutator give λ constant and R_abcd ∇^d φ = 0 (R327 F02, formulas from memory).
2. Where h ≠ 0 only k = ∂_v is annihilated by Riemann (check 2). So dφ is along du, φ = φ(u), and ∇∇φ = φ'' du du (check 3). So λ = 0 and φ'' = 0.
3. λ = 0 everywhere since it is constant. Then dφ and du are both covariantly constant and parallel at one point, hence everywhere.

So **φ = a + b u**, and nothing else (check 4; control: a + b u² is not vacuum).

**Waves with a profile smooth for all u.** Then u runs over all of R and φ must be positive for every u. A singular profile such as h = c/u² lives on u > 0, where φ = u is positive on its whole space-time. So b = 0 and Ω is constant. **On such a wave, order plus the vacuum equations fix all ratios of durations.** The R327 exception W3b is local: it needs a region with a + bu > 0. The same holds in flat space: there φ = c0 + c·x + λx²/2 with c² = 2λc0, which is positive everywhere only if constant (by hand).

**On the region u > 0 the freedom is real.** With b ≠ 0, shift so that φ = u. The map U = -1/u, V = v + (x² + y²)/(2u), X = x/u, Y = y/u shows that g/u² is again a plane wave, with profile Ã(U) = U⁻⁴ A(-1/U) (check 5). So the freedom is exactly a change of wave profile.

**Are the two solutions different?** In general yes. An isometry of non-flat vacuum plane waves keeps ∂_v up to a factor, so it acts as u → αu + β and h → h/α². Hence I = |d(h^(-1/2))/du| is invariant. A constant profile has I = 0; its partner h = U⁻⁴ has I = 2|U|. Exception: h = c/u² is carried into the same form; there the two metrics can be the same solution with the events relabelled.

**Example of the difference.** On x = y = 0 the line v = -u/2 is timelike. The segments u ∈ [1,2] and [3,4] have duration ratio 1 in g and ln 2 / ln(4/3) ≈ 2.41 in g/u².

**Failed first reading.** "A plane wave has no definite durations." Wrong: each solution has them. What fails, and only locally, is that order plus field equations select the solution.

## F02 · Frequency and scale

- All polynomial scalar curvature invariants of a plane wave vanish (Pravda et al., abstract opened; Kretschmann case not separately re-run).
- The frequency an observer w measures is -k·w. Boosts give any value in (0, ∞). **No observer-independent frequency.**
- A monochromatic profile εω²(cos ωu, sin ωu) is carried to ε(cos u', sin u') by u' = ωu. The frequency is not a property of the solution. The strain ε is.
- **No unit at all (proved here; known homothety).** (u, v, x, y) → (u, k²v, kx, ky) pulls g back to k²g (check 6). So g and k²g are the same solution for every plane wave. It cannot name a length or a time.
- **But ratios exist.** Along any timelike geodesic du/dτ = -k·w is constant. So every geodesic observer finds the same ratio of durations between wavefronts, (u2-u1)/(u3-u2). The factor differs between observers. The wave picks no worldline, so it is not a clock in the sense of R327 F01; a clock needs one worldline with one k.

## F03 · Several waves

**Linear level (proved algebra, linearised gravity).** For two monochromatic waves on a flat background, each phase counts 2π per cycle, so k1 and k2 are fixed. If the directions differ, ω*² = -k1·k2/2 > 0 is invariant. For the observer whose four-velocity is along k1 + k2 (up to time orientation), both frequencies are ω*, and at a point at rest the curvature oscillates with proper period 2π/ω*, up to errors of order ε. This is the standing wave that R327 W1 already noted for light. It has infinite energy. Parallel waves give no such frame.

**Exact level: Khan-Penrose.** Two impulsive plane waves with focal lengths a and b collide. With p = u/a, q = v/b, r² = 1-p², w² = 1-q², t² = 1-p²-q², after the collision
ds² = -2ab t³ dp dq / (r w (pq+rw)²) + t² [ (r+q)(w+p)/((r-q)(w-p)) dx² + (r-q)(w-p)/((r+q)(w+p)) dy² ].
Formula confirmed by the reviewer against arXiv 2105.01906 eq. (1) (a later quotation, a = b = 1, opposite signature); vacuum verified at two exact points to 1e-30 (check 8; not a symbolic identity). That source states a spacelike curvature singularity at t = 0 (not re-derived here).
Along the geodesic p = q = s, fixed x, y:
τ = √(ab) ∫0^(1/√2) √(2 (1-2s²)^(3/2) / (1-s²)) ds = κ √(ab), κ = 0.76817... (check 9).
The product ab is unchanged by a boost along the collision axis (a → αa, b → b/α). So **an exact matter-free solution fixes a duration**. The waves' strengths are initial data, not a law; a black hole's mass is initial data in the same way. The reviewer finds the line a local maximum and, numerically, the longest time from the collision surface (not a proof; not repeated by the author). Not checked: the distributional curvature on the fronts.

**Finite packet (weaker).** The flat-space wave f = [F(t+r) - F(t-r)]/r, F a Gaussian of width σ times sin ωt, equals 2F'(t) at r = 0 (scalar model, by hand). Its zeros are spaced by π/ω', with a constant shift of order (ωσ)⁻² and smaller drift, for about ωσ cycles. So the symmetry centre counts proper time within a stated error for a limited time. The gravitational analogue (Teukolsky quadrupole wave) and the existence of a nearby exact vacuum solution for small amplitude (Christodoulou-Klainerman) are standard results, sources not opened.

**Note for B3.** The same packet made of Maxwell fields would be a finite system with T = 0 everywhere that counts for a limited time. R327 W1 excludes only stationary or periodic ones.

## F04 · Self-bound waves

- **Geons** (Wheeler; Brill-Hartle): a body held together by the gravity of its own waves. Anderson and Brill (gr-qc/9610074, abstract opened) find the gravitational geon self-consistent to leading order and give an existence proof for the leading-order equations. This is approximate. That geons leak slowly and that their stability is not established are recalled, not opened.
- **No exact periodic body** of this kind in vacuum or electrovacuum with flat infinity: analytic, weakly asymptotically simple solutions periodic in time are stationary (Bičák, Scholtz, Tod, arXiv 1003.3402, abstract opened).
- So a geon could be a clock only for a finite time, within an error. No exact statement about its count is available here. It does not decide the verdict.

## F05 · Verdict

| Object | D (no fact without matter) | M (only matter counts) | U (only matter gives a unit) |
|---|---|---|---|
| one plane wave | fails (ratios fixed globally) | holds | holds |
| two crossing linear waves (linearised, infinite energy; not an exact vacuum solution) | fails | fails, if an infinite system counts | fails |
| Khan-Penrose collision | fails | no repeated count; not decided by it | **fails** (exact) |
| finite packet | fails | fails within error (linearised) | fails within error |

Against the frozen B2 row:
- "No fact about duration without an outside clock": **contradicted**.
- "Ratios fixed only for some waves": the opposite of a restriction holds on complete space-times; all non-flat vacuum plane waves with a profile smooth for all u fix ratios.
- "A wave alone is a clock": not for one exact plane wave. It holds for a finite packet, for a limited time.

**B2 = failed** by the frozen table: D and U on exact solutions (U by the collision), M only at the linearised level with recalled results (the finite packet, and before it the Maxwell packet against R327 W1 on a given flat metric). M also depends on whether a finite packet counts as "a wave" and a limited-time count as a clock. If only one exact plane wave counts, M and U survive it.

A sentence left standing, to be tested, not adopted: "No finite, isolated, matter-free system has a periodic count of proper time that lasts for ever." This is close to what is already known under conditions (R327 W1 for light in flat space; Bičák, Scholtz, Tod for analytic, weakly asymptotically simple vacuum and electrovacuum). Monotone counts are not covered. It says nothing about units.

**Weakest steps.** The packet (scalar model plus two recalled results). The reading of "clock" for a finite time. The Khan-Penrose vacuum identity is checked at points only, and its singularity is taken from a source.
