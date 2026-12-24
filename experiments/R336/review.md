# R336 · Review 1

2026-12-24. Independent reviewer 1. I read ORDER2, R333 F04 with its note, and the R336 plan. I derived the items below before opening NOTES.md, RUN-001.md, check.py and sources.md. The order gave me the form of the history.

## Verdict

| Target | Verdict |
|---|---|
| F01 reconstruction | **OK** |
| F02 history | **OK**, with one GAP (signs rest on quadrature; a proof is given below) |
| F03 potential | **ERROR** in the non-uniqueness sentence; two GAPs (hilltop instability, near-bang shape) |
| F04 ends | **OK**, small wording |
| F05 gate K1 | **Yes**, confirmed. With E1 it must be said that V alone does not fix the history |
| F05 a_max >= 6.9 | **OK** (five steps rechecked by hand) |

## What I derived (agrees with the notes unless said)

- w = -1 + 2y/(1+y), y = (a/a_t)^6. p = rho_f (y-1)/(y+1). u^2 = 2 rho_b y/(1+y)^2. V = rho_b/(1+y)^2 = rho_f^2/rho_b.
- Field density alone in H: V = rho_b sech^4(sqrt(3/2)(phi - phi_0)).
- J = ∫0^amax (Om + G') da/a', with G = Ob a^4/(1+y), Ob = rho_b/3, Om = Omega_m. Radiation drops out.
- One zero of a'^2 for every a_t > 0. For y <= 1/2, a'^2 >= Om/a + (2/3) Ob a^2 - k > 0. For y > 1/2, a'^2 strictly decreases.
- Roots (my own quadrature, a_t): k = 0.0031: 5.84, 6.19, 6.61 for Om = 0.29, 0.315, 0.345. k = 0.001: 9.59, 10.17, 10.86. k = 0.0001: 27.2, 28.9, 30.9. One sign change on a grid over a_t in (1.65, 3000) in all nine cases. The three Om = 0.315 roots equal the table.
- Match with F04 and its note: all items hold at these roots. Field plus Lambda share at a = 0.15 is at most 0.82 per cent over the Om window. From 0.15 to 0.5 the density equals today's. w is within 1e-4 of -1 today. -1 <= w <= 1.
- u = 0 at both ends. u != 0 at the turn, so phi goes on monotonically and does not retrace. V(phi_T + d) = V(phi_T - d), V'(phi_T) = 0, and V is smooth there.
- Closure as output: with total constant zero, J = 0 is <R> = 0. Splitting a constant c into V gives Lambda = -c = kappa<T>/4 exactly when J = 0. The output is consistent.

## Findings

### E1 · ERROR · F03, smoothness

The field can leave the end value at any regular time, not only at a singularity. V extended by rho_b has V' = 0 at phi_b, so phi = phi_b for all t is an exact solution. It is a cosmological constant rho_b of about 2.06. It does not recollapse and does not meet the closure. Near the value, delta'' + 3H delta' = c delta^(1/5) also has delta ~ (t - t1)^(5/2) for any t1.

Replace "Non-uniqueness of solutions from the non-Lipschitz V' can only start at the end points, which are the singularities." with:

"V' is not Lipschitz at the end values, so V and the start at rest do not fix the history. The field may stay at phi_b for ever (a constant, no collapse, closure not met), or leave at any time t1. The history of F02 is one solution among these, the one that leaves at the bang. F04 of R333 asks only for C1, so the potential is allowed. This must be counted in C1."

Add the same point in one sentence to the plain summary: "The potential does not fix this history by itself; the start must also be chosen."

### G1 · GAP · F02, existence (can be closed now)

Replace "The two signs are computed by quadrature (not interval arithmetic)." with the following. Also delete "and the two signs of J, which rest on quadrature" from "Weakest step".

"Both signs are proved. Write J = ∫0^amax (Om + G') da/a', G = Ob a^4/(1+y), Ob = rho_b/3.

**J(2) > 0, for all data in the window.** Put a1 = 2^(1/6)·2 < 2.25. G' >= 0 below a1 and G' <= 0 above. On [a1, 10], a'^2 >= Om/10 - k >= 0.0259, so the negative part there is at most G(a1)/sqrt(0.0259) < 39. For a >= 10, |G'| <= 2·64 Ob/a^3 < 0.1, so Om + G' > 0.19. On [10, 93], a'^2 <= 0.04, and amax >= Om/k >= 93. So the part above 10 is more than 0.19·83/0.2 > 78. Hence J(2) > 39.

**J < 0 for large a_t.** Dust: on [0, a_t], a'^2 >= 0.5. On [a_t, amax], -a d(a'^2)/da >= a'^2 + k >= k, so a'^2 >= k (amax - a)/amax. Hence ∫da/a' <= 2 a_t + 2 amax/sqrt(k), and amax = O(a_t^(3/2)). The positive part of ∫G'/a' is O(a_t^3), since a'^2 >= Ob a^2/3 for y <= 2. On [2 a_t, a_t^(5/4)], -G' >= 1.8 Ob a_t^6/a^3 and a'^2 <= 3 Ob a_t^6/a^4, so -G'/a' >= sqrt(Ob) a_t^3/a. That range gives at most -sqrt(Ob) a_t^3 ln(a_t^(1/4)/2). So J -> -infinity.

