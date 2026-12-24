# R336 · Working backwards from a history

Plan: [PLAN.md](PLAN.md). Sources: [sources.md](sources.md). Check: [check.py](check.py). Run: [RUN-001.md](RUN-001.md). The global closure is not adopted by the STO author; everything is conditional on it. Homogeneous closed universe, class and match of [R333 F04](../R333/NOTES.md). No novelty claim. Reserved: E-291.

**Plain summary.** There is a history in the allowed class that satisfies the closure and matches today: the field acts as a constant until the universe is about 10 (curvature 0.001) or 6 (curvature 0.0031) times bigger, then fades, and a closed dust universe expands, turns and collapses. No long static stage is needed. The potential was built for this: a symmetric trough with two high walls and a flat floor at zero. Its far wall must mirror the near one exactly, or the collapse ends with a moving field and the integral needs a cut. This shows that the closure is possible, not that it is supported.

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

**Match** (Omega_m = 0.315, Omega_r = 9.2e-5, k up to 0.0031). H(1) = 1 by construction. 1 + w = 2y/(1 + y), increasing in a; at a = 1 it is at most 0.1 if a_t >= 1.64, and at the roots below it is at most 4e-5. Before today the field is a constant to this accuracy: at a = 0.15 its share is under 1 per cent, and from 0.15 to 0.5 its density is today's. u^2 >= 0 and V >= 0, so -1 <= w <= 1 everywhere: the dominant energy condition holds.

**Shape of a(t).** a'^2 ~ R/(3a^2) at the bang (radiation). For a_t < C/(3k) there is exactly one zero a_max of a'^2, and it is simple: zeros need C/(3a) <= k, so a >= C/(3k) > a_t, and there y > 1/2, where a'^2 strictly decreases. So one expansion, one turn, one collapse, no bounce; a_max moves continuously with a_t.

