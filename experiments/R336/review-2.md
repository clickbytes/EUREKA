# R336 · Review 2

2026-12-24. Independent reviewer 2. review.md was not opened. I read the notes before deriving, so this review is not blind.

Control: own Runge-Kutta integration (no scipy in the venv), k = 0.001, a_t = 10.169229, forward from a = 0.02 with the constraint re-imposed away from the turn. V(phi) tabulated from the reconstruction. Scripts are in the session scratchpad, not in the repository. Numerical control only, not a proof. Unperturbed run: a_max 335.15, total time 2.70e4, a^3 u at the end -0.036 (noise floor; the descent has P = 2133), J = -0.03. It reproduces the history.

Verdict: F01 OK. F02 OK as existence of one history. **F03 ERROR** (uniqueness). F04 incomplete. F05 bound proved, not sharp. Gate K1: "a history exists" stands. "The potential produces it" does not, as written.

## E1 · ERROR: the potential does not fix the history

V' = 0 at phi_b (C1). So phi = phi_b, u = 0 solves the field equation for all t: an eternal constant rho_b, no collapse, infinite 4-volume. Near phi_b, V - rho_b = -b z^(6/5), z = phi - phi_b, and z'' + 3Hz' = c z^(1/5) also has z ~ (t - t1)^(5/2) for **any** t1 >= 0. The history of F02 is only the member t1 = 0. Same start data, many futures, at finite H (proved: the static solution; standard leading-order balance: the departure).

Control, field leaving at a = a1 (a kinetic end appears): a1 = 0.02, K = 24; a1 = 0.3, K = 308; a1 = 1, K = 1900. J with a cut at 1e60: -580, -8500, -68000.

Replace in F03 "Non-uniqueness of solutions from the non-Lipschitz V' can only start at the end points, which are the singularities." by:

> **The potential does not fix the history (correction).** V'(phi_b) = 0 and V' is not Lipschitz there. A field at rest at phi_b may stay for ever (no collapse) or leave at any time t1. The history of F02 is the choice t1 = 0. So the potential plus the start do not predict it. This comes from the exponent 6 > 4. For n = 4 the slope at phi_b is finite and nonzero and this problem should disappear (conjecture; the n = 4 history, match and root were not computed).

## E2 · GAP: the collapse is kinetic after almost any change (question 1)

K = |a^3 u|/sqrt 6 at the end. J is cut at total density X (kinetic logarithm of R334 F01 added analytically). Gain G = k∫a dt = 7.3e3.

| Change (V fixed unless said) | K | J at X = 1e60 | J at Planck |
|---|---|---|---|
| none | 0.015 (noise) | -0.3 | -0.7 |
| start phi_b - 1e-3 (on the flat top) | - | no collapse | no collapse |
| start phi_b + 1e-3 | 141 | +940 | -2470 |
| start phi_b + 1e-6 | 286 | -6500 | -1.3e4 |
| a^3 u offset 1e-6 at a = 0.02 | 243 | -2000 | -7900 |
| far wall times 1.001 | 16 | -380 | -760 |
| far wall times 0.999 | 7.9 | -190 | -380 |
| k times 1.001 | 6.1 | -150 | -300 |
| Omega_m + 0.0001 | 6.1 | -140 | -290 |
| floor L = -1e-9 | 234 | -6300 | -1.2e4 |

So the collapse becomes kinetic, J moves by amounts comparable with G, its sign can depend on the cut, and without a cut it diverges.

## E3 · GAP: can the closure be met again (question 2)

With a cut: yes for the small case tried. Far wall times 1.001: a_t times 0.977 gives J = -0.9 at 1e60; at the Planck cut a_t times 0.953 gives J = 44 (near the root, not solved exactly). The needed a_t depends on the cut. For start phi_b + 1e-6, J at the Planck cut changes sign between a_t = 4 and 7. Today's match is untouched (changes act late; a_t >= 1.64). Without a cut: no. One number cannot give both a^3 u = 0 and J = 0.

Replace the second paragraph of F04 by:

> With a stated cut, a small mismatch can be absorbed by moving a_t (numerical control by reviewer 2: far wall times 1.001 needs a_t about 2 per cent lower at a cut of 1e60 and about 5 per cent lower at the Planck cut). The history then has a kinetic collapse and depends on the cut. Without a cut the closure has no meaning unless a^3 u vanishes exactly at the end.