J is continuous, so a root exists for every Om, k in the window. The quadrature at a_t = 50 and the roots are controls."

### G2 · GAP · F03, stability

"No static stage" does not mean no instability. On the wall, V'' = -4·(3/2) rho_b = -6 rho_b, so |V''| = 18 H^2 in the constant stage. This is not slow roll. Replace the sentence "There is no static stage, so there is no exponential instability of the Einstein type." with:

"There is no static stage of Einstein type. The wall top is a hilltop with |V''| about 18 H^2. A displacement from the top grows as a^3, so it sets a_t (a_t ~ displacement^(-1/3)). The start at rest near the top is a chosen number for C1. The other instability is at the collapse."

### G3 · GAP · F03, shape near the bang

The sech^4 form needs field dominance. It fails in the radiation and dust stages, where V falls as delta^(6/5) and then delta^(4/3) from the start value. So the exact V has a cusp in V'' at the wall top, and its shape there depends on Om and Om_r. Replace "While the field's density dominates, V = rho_b / cosh^4(sqrt(3/2)(phi - phi_0))." with:

"While the field's density dominates, V is close to rho_b / cosh^4(sqrt(3/2)(phi - phi_0)), with phi_0 a fitted constant. Earlier, during radiation and dust, V is not this function; it was built to give the same rho_f(a) there."

### W1 · WORDING · F02, match

"at the roots below it is at most 4e-5" holds for Om = 0.315. Replace with "at the roots it is at most 5e-5 for Om from 0.29 to 0.345". Add: "The roots move by less than 7 per cent over that window."

### W2 · WORDING · F03, floor

Replace "So the floor must be zero or negative to that accuracy. L = 0 is a choice made here. The closure then fixes a_t." with:

"So the floor must be below 4k^3/C^2. L = 0 is a choice made here, not a result. The closure is one condition on the pair (a_t, L). With L chosen it fixes a_t; with a_t chosen it would fix L. R333 F04 note 2 takes the second view, so C1 must count L or a_t, and say which."

### W3 · WORDING · F04

Replace "the part removed by a cut is of order C a_cut^2" with "with the end term included, the part removed by a cut is C a_cut^2/(2 sqrt(R/3)) (J without the end term changes by order a_cut, and the end term cancels it)". The size at 1e60 stays about 1e-30 or less.

## Negative control of the claim

The history converges only because the field arrives at rest. A potential that is not mirrored leaves a moving field at the collapse, and the integral then grows like the logarithm of the cut (R333 F04 note 4). F04 of R336 says "can be expected" for the repair with a cut. That is correctly marked as not proved. K1 rests on the exact mirror case, which needs no cut.

## Gate K1

**Yes.** One history with a legal C1 single-valued potential meets the match, and J = 0 exists by continuity between two proved signs (G1). It shows the closure is possible. It does not support STO, since V was read off from a(t). E1 does not break the gate, but it must be written down.

## Not checked

Table columns a_max (only through the roots), total time, Gyr and V half-width. The R325 agreement. The R334 estimate of the leftover. The Einstein-stage rate and the n = 8 roots for L. After writing, I ran check.py once: PASS. Omega_r and H0 sources were not opened. No second reviewer's file was read.
