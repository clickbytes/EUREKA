# R337 · The price of the closure

Plan: [PLAN.md](PLAN.md). Sources: [sources.md](sources.md). Check: [check.py](check.py). Run: [RUN-001.md](RUN-001.md). The global closure is not adopted by the STO author; everything is conditional on it. Homogeneous closed universe, class and match of [R333 F04](../R333/NOTES.md). No novelty claim. Reserved: E-292. Reviewed once ([review 1](review.md)); see Corrections. A conclusion about STO needs a second review.

**Plain summary.** Without a cut at the end, the closure needs exact tuning. With a declared cut it does not have to, but the history it then predicts depends on the cut and says nothing about today. In the flat-floor example the closure itself chooses the constant, and today's dark energy is the height of the potential step, which the closure does not give. How close that constant comes to its critical value ranges from not at all (a negative constant, which needs w > 1) to far below one part in a million. All of this assumes a uniform universe, also through a long slow stage near an unstable state.

Units: 8 pi G = 1, H0 = 1, a = 1 today, k = -Omega_K > 0, u = phidot, C = 3 Omega_m, R = 3 Omega_r. X = cut density in units of today's critical density. J = the closure integral of R334 (J = 0 is the closure). G = gain, K = |a^3 u|/sqrt 6 at a moving end.

## F01 · Count (history of R336)

