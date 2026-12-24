# R329 · Independent review

2026-12-24. Reviewer of [NOTES.md](NOTES.md). Before opening the notes I read the plan, the roadmap and R327 NOTES (including W3b and F04), and derived the partners, the homothety, the two-wave frequency and the collision time myself. `check.py` passes (κ = 0.768171817656…).

## Findings

**E1 · ERROR · F01, "Example of the difference".** The ratio 6 is wrong. On x = y = 0, v = -u/2 one has dτ = du in g and dτ = du/u in g/u². The ratio of [1,2] to [3,4] is ln 2 / ln(4/3) = 2.41. The value 6 belongs to dτ = du/u², which is g/u⁴ and is not vacuum. Replace with: "The segments u ∈ [1,2] and [3,4] have duration ratio 1 in g and ln 2 / ln(4/3) ≈ 2.41 in g/u²."

**E2 · ERROR · F05, "A sentence left standing".** "No finite, isolated, matter-free system keeps counting proper time for ever" is already contradicted by R327 W1 under the clock of R327 F01. A finite source-free Maxwell field with nonzero invariant mass has N = (I/I_min - 1)^(1/2) = (t - t0)/L for all t > t0, on a given flat metric. Replace with: "No finite, isolated, matter-free system has a periodic count of proper time that lasts for ever." Then add: "This is close to what is already known under conditions (R327 W1 for light in flat space; Bičák, Scholtz, Tod for analytic, weakly asymptotically simple vacuum and electrovacuum). Monotone counts are not covered."

**E3 · ERROR (small) · F03, linear level.** "In the frame where the two frequencies are equal, both are ω*" is false. Many observers see equal frequencies (all with (k1 - k2)·w = 0), and most see a value above ω*. Replace with: "For the observer whose four-velocity is along k1 + k2 (up to time orientation), both frequencies are ω*, and at a point at rest the curvature oscillates with proper period 2π/ω*, up to errors of order ε."

**G1 · GAP · Summary and F01, "whole space-time".** φ = a + bu is correct. b = 0 follows only when u runs over all of R, that is, when the profile is defined and smooth for all u. A singular profile such as h = c/u² lives on u > 0, where φ = u is positive on the whole space-time. Replace "never on the whole space-time" with "never on a wave whose profile is smooth for all u". In F05 say "all non-flat vacuum plane waves with a profile smooth for all u".

**G2 · GAP · Summary, "B2 is failed for the readings M and U".** The exact collision carries U. M rests only on the finite packet (scalar model plus two recalled results), and before that on R327 W1's Maxwell packet. Replace the sentence with: "By the frozen table box B2 is failed: D and U on exact solutions (U by the collision), M only at the linearised level with recalled results." Also mark the row "two crossing linear waves" as linearised and infinite; it is not an exact vacuum solution.

**G3 · WORDING · check 9.** It asserts only 0 < κ < 1. Add `assert abs(kappa - sp.Float('0.7681718177')) < 1e-9`.

## Checked and found right

- **OK · Partners.** ∇∇φ = λg, λ constant, dφ along du where h ≠ 0, then φ'' = 0 everywhere on a connected region. Also right for sandwich waves, since dφ and du are covariantly constant.
- **OK · Flat space.** The only partner positive everywhere is a constant.
- **OK · Pull-back** U = -1/u and the invariant I = |d(h^(-1/2))/du|.
- **OK · Homothety.** (u, k²v, kx, ky) gives k²g for every profile. It is exact. It also preserves order, and it keeps u.
- **OK · Ratios between wavefronts** along timelike geodesics, because u is affine.
- **OK · Khan-Penrose metric, now confirmed from a source.** arXiv 2105.01906, eq. (1), text opened (a later paper quoting the solution, not the 1971 original). It has a = b = 1 and the opposite signature, and matches the notes term by term. It states a spacelike curvature singularity at u² + v² = 1. Please add it to sources.md and drop "formula from memory".
- **OK · κ.** With p = sin α, q = sin β, T = α + β, Z = α - β the line element of the (p,q) plane is dτ² = (ab/2) cos^(3/2)T cos^(-1/2)Z (dT² - dZ²), singularity at T = π/2. On Z = 0, τ = √(ab/2) ∫0^(π/2) cos^(3/4)T dT = 0.76817 √(ab). Here a and b are lengths.
- **OK · Longest line (reviewer's addition, not a proof).** The line p = q is a local maximum (second variation, comparison function sin T). A grid maximisation over causal curves from p = q = 0 (N = 200 to 800) converges to 0.768172. So the notes may say "numerically the longest time from the collision surface".
- **OK · ab** is invariant under boosts along the axis, so solutions with different ab are different. The homothety does not remove this unit.
- **OK · Packet centre.** With a Gaussian envelope, tan ωt ≈ (ωσ)²/(ωt), which gives the stated shift of order (ωσ)⁻² for about ωσ cycles. The model is scalar.
- **OK · Geons and periodic solutions.** Both abstracts were reopened through a summarising fetch and match the statements.

## Verdicts under R327 F04

| Target | Verdict |
|---|---|
| F01 one wave | accept after E1 and G1 |
| F02 frequency and scale | accept |
| F03 several waves | accept after E3; the exact collision result holds |
| F04 self-bound waves | accept |
| F05 D | fails: agree (exact; already met in R327) |
| F05 M | fails within error: agree only as conditional (linearised packet, or R327 W1 on a given flat metric) |
| F05 U | fails: agree (Khan-Penrose; the unit is initial data, as a black hole's mass is) |
| B2 | failed: agree with G2. The "surviving sentence" must be replaced (E2) |

**Weakest step.** M for a purely gravitational packet: no exact solution or gravitational multipole was computed. Not checked here: Pravda et al., the recalled results (Teukolsky, Christodoulou-Klainerman), the distributional curvature on the wave fronts, and a symbolic vacuum identity for Khan-Penrose.
