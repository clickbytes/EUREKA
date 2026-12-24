# R336 · Working backwards from a history

Plan: [PLAN.md](PLAN.md). Sources: [sources.md](sources.md). Check: [check.py](check.py). Run: [RUN-001.md](RUN-001.md). The global closure is not adopted by the STO author; everything is conditional on it. Homogeneous closed universe, class and match of [R333 F04](../R333/NOTES.md). No novelty claim. Reserved: E-291.

**Plain summary.** A history in the allowed class satisfies the closure and matches today: the field acts as a constant until the universe is some 6 to 10 times bigger, fades, and a closed dust universe turns and collapses. The potential was read off from this history: it must mirror itself and the universe must turn exactly when the field is in the middle, or the collapse is kinetic and the integral needs a cut. As first built (exponent 6) the potential does not even fix when the field starts to move. A follow-up after the plan shows that exponent 4 cannot close, and that a mix of 4 and 6 closes and has no static start. This shows that such a history exists, not that a potential predicts it.

Units: 8 pi G = 1, H0 = 1, a = 1 today, k = -Omega_K > 0, u = phidot. V includes the constant Lambda. rho_f = u^2/2 + V. C = 3 Omega_m, R = 3 Omega_r.

## F01 · Reconstruction (proved here; standard algebra)

For any smooth a(t) > 0:

  u^2 = 2(k/a^2 - H') - C/a^3 - (4/3)R/a^4,
  V = H' + 3H^2 + 2k/a^2 - (C/a^3 + (2/3)R/a^4)/2.

The field is canonical exactly when the first line is >= 0. It implies H' <= k/a^2 - C/(2a^3). If u > 0 everywhere then phi is monotone, so V(phi) is single-valued.

A shortcut: choose u = F(a), a positive smooth function. Then d rho_f/da = -3F^2/a on expansion and on collapse. So rho_f is a function of a alone, the history is time-symmetric, and

  a'^2 = C/(3a) + R/(3a^2) + a^2 rho_f(a)/3 - k.

Conversely, any decreasing rho_f(a) gives F^2 = -(a/3) d rho_f/da.

## F02 · A history

**Choice.** One analytic formula, no joins:

  **rho_f(a) = rho_b / (1 + (a/a_t)^6)**, with rho_b = 3(1 + k - Omega_m - Omega_r)(1 + a_t^-6).

So u = F = sqrt(2 rho_b y)/(1 + y) with y = (a/a_t)^6, and **V = rho_b/(1 + y)^2 >= 0**. The total constant is zero (V -> 0 where y is large). One free number: a_t.

**Match** (Omega_m = 0.315, Omega_r = 9.2e-5, k up to 0.0031). H(1) = 1 by construction. 1 + w = 2y/(1 + y), increasing in a; at a = 1 it is at most 0.1 if a_t >= 1.64, and at the roots it is at most 5e-5 for Omega_m from 0.29 to 0.345. Before today the field is a constant to this accuracy: at a = 0.15 its share is under 1 per cent, and from 0.15 to 0.5 its density is today's. u^2 >= 0 and V >= 0, so -1 <= w <= 1 everywhere: the dominant energy condition holds.

**Shape of a(t).** a'^2 ~ R/(3a^2) at the bang (radiation). For a_t < C/(3k) there is exactly one zero a_max of a'^2, and it is simple: zeros need C/(3a) <= k, so a >= C/(3k) > a_t, and there y > 1/2, where a'^2 strictly decreases. So one expansion, one turn, one collapse, no bounce; a_max moves continuously with a_t.

**Existence, by continuity.** For a time-symmetric history with a field at rest at both ends the end term is zero, and the closure is

  J(a_t) = 2 ∫0^amax a (k - a'^2)/a' da = 0.

J is continuous in a_t (bounded integrand at a = 0, integrable at the simple zero a_max).

**Same J, other form** (parts, the end term being zero; radiation drops out): J = ∫0^amax (Om + G') da/a', with G = Ob a^4/(1+y), Ob = rho_b/3, Om = Omega_m.

**Both signs are proved** (argument of review 1, rechecked), for all Om, k in the window.

- **J(2) > 0.** G' >= 0 below a1 = 2^(1/6) 2 < 2.25 and G' <= 0 above. On [a1, 10], a'^2 >= Om/10 - k >= 0.0259, so the negative part there is at most G(a1)/sqrt(0.0259) < 39. For a >= 10, abs(G') <= 128 Ob/a^3 < 0.1, so Om + G' > 0.19. On [10, 93], a'^2 <= 0.04, and a_max >= Om/k >= 93. So the part above 10 is more than 0.19·83/0.2 > 78. Hence J(2) > 39.
- **J < 0 for large a_t.** On [0, a_t], a'^2 >= 0.5. On [a_t, a_max], -a d(a'^2)/da >= a'^2 + k >= k, so a'^2 >= k(a_max - a)/a_max and ∫da/a' <= 2a_t + 2a_max/sqrt(k), with a_max = O(a_t^(3/2)). The positive part of ∫G'/a' is O(a_t^3) (there a'^2 >= Ob a^2/4). On [2a_t, a_t^(5/4)], -G' >= 1.8 Ob a_t^6/a^3 and a'^2 <= 3 Ob a_t^6/a^4, so -G'/a' >= sqrt(Ob) a_t^3/a. That range gives at most -sqrt(Ob) a_t^3 ln(a_t^(1/4)/2). So J -> -infinity.