**Existence, by continuity.** For a time-symmetric history with a field at rest at both ends the end term is zero, and the closure is

  J(a_t) = 2 ∫0^amax a (k - a'^2)/a' da = 0.

The integrand is bounded at a = 0 and has an integrable singularity at a_max, so J is continuous in a_t.

- Small a_t = 2: the universe is almost closed dust with a huge turnaround. J > 0. It is within 2 per cent of the pure dust value pi C^2/(18 k^1.5) (4915 at k = 0.001, 888 at k = 0.0031).
- Large a_t = 50: the long constant-density expansion costs far more than dust gains. J < 0.

So some a_t in (2, 50) gives J = 0. The two signs are computed by quadrature (not interval arithmetic). Uniqueness of the root is not claimed.

| k | a_t | a_max | total time 1/H0 | Gyr (1/H0 = 14.51) | V half-width in phi |
|---|---|---|---|---|---|
| 0.0001 | 28.9 | 3264 | 8.8e5 | 1.3e7 | 11.0 |
| 0.001 | 10.17 | 335 | 2.70e4 | 3.9e5 | 8.4 |
| 0.0031 | 6.19 | 111 | 4.85e3 | 7.0e4 | 7.2 |

The last three columns are quadratures made during the run and not asserted by check.py; check.py asserts the roots a_t to 1 per cent and prints a_max. The long time is spent near the turnaround of the dust universe (the slow stage). It agrees with the lower bound of R325.

## F03 · The potential and its stability

**Smoothness.** u > 0 inside the history, so phi is monotone and V(phi) is smooth inside. phi tends to finite values at both ends. At the bang V - rho_b goes like -(phi - phi_b)^(6/5), so V' -> 0 and V is C1 there, not C2; extend it by the constant rho_b. The same holds at the collapse. Non-uniqueness of solutions from the non-Lipschitz V' can only start at the end points, which are the singularities.

**Shape.** Let x be phi measured from its value at the turn. V is even in x. Two flat walls of height rho_b (about 2.06, that is today's dark energy) at x = ±half-width; steep descents; a floor that tends to zero. While the field's density dominates, V = rho_b / cosh^4(sqrt(3/2)(phi - phi_0)). So the field starts on one wall, rolls down (after a ~ a_t), crosses the floor, and climbs the other wall during the collapse.

**Scales.** phi in reduced Planck masses; V in (reduced Planck mass)^2 H0^2; the descent happens over about one Planck unit.

**On the floor** the field is free: u = P/a^3 with P = sqrt(2 rho_b) a_t^3.

**Stability.** There is no static stage, so there is no exponential instability of the Einstein type. The instability is at the collapse. R334 F03: any leftover a^3 u != 0 grows as a kinetic end. The far wall brakes the field to zero only because it mirrors the near wall (that is, ∫a^3 V' dt = 0). Order estimate, not proved: for no kinetic take-over above a density X the leftover must be below about P a_cut with a_cut ~ (Omega_r/X)^(1/4), about 1e-16 at X = 1e60.

**The floor constant.** If the floor is a constant L > 4k^3/C^2 (about 4.5e-9 at k = 0.001, in H0^2 units) and the rest of rho_f is >= 0, then a'^2 > 0 at all a: no collapse. So the floor must be zero or negative to that accuracy. L = 0 is a choice made here. The closure then fixes a_t.

## F04 · The ends and the cut

Both ends are radiation ends with the field at rest: a ~ s^(1/2), a^2 a' -> 0, J converges with no cut. Radiation drops out of the integral; the part removed by a cut is of order C a_cut^2, about 1e-32 at a cut density 1e60 and smaller at the Planck density. So the answer does not depend on the cut in that range.

With a stated cut, a slightly perturbed potential or start (not mirrored) changes the history continuously up to the cut, so a nearby a_t can be expected to restore J = 0 with an end term. This was not proved or computed here. Without a cut the mirror condition is exact.

## F05 · Gate K1, as far as this box goes

**Yes (subject to two reviews):** one history in the class of R333 F04, with its potential, meets the closure and the match. It is not evidence for STO: the potential was read off from the history.

**A necessary size (proved here).** Premises: the class; k <= 0.0031; 0.29 <= Omega_m <= 0.345; rho_f >= 0 up to today. Then **every history that satisfies the closure has a_max >= 6.9.**

1. a'' = aH' + a'^2/a <= (k + a'^2)/a - C/(2a^2) (from F01).
2. Suppose a_max <= C/(8k) (otherwise a_max >= 35 already). Where |a'| <= sqrt(k), a'' <= -C/(4a^2) < 0. So a' crosses the band [sqrt k, -sqrt k] once, downward, and never returns.
3. The band is the only place with a(k - a'^2) > 0. Its gain is ∫ a (k - v^2) dv / |a''| <= 16 a_max^3 k^(3/2)/(3C).
4. The past costs at least ∫0^1 a (q - k/q) da with q = sqrt(0.29/a - k), which is >= 0.356.
5. The end term of the closure can only require ∫a(k - a'^2) dt >= 0. So gain >= cost, and a_max >= 6.9.

So a turn near today's size is excluded. The field cannot help: it only lowers H'.

## For C1 (not the price count)

Tuned or chosen: the mirror symmetry (exact without a cut), the floor constant (<= 4k^3/C^2), a_t (fixed by the closure; today's match only needs a_t >= 1.64). The exponent 6 is the largest with V >= 0 in this family.

## Failed or dropped

- A static slow stage of Einstein type with dust needs u^2 = 2k/a^2 - C/a^3 >= 0, so a >= C/(2k), about 150 or more. It is unstable (rate sqrt(C/(2a^3) + 2u^2)) and not needed.
- A slow stage at a near 1: impossible (F05).
- First try rho_f = L + (rho1 - L)(1 + a_t^-8)/(1 + (a/a_t)^8) with a_t = 2 and L as the parameter. It also works (L about -1e-7 at k = 0.001, -2.9e-6 at k = 0.0031), but V dips to about -rho_b/48, so w > 1. Dropped for the n = 6 family.

## Not covered

Inhomogeneity, black holes and particle production over these times; quantum corrections to the potential; any reason for the mirrored shape.

## Weakest step

Homogeneity through a collapse lasting 1e4 Hubble times or more. Inside the model: the mirror condition, and the two signs of J, which rest on quadrature.