## E4 · GAP: how fine is the mirror tuning (question 3)

Two conditions, not one. (i) V symmetric about a centre phi_c. (ii) The universe turns exactly when phi = phi_c. (ii) depends on the dynamics, so V is tied to k and Omega_m: 0.1 per cent in k or 0.03 per cent in Omega_m, with V fixed, gives K of 6. Without a cut both are exact (infinitely fine). With a cut they are only moderately fine (E3).

Also the floor. In global sequestering the total constant is an output (R333 F04, note 2), not a choice. For a given V the closure picks L. If it picks L other than 0, the turn moves off the centre (L = -1e-9 gives K = 234). So a_t in the potential must itself be such that the closure returns L = 0.

Replace in F03 "L = 0 is a choice made here. The closure then fixes a_t." by:

> The total constant is not chosen in the theory: the closure fixes it. The mirrored history is obtained only for a potential whose a_t is such that the closure returns L = 0, and whose centre is reached exactly at the turn for the actual k and matter content.

Replace in the plain summary "Its far wall must mirror the near one exactly, or the collapse ends with a moving field and the integral needs a cut." by:

> Its far wall must mirror the near one, and the universe must turn exactly when the field is in the middle; so the potential is fitted to the curvature and matter of this universe. Otherwise the collapse ends with a moving field and the integral needs a cut. The potential also does not fix when the field starts to move. This shows that such a history exists, not that the potential predicts it.

(Then drop the old sentence "This shows that the closure is possible, not that it is supported.")

In "For C1" replace "Tuned or chosen: ..." list by: "Tuned or chosen: the mirror symmetry, the turn at the centre (both exact without a cut), the floor, a_t, and the departure time t1 = 0."

## E5 · The bound a_max >= 6.9 (question 4): OK, proved, weak

I checked steps 1 to 5. They hold. In step 2 "never returns" follows from a'' < 0 in the band. It is not sharp. Add after "So a turn near today's size is excluded.":

> The bound is not sharp. It matters only when the dark sector is negative at the turn: a turn needs rho_f = 3k/a^2 - C/a^3 - R/a^4, so histories with rho_f >= 0 throughout have a_max >= C/(3k) >= 93 (proved here). The bound says nothing about how long acceleration lasts: a closed dust universe after today already reaches about 100 without further acceleration. The "10 or 6 times bigger" of this history belongs to this family with L = 0, not to the closure.

## E6 · Earlier work (question 5)

Two WebSearch queries; only the result summaries were seen, no paper opened. Transient acceleration is an established subject (Barrow, Bean, Magueijo astro-ph/0004321; Alcaniz et al. arXiv:0911.1087). Kaloper and Padilla already make acceleration transient under sequestering (R333 literature). Potential reconstruction from a background history is standard (arXiv:2603.14693 is one recent example; the older source is from memory). No hit for this density law, this cosh^-4 potential, or this mirrored history. A bounded search; no novelty claim. Add this paragraph, with its limits, to sources.md, and replace there "No new source was opened. No network access." by "The author run opened no new source. Reviewer 2 ran two web searches (summaries only)."

## E7 · What may be said to the author of STO (question 6)

May be said:

> If space is a uniform closed universe and you take the global closure, then one can write down an expansion history that satisfies it and matches today, with an ordinary scalar field. We obtained the potential by working backwards from that history. It is fitted: it has to mirror itself and be tied to the curvature and matter of the universe, and as built it does not fix when the field starts to move. Small changes make the collapse kinetic, and then the answer depends on where you cut the end. So "no model exists" is too strong for this class, but we have no natural model. Every history with a non-negative dark sector before today that satisfies the closure grows at least 6.9 times beyond today's size (at curvature up to 0.0031).

Must not be said: that STO or the closure is supported or confirmed; that acceleration must end at 6 or 10 times today's size; that the potential predicts the history; that the result is stable, generic or new; anything about non-uniform space or black holes.

## Weakest step

Of this review: the control is a home-made integrator with an interpolated potential; sizes are good to the figures shown at best, and the two restoring values of a_t are one point each. Of R336: the potential as a predictive object (E1, E4).