So a root exists. Uniqueness of the root is not claimed. The values at a_t = 50 and the roots are quadrature controls. For Om = 0.29 to 0.345 the roots are 5.84 to 6.61 (k = 0.0031), 9.59 to 10.86 (k = 0.001), 27.2 to 30.9 (k = 0.0001).

| k | a_t | a_max | total time 1/H0 | Gyr (1/H0 = 14.51) | V half-width in phi |
|---|---|---|---|---|---|
| 0.0001 | 28.9 | 3264 | 8.8e5 | 1.3e7 | 11.0 |
| 0.001 | 10.17 | 335 | 2.70e4 | 3.9e5 | 8.4 |
| 0.0031 | 6.19 | 111 | 4.85e3 | 7.0e4 | 7.2 |

The last three columns are quadratures made during the run and not asserted by check.py; check.py asserts the roots a_t to 1 per cent and prints a_max. The long time is spent near the turnaround of the dust universe (the slow stage). It agrees with the lower bound of R325.

## F03 · The potential and its stability

**Smoothness.** u > 0 inside the history, so phi is monotone and V(phi) is smooth inside. phi tends to finite values phi_b, phi_e at the ends. There V - rho_b goes like -(phi - phi_b)^(6/5), so V' = 0 and V is C1, not C2. Extend V by the constant rho_b.

**The potential does not fix the history (correction).** phi = phi_b, u = 0 solves the field equation for all t (proved): an eternal constant rho_b, no collapse, closure not met. V' is not Lipschitz there, and by leading-order balance the field may also leave at any time t1, as (t - t1)^(5/2) (standard, not proved here). F02 is the member t1 = 0. So the potential plus a start at rest does not predict it. F04 of R333 asks only for C1, so the potential is allowed. This must be counted in C1.

