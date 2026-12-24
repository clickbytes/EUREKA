# R335 · Review 1 (hostile)

2026-12-24. Object: NOTES.md F00 to F03, check.py, RUN-001.md. As ordered, I read the notes before deriving, so this is a line-by-line rederivation and not a blind one. review-2.md was not opened. `experiments/R335/check.py` was run: PASS (g_max 2.195, c' 0.4725, margin 0.391).

## Verdict

**Theorem**, under the premises listed in NOTES.md. No constant changes. No step that carries the result is false. One sentence in the size step is false as written (E1), and the next sentence already uses the right range. Two arguments need a line each (G1, G2). One scope word is too wide (W1).

## Findings

### F00, F00b · OK
- Closed case, 8 pi G = 1, H0 = 1: rho = 3(H^2 + eps/a^2), so rho = 3(1 + eps) today and rho_i = 3 Omega_i. Signs of a'', H', rho', u', rho_phi' are right.
- Closure: a^3 R = 6 (d(a^2 a')/dt - a a'^2 + eps a). Hence integral/6 = G - D + [a^2 a'], and the bracket is negative for a cut in expansion and a cut in collapse. D > G is enough.
- rho_phi today is in [1.964, 2.14], u1^2 <= 0.214, V >= 1.866. (a^3 u)' = g a^3 gives the slope identity; g < 2.195.

### F01 · lemma OK
- t_h: today rho > 3 > g/4. At the turnaround rho = 3 eps/a1^2, and a1 >= 1.
- u > 0: if u(t_h) <= 0 then u <= 0 on [today, t_h], so rho >= V(t_h) >= 1.86 > g/4. This covers a field rolling up today (u1 < 0).
- H <= h: rho falls in expansion, H < 0 afterwards. Only H <= h is used. H need not be monotone and |H| may be large in the collapse.
- u bound: u' >= g - 3 h u because u > 0. The solution from 0 is 2 sqrt(g/3) (1 - e^(-3 h s)). Up to sqrt(g/3) its slope is at least g - 3 h sqrt(g/3) = g/2. Correct across the turnaround.
- At tau = g^(-1/2): g tau/2 = 0.5 sqrt g < 0.577 sqrt g, so the linear branch holds. The fall of V is at least g^2 tau^2/4 = g/4 >= V(t_h).
- a'' <= -(a/6)(2u^2) <= -a g/12. The curvature does not enter a''. Matter and radiation only make it more negative.
- A crunch before t_h + tau, or a cut there, only shortens the slow sets.
- Gain: dt <= 12 |dv|/(a g), integral of (eps - v^2) = (4/3) eps^(3/2), so 16 eps^(3/2)/g. Correct. a' is strictly decreasing, so each v occurs once.

### E1 · ERROR (local) · Size
"If also g >= 24 eps/a^2 after t_h, then H' <= -g/8 + eps/a^2" is false on [t_h, t_h + tau]. There u may be near 0 and rho_m near 0, and then H' is near +eps/a^2 > 0. The bound needs u^2 >= g/4, which holds from t_h + tau. The final bound is unaffected.

Replace the paragraph with:

> **Size.** H <= h from t_h on, so ln a grows by at most h tau up to t_h + tau. If also g >= 24 eps/a^2 after t_h, then from t_h + tau on H' <= -u^2/2 + eps/a^2 <= -g/8 + g/24 = -g/12 while expanding. Since H <= h at t_h + tau, expansion lasts at most sqrt(12/g) more. So ln(a1/a_h) <= h (1 + sqrt 12)/sqrt(g) = 1.289 (rounded up), and **a1 <= 3.63 a_h**. If the turnaround comes before t_h + tau, the bound holds too.

### F02 · OK, with one missing line (G1)
- g >= 0.08: eps <= 0.0031 <= g/24 = 0.00333 and a >= 1. Correct.
- g < 0.08: H^2 >= 0.3 - eps gives H >= 0.544 and 3H >= 1.62. The comparison bound on u holds also while u < 0, because the bound is positive. From 0.96 <= g (0.2865 + 0.381 g t): t g^2 >= (0.96 - 0.023) 1.62 = 1.518. So ln a >= 0.81/g^2 >= 126. Correct.
- After t_v: e^(-1.6/g^2)/g grows with g, so the worst case is g = 0.08. H^2 > g/24 then holds by continuity up to t_h.

**G1 · GAP.** The existence of t_v is used and not argued. Insert after "Let t_v be the first time with V = 0.9.":

> It exists: if V > 0.9 for ever, then rho > 0.9 and H^2 > 0.3 - eps > 0 for ever, so there is no turnaround, against the class. Until t_v the universe expands.

### F03 · OK, with one missing line (G2)
- Past: a' - eps/a' grows with a', and rho_phi >= today's value, so the lower bound is right. The piece below a = 0.001 is about 2e-5 < 0.0001.
- g >= 0.08: a (a h - eps/(a h)) integrates to h (a_h^3 - 1)/3 - eps x/h >= h x^2 (x+3)/3, using h^2 >= eps. At g = 0.08: gain <= 0.0743 + 0.0398 x, h = 0.0577. The minimum of D - G is 0.39.
- g < 0.08: h^2 < eps is possible here, so the h x^2 bound is not used. D >= h a_h^3/4 holds because a_h >= e^125 makes h a_h^3/12 far larger than h/3 + eps a_h/h (h^2 = g/24, and e^(1.6/g^2) beats 1/g). The ratio D/G grows as g falls or eps falls.

**G2 · GAP (small).** check.py only samples the claim that c' is least at Omega_m = 0.29 and eps = 0.0031. Insert after "above 0.46":

> (d a'^2/d Omega_m = 1/a - a^2 >= 0 and d a'^2/d eps = a^2 - 1 <= 0 for a <= 1, and a' - eps/a' grows with a' and falls with eps.)

### W1 · WORDING · cuts
"strictly negative for every cut" is wider than what is proved. Replace with:

> The closure integral is strictly negative, by a margin that does not depend on the cut, for every pair of cuts with the past one at a <= 0.001 and the future one in the collapse.

In "Premises that remain", replace "with the field negligible there" with "using R333 reading 7: the field is below 1 per cent for a < 0.15, so no density above 10^10 times today's occurs at a >= 0.001".

### check.py · WORDING
The assert `G - 3*h*(G/(6*h)) - G/2 == 0` is true for every h and tests nothing. Replace it with `assert sp.simplify(G - 3*h*sp.sqrt(G/3) - G/2) == 0`. The negative control only shows that the bound can fail at large eps; no history is built there.

## Attacks tried

| Case | Result |
|---|---|
| g -> 0 | a_h >= e^(0.8/g^2); D beats G by more as g falls. Holds. |
| g at the window limit (about 2.2; up to 2.5) | g/4 < 0.63 < 1.86; tau about 0.67; gain about 0.008 a_h. Holds. |
| u1 = -0.463 today | u turns once; u(t_h) > 0 by the energy argument. Holds. |
| eps = 0.0031, g = 0.08 | Tightest case. 0.00310 <= 0.00333, D - G >= 0.39. Holds. |
| H not monotone (H' > 0 where eps/a^2 dominates) | Only rho falling and H <= h are used. Only E1 is touched. |
| Crunch inside the transient | Slow sets get shorter. Holds. |

## Weakest step

On the mathematics, the small-g branch: it is short and needs G1. On the physics, the premises (homogeneity over the whole history and the w window). The review does not test those, nor the comparison with Ferreira and Avelino (paper not opened).