| Number | What it is | Fixed by |
|---|---|---|
| rho_b | height of the walls above the floor (today's dark energy) | match (H0) |
| floor L | total constant | closure (an output; R333 F04 note 2) |
| a_t | where the field rolls | R336 chose it so that the closure returns L = 0; match only asks a_t >= 1.64 |
| n = 6 | shape of the walls | chosen |
| mirror shape and turn at centre | makes the end rest | chosen; see below |
| phi at start, departure time t1 = 0 | where and when the field starts | chosen (the potential does not fix t1) |
| P at the bang = 0 | field at rest | chosen; match needs abs(K_bang) below about 6e-7 (R334 F02) |
| X | cut | chosen; not needed for the exact mirrored history |
| k, Omega_m, Omega_r | the universe | data |

**A correction of the mirror wording (proved here from R334 F03).** With the bang at rest, a finite integral without a cut needs one scalar condition, ∫a^3 V' dt = 0. A mirrored potential is one way to meet it, not a necessary one. The turn at the centre and L = 0 are how this shows up in the mirrored family.

So, without a cut: **two exact conditions** (P_bang = 0 and ∫a^3 V' dt = 0), and the closure then fixes L. Without a cut both are infinitely fine.

## F02 · How finely

Three different tunings.

1. **To have a finite integral (no cut).** P_bang and ∫a^3 V' dt must vanish exactly. Allowed relative error: zero.
2. **To satisfy the closure with a cut.** An end with K != 0 costs (K/6) ln(X a1^6/K^2) + K, where a1 is where the field's motion takes over. At X = 1e60 this is about 23 K, at the Planck density about 46 K. J = 0 is an equality, so it always needs one adjusting number; the constant is that number. The price asks how large a change it can absorb. At a **fixed history length**, K can be paid only if the cost is below the gain: K below about G/23 to G/46 (necessary, not sufficient). In the R336 history G is about 7.3e3 (review 2 of R336, a numerical control), so K below about 160 to 320, or P below about 400 to 800, against the descent value P = 2133. So the two walls would have to cancel to within roughly 20 to 40 per cent. A longer slow stage removes this limit (F03).
3. **To match today.** a_t >= 1.64 (a window). K_bang below about 6e-7. rho_b to the accuracy of today's data (a few per cent). L below 4k^3/C^2, about 4.5e-9, which the closure supplies itself.

Review 2 of R336 found (its numerics, not rerun) that changes of 0.1 per cent in a wall, in k or in Omega_m give J from -380 to -140 at X = 1e60. These are small next to what the constant can supply in F03 (in the example, which has no far wall, J rises by about 1e4 when L goes from 0 to 0.9 of critical). So an estimate: a small positive L restores the closure, and none of these numbers is fine. Cases with J > 0 need negative L; review 2 moved a_t instead. Without a cut all of this is irrelevant: the integral diverges.

These are estimates. The largest relative change of each number in the sense of R333 F04 was not measured. In the flat-floor case it is of order one for changes that keep J(0) < 0.

## F03 · Is the price general? No

**Proposition (proved here).** Premises:

- V is C1, never increases, and is exactly constant (the floor) for phi >= phi_1.
- A history with P_bang = 0 meets the match, and its field passes phi_1 at size a1, before any turn.
- The history from rest, up to the floor, exists for every L in [0, L_c], depends continuously on L (for example V' is Lipschitz along the path and the start is unique), and reaches the floor before any turn.
- The cut density X is stated.
- J < 0 at total constant L = 0.

Then there is an L in (0, L_c) for which J = 0, with one expansion, one turn and one collapse.

On the floor K = a^3 u / sqrt 6 is positive if the field has moved, since d(a^3 u)/dt = -a^3 V' >= 0. K and a1 depend weakly on L; L_c is the first L at which f_L, with its own K(L), has a double zero.

Proof. On the floor V' = 0, so a^3 u is constant for ever, on expansion and on collapse. Then a'^2 = f_L(a) = C/(3a) + R/(3a^2) + K^2/a^4 + L a^2/3 - k. Each term is convex, so f_L is strictly convex for L >= 0. At L = 0 it falls to -k and has one zero. As L rises the zero moves out, until at one value L_c the minimum touches zero (a double zero a_c). For L < L_c the turn is at the first, simple zero. As L goes to L_c the time near a_c grows like ln(1/(L_c - L)). There the integrand a(k - a'^2) tends to a_c k > 0. All other parts stay bounded, and the cut costs do not grow, since K is fixed before the stage and stays bounded in L. So J goes to plus infinity. J is continuous in L by the premise, J(0) < 0, so there is a root. QED.

**Every cut.** The cost of the moving end grows like (K/6) ln X; the rest of J(0) does not depend on X. So J(0) < 0, and a root in (0, L_c), holds for every cut above some density. As X grows the root tends to L_c and the age grows like ln X: there is no cut-free history.

- **No fine tuning of inputs.** The premises are open conditions on V (within "flat floor") and on the data. The floor height is free, because a constant drops out. L is chosen by the equation. No mirror wall is needed. No condition ∫a^3 V' = 0 is needed.
- **J(0) < 0** is exactly the case where the logarithm beats the gain. If J(0) > 0 the root needs L < 0. Then the floor has w > 1 (rho = u^2/2 + L, p = u^2/2 - L), so by R333 F04 note 6 it is not used for a conclusion about STO. Examples (quadrature of review 1, signs rechecked): k = 0.001 with a_t = 2 gives L = -16 L_c; k = 0.0001 with a_t = 10.17 gives L = -6.6 L_c. So the clean case is a one-sided condition on the step and the curvature (K ln X large against the gain). It is an inequality, not a tuning.
- **How long.** Each e-fold of 1 - L/L_c adds about sqrt(k) a_c^2 to J (dust estimate, a_c = C/(2k)): about 7e3 at k = 0.001. So N = ln(L_c/(L_c - L)) is about (cost - gain already there)/(sqrt(k) a_c^2). This is the N of R334 F02. N of a few is enough here, not 30 f with f of order 1: f = K/(sqrt(k) a_c^2) is about 0.1. This holds for this a_t and k. f grows like a_t^3 k^(3/2): at k = 0.0031, or a_t = 20, 1 - L/L_c is about 1e-6 or far smaller, and there the K^2/a^4 term also moves L_c and a_c well away from the dust values.

**Example (quadrature, a control).** Expansion of R336 with a_t = 10.169, k = 0.001, then no second wall: the field runs free on a zero floor. K = 871, L_c = 4.30e-9, a_c about 492. The join is idealized (free field below a = 100 on collapse); an exact class member needs a C1 step to a constant, which changes f by about 1e-8 or less (estimate).

| cut X | J at L = 0 | root: 1 - L/L_c | a_max |
|---|---|---|---|
| 1e60 | -20778 | 0.020 | near 480 |
| 6e122 | -41762 | 0.0010 | near 490 |

The match is that of R336: L is far too small to matter today. The history depends on the cut (gate K0: within limits), but it exists for each cut.

**What the example does not remove.**

- It uses the R336 expansion, so its start is still the cusp with t1 = 0. The exponent 4+6 mix of R336 F06 (not reviewed) has V'(phi_b) not zero and a unique start, and falls like a^-6 late, so it is the natural exact instance; it was not computed here.
- P_bang = 0 (or tiny) is still asked, by the match and by the bang logarithm.
- The floor must be flat over the distance the field travels, sqrt6 K ∫dt/a^3 (a potential that tends to a constant does this approximately; then a^3 u tends to a limit, not computed with a bound).
- The slow stage sits near an unstable static state. In a real universe clumps would grow there. Homogeneity is an assumption, and here a weak one.
- L is the output of the closure, not a dial. It is below 4.5e-9 H0^2, so no observation today sees it; today's dark energy is the step height, which the closure does not give. The history length depends on L strongly and on the cut through ln X. In the local form L would be a tuned number.
- When 1 - L/L_c is tiny, turn or escape is decided by a relative change of that order. A uniform model includes this; a clumpy universe need not. So a small value loads the homogeneity premise.

**Limit of the other side.** If V falls below the floor or keeps a fixed slope (linear potential, R335), the premise fails. If a fine-tuning-free history is wanted without any cut, none of this helps: P_end = 0 is needed.

## F04 · Comparison with the usual fine tuning

The usual problem: one constant, about 1e-122 in Planck units, unstable under quantum corrections.

- The constant part is removed from the tuning: it drops out and the closure returns it (L at most about 4.5e-9 H0^2). The radiative stability of this is sequestering, which is imported.
- The dark energy seen today is then the height rho_b of a potential step above its floor. It is a number of the same size as the old constant, chosen by the match. The closure does not fix it, and nothing here protects it from corrections.
- New items: the position and shape of the step (order one), a field at rest at the bang, curvature, and a cut.

**Verdict: the count of small unexplained numbers is not lowered.** One small number is moved from the constant to the potential step. Counting all choices, the number is raised. What the closure adds is one equation that fixes the floor.

## Failed or dropped

- "The closure needs tuning in every case because of the logarithm": false with a cut (F03).
- "The far wall must mirror the near one": only sufficient (F01).
- A first try at the quadrature returned tiny imaginary parts from rounding at the turn; the real part is used.

## Corrections

2026-12-24, from [review 1](review.md). Signs behind the quoted roots were rechecked with this run's code (cut 6e122 where the review used 1e122). Ages and a_max in the review's table were not rechecked.

1. The summary said the constant is within 2 or 0.1 per cent of critical and that the high price belongs only to the wish for a cut-free answer. That closeness holds for a_t = 10.17 and k = 0.001 only. Other rows: 1 - L/L_c = 0.95 (a_t = 6, 1e60), 1.5e-6 (k = 0.0031, 1e60), below 1e-7 (a_t = 20), and negative L (a_t = 2; k = 0.0001). Summary replaced.
2. F03 proposition: a premise of continuity in L was missing (V is only C1). K > 0 is now derived, not assumed. The every-cut statement was added.
3. F03: J(0) > 0 now says that the root needs L < 0, hence w > 1.
4. F02, F03 wording: the price was not measured; the start without a cusp has a candidate in R336 F06; L is an output and unseen today.

## Weakest step

F03 as physics: it needs a loiter of about 1e5 Hubble times near an unstable static universe to stay uniform. Inside the model: the F02 estimates use review 2's numerics, and the example's join is idealized.