**Shape.** Let x be phi measured from its value at the turn. V is even in x. Two flat walls of height rho_b (about 2.06, that is today's dark energy) at x = ±half-width; steep descents; a floor that tends to zero. While the field's density dominates, V is close to rho_b / cosh^4(sqrt(3/2)(phi - phi_0)), phi_0 a fitted constant. During radiation and dust V is not this function; there it was built to give the same rho_f(a). So the field starts on one wall, rolls down (after a ~ a_t), crosses the floor, and climbs the other wall during the collapse.

**Scales.** phi in reduced Planck masses; V in (reduced Planck mass)^2 H0^2; the descent happens over about one Planck unit.

**On the floor** the field is free: u = P/a^3 with P = sqrt(2 rho_b) a_t^3.

**Stability.** There is no static stage of Einstein type. The wall top is a hilltop: in the constant stage, fitted form, abs(V'') is about 6 rho_b = 18 H^2, not slow roll, and a displacement grows as a^3. So the start near the top is a chosen number.

**The collapse end** (correction: two conditions, not one). (i) V is symmetric about a centre phi_c. (ii) The universe turns exactly when phi = phi_c. Condition (ii) depends on the dynamics, so V is tied to k and Omega_m. These are how this construction gets ∫a^3 V' dt = 0. Without a cut both are exact. Numerical control of review 2 (not rerun here): with V fixed, changing k by 0.1 per cent or Omega_m by 0.0001 makes the collapse kinetic (K about 6), and J moves by amounts comparable with the gain.

**The floor constant.** The total constant is not chosen in the theory: the closure fixes it (R333 F04, note 2). The mirrored history appears only for a potential whose a_t is such that the closure returns a floor L = 0. Review 2's control: L = -1e-9 gives a kinetic collapse. A floor L > 4k^3/C^2 (about 4.5e-9 at k = 0.001) with the rest of rho_f >= 0 forbids any collapse.

## F04 · The ends and the cut

Both ends are radiation ends with the field at rest: a ~ s^(1/2), a^2 a' -> 0, J converges with no cut. With the end term included, removing a < a_cut at both ends changes J by about Om a_cut^2/(2 sqrt(Omega_r)), about 1e-30 at a cut density 1e60. So the mirrored history does not depend on the cut.

With a stated cut, a small mismatch can be absorbed by moving a_t (numerical control of review 2, not rerun: far wall times 1.001 needs a_t about 2 per cent lower at a cut of 1e60 and about 5 per cent lower at the Planck cut). The history then has a kinetic collapse and depends on the cut. Without a cut the closure has no meaning unless a^3 u vanishes exactly at the end.

## F05 · Gate K1, as far as this box goes

**Yes (existence; both reviews agree):** one history in the class of R333 F04, with a potential that allows it, meets the closure and the match. "The potential produces it" does not follow (F03). It is not evidence for STO: the potential was read off from the history.

**Necessary sizes.**

- **Main bound** ([R335 F04](../R335/NOTES.md), any potential, no sign condition on the field): a history of the class that closes has **a_max > Omega_m/(4k) >= 23**. Premises there: k <= 0.0031, Omega_m >= 0.29, past cut at a <= 0.001, future cut in the collapse at a <= a_max/2.
- **Non-negative dark sector** (rederived; needs rho_f >= 0 at the turn, not even the closure): at the turn k = Om/a + Or/a^2 + a^2 rho_f/3 >= Om/a, so **a_max >= Om/k >= 93**.
- Earlier here: a_max >= 6.9 with rho_f >= 0 up to today. Superseded by both lines above; its proof (band crossed once, gain <= 16 a_max^3 k^(3/2)/(3C), past cost >= 0.356) stands.

None of these says how long acceleration lasts. "6 to 10 times bigger" belongs to this family with floor 0, not to the closure.

**What may be said to the author of STO** (wording of review 2, numbers updated). If space is a uniform closed universe and one takes the global closure, one can write down a history with an ordinary scalar field that satisfies it and matches today. The potential was obtained by working backwards and is fitted. So "no model exists" is too strong for this class, but we have no natural model. Not to be said: that STO or the closure is supported, that acceleration must end at a given size, that the result is stable, generic or new, or anything about non-uniform space.

## F06 · Exponent 4, and a mix (after the plan, not reviewed)

Idea of review 2: rho_f = rho_b/(1 + (a/a_t)^4).

1. u^2 = (4/3) rho_b y/(1+y)^2, V = rho_b (1 + y/3)/(1+y)^2 >= 0, w <= 1/3. Near a = 0 radiation gives phi - phi_b ~ a^4, so V'(phi_b) = -(10/sqrt 3) sqrt(rho_b Omega_r)/a_t^2, finite and not zero. So there is no static solution at phi_b. The regular start is unique: V'' = O((phi - phi_b)^(-3/4)) = O(t^(-3/2)), so for two solutions abs(delta') <= c t^(-1/2) sup abs(delta), hence delta = 0 near t = 0 (proved). Without radiation V' would vanish again.
2. **But the closure has no root (proved).** G = Ob a^4/(1+y) only increases, so J = ∫(Om + G') da/a' > 0 for every a_t.
3. This is general: R = rho_dust + rho_f - 3p_f. With rho_f >= 0 and w <= 1/3 everywhere, R > 0 and <R> = 0 is impossible. **A history that closes needs w > 1/3 somewhere, or rho_f < 0** (proved, from the trace).
4. With a negative floor as second parameter, exponent 4 can be expected to close (a small a_max gives J < 0), but then V < 0 and w > 1 where rho_f passes zero. Not computed.
5. **A mix works** (my follow-up): rho_f = rho_b/(1 + y4 + y6), yn = (a/a_t)^n. Then u^2 = rho_b (4 y4 + 6 y6)/(3 D^2), V = rho_b (1 + y4/3)/D^2 >= 0 with D = 1 + y4 + y6, -1 <= w <= 1. Near the bang it is the exponent-4 case, so V'(phi_b) != 0. Late it falls as a^-6. J(2) > 0 and J(50) < 0 by quadrature (not proved), roots a_t ~ 10.39 (k = 0.001, a_max 337) and 6.36 (k = 0.0031, a_max 112), Omega_m = 0.315. 1 + w at a = 1 is about 1e-3 or less. The mirror conditions, the floor and the collapse tuning remain.

## For C1 (not the price count)

Tuned or chosen: the mirror symmetry and the turn at the centre (both exact without a cut), the floor, a_t, and for exponent 6 the departure time t1 = 0. The mix of F06 removes only the last one.

## Failed or dropped

- A static slow stage of Einstein type with dust needs u^2 = 2k/a^2 - C/a^3 >= 0, so a >= C/(2k), about 150 or more. It is unstable (rate sqrt(C/(2a^3) + 2u^2)) and not needed.
- A slow stage at a near 1: impossible (F05).
- First try rho_f = L + (rho1 - L)(1 + a_t^-8)/(1 + (a/a_t)^8) with a_t = 2 and L as the parameter. It also works (L about -1e-7 at k = 0.001, -2.9e-6 at k = 0.0031), but V dips to about -rho_b/48, so w > 1. Dropped for the n = 6 family.

## Not covered

Inhomogeneity, black holes and particle production over these times; quantum corrections to the potential; any reason for the mirrored shape.

## Weakest step

The potential as a predictive object: it is fitted to the curvature and matter of this universe (mirror, turn, floor). Outside the model: homogeneity through a collapse lasting 1e4 Hubble times or more.

## Corrections

2026-12-24, after [review 1](review.md) and [review 2](review-2.md). Old statements named.

1. **Error.** "Non-uniqueness of solutions from the non-Lipschitz V' can only start at the end points, which are the singularities." False: the field may rest at phi_b for ever or leave at any time. Replaced in F03; plain summary changed.
2. "The two signs are computed by quadrature (not interval arithmetic)." Both signs are now proved (F02).
3. "There is no static stage, so there is no exponential instability of the Einstein type." Now says that the wall top is a hilltop.
4. "While the field's density dominates, V = rho_b / cosh^4(...)." It is an approximation.
5. "The far wall brakes the field to zero only because it mirrors the near wall." There are two conditions.
6. "L = 0 is a choice made here. The closure then fixes a_t." In the theory the closure fixes the floor.
7. "the part removed by a cut is of order C a_cut^2, about 1e-32". Now Om a_cut^2/(2 sqrt(Omega_r)) for both ends, about 1e-30. Review 1 wrote C a_cut^2/(2 sqrt(R/3)); with C = 3 Om, R/3 = Omega_r I get one third of that.
8. "With a stated cut ... a nearby a_t can be expected to restore J = 0. This was not proved or computed here." Still not proved; review 2's numerical control added.
9. "every history that satisfies the closure has a_max >= 6.9" is no longer the main bound.
10. "at the roots below it is at most 4e-5" now covers the Omega_m window (5e-5).
11. "It is not evidence for STO" stands. "This shows that the closure is possible" now reads: such a history exists; no potential is shown to predict it.
