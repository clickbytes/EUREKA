# R335 · The two assumptions of R326

Plan: [PLAN.md](PLAN.md). Sources: [sources.md](sources.md). Check: [check.py](check.py). Run: [RUN-001.md](RUN-001.md). The global closure is not adopted by the STO author. Homogeneous universe only. No novelty claim. Reserved: E-290. Reviewed twice ([review 1](review.md), [review 2](review-2.md)); the fixes are listed under Corrections.

**Plain summary.** Once the density falls to a level set by the slope, the straight slope drives the potential below zero within a time also set by the slope, and after that the expansion can only slow down. This gives a lower limit on the earlier expansion rate and shows that the slow stage is too short to pay the debt. So, in the class and match of R333, the linear potential cannot meet the global closure for any slope and any closed curvature up to 0.0031. The assumptions W and H of R326 are no longer needed, although neither is proved in its old wording. Ferreira and Avelino reported this conclusion first, with analytic estimates and numerics. A side result from review 2 says that, for any potential, a history that closes must grow to more than 23 times today's size (F04).

## Premises that remain

- **Class** (R333 F04). General relativity; closed, homogeneous, isotropic; one expansion from a bang and one collapse; radiation, conserved dust, one canonical scalar; no interaction. Potential V = V0 - g phi. V0 includes Lambda. g > 0 (the sign of phi is free). g = 0 gives no collapse with today's numbers.
- **Match** at a = 1. 0 < eps = -Omega_K <= 0.0031; 0.29 <= Omega_m <= 0.345; Omega_r = 9.2e-5; -1 <= w <= -0.9 for 0.5 <= a <= 1 (w of field plus Lambda).
- **Ends.** Both are cut. The past cut is at a <= 0.001 (using R333 reading 7: the field is below 1 per cent for a < 0.15, so no density above 10^10 times today's occurs at a >= 0.001). The future cut is anywhere in the collapse. The bound is the same for every such pair of cuts, so it also holds for the limit without cuts, whenever that limit exists.

Units: 8 pi G = 1, H0 = 1, k = eps, u = phidot, rho = total density = 3(H^2 + eps/a^2).

## F00 · Equations used

- a'' = -(a/6)(rho_m + 2 rho_r + 2u^2 - 2V).
- H' = -(rho_m + (4/3) rho_r + u^2)/2 + eps/a^2.
- rho' = -3H (rho_m + (4/3) rho_r + u^2). So rho falls while expanding.
- u' = g - 3Hu. At u = 0, u' = g > 0. So u changes sign at most once, from negative to positive.
- rho_phi' = -3H u^2. So before today rho_phi >= its value today.
- Closure with cuts t1, t2: int a (eps - a'^2) dt + [a^2 a'] = 0. The bracket is <= 0, because a' > 0 at t1 and a' < 0 at t2. So it is **necessary** that G >= D, where G is the integral of the positive part of a(eps - a'^2) and D that of the negative part.

## F00b · What today's numbers give

rho_phi today = 3(1 + eps - Omega_m - Omega_r), between 1.964 and 2.14. From the window, u1^2 = (1+w) rho_phi <= 0.215 and V today = (1-w) rho_phi/2 >= 1.86.

Slope. (a^3 u)' = g a^3, so g int_{0.5}^{1} a^2/H da = u(1) - u(0.5)/8. The window bounds rho_phi <= rho_phi(1) a^-0.3, hence H from above, and both u. Result: **g < 2.5** (check.py).

## F01 · The fall lemma (replaces W)

Let t_h be the first time after today with rho <= g/4. Let h = sqrt(g/12) and a_h = a(t_h).

**t_h exists** and lies before the turnaround if g >= 12 eps/a1^2, where a1 is the largest size (at turnaround rho = 3 eps/a1^2). For g >= 0.08 this holds since a1 >= 1. For g < 0.08 see F02.

1. **u > 0 from t_h on.** If u(t_h) <= 0 then u <= 0 since today, so V has only risen: rho >= V >= 1.86, while g/4 < 0.63. This covers a field that starts by rolling up.
2. **H <= h from t_h on.** While expanding, rho <= g/4, so H^2 <= g/12. Afterwards H < 0.
3. So u' >= g - 3hu. Hence u >= min(g s/2, sqrt(g/3)) at time s after t_h.
4. **After tau = g^(-1/2), V <= 0.** At t_h, V <= rho <= g/4. The fall g int_0^tau u ds is at least g^2 tau^2/4 = g/4.
5. From then on u^2 >= g/4 and V <= 0 (u stays positive). So **a'' <= -a g/12**, up to the end. a' only decreases.

The transient and collapse may overlap; a cut before t_h + tau only shortens the sets below.

**Gain.** Suppose no slow time (a'^2 < eps) occurs before t_h (F02). The slow times then lie in:
- the transient, of length g^(-1/2): gain <= eps a1 / sqrt(g);
- later: a' falls monotonically, so dt <= 12 dv/(a g) with v = a'. The factor a cancels: gain <= (12/g) int_{-sqrt eps}^{sqrt eps} (eps - v^2) dv = 16 eps^(3/2)/g.

  **G <= eps a1/sqrt(g) + 16 eps^(3/2)/g.**

**Size.** H <= h from t_h on, so ln a grows by at most h tau up to t_h + tau. If also g >= 24 eps/a^2 after t_h, then from t_h + tau on H' <= -u^2/2 + eps/a^2 <= -g/8 + g/24 = -g/12 while expanding. Since H <= h at t_h + tau, expansion lasts at most sqrt(12/g) more. So ln(a1/a_h) <= h (1 + sqrt 12)/sqrt(g) = 1.289 (rounded up), and **a1 <= 3.63 a_h**. If the turnaround comes before t_h + tau, the bound holds too.

## F02 · Lower limit on the expansion rate (replaces H)

Before t_h, rho > g/4, so H^2 > g/12 - eps/a^2.

**Claim:** H >= sqrt(g/24) from today to t_h, and a'^2 >= eps there.

- **g >= 0.08.** Then eps/a^2 <= 0.0031 <= g/24, so H^2 >= g/24, and a'^2 >= a^2 g/24 >= eps.
- **0 < g < 0.08.** Let t_v be the first time with V = 0.9. It exists: if V > 0.9 for ever, then rho > 0.9 and H^2 > 0.3 - eps > 0 for ever, so there is no turnaround, against the class. Until t_v the universe expands. Before it rho >= 0.9 > g/4 and H^2 >= 0.3 - eps, so H >= 0.54 (no turnaround, t_h is later). Then u <= u1+ e^(-1.62 t) + g/1.62, with u1+ <= 0.464. The fall of V, at least 0.96, is at most g (0.464/1.62 + g t/1.62). So t >= 1.5/g^2 and ln a(t_v) >= 0.8/g^2 >= 125. Beyond that size eps/a^2 is negligible against g/24. So the claim holds, t_h exists, and g >= 24 eps/a^2 there.

So a_h >= a1/3.63 for every g > 0, with no lower limit on g. The limit on H depends on g. Today's data give no positive lower bound on g, so there is no g-free lower limit on H. None is needed.

This is not R326's H as worded (up to a1/2 with a free h). It is the same kind of statement, up to a1/3.63 with h = sqrt(g/24).

## F03 · Result

**Debt.** The past part is at least c' - 0.0001, where

  c' = int_0^1 a (a' - eps/a') da, with a'^2 = Omega_r/a^2 + Omega_m/a + (1 + eps - Omega_m - Omega_r) a^2 - eps.

It uses only rho_phi >= today's value. Its least value on the match box is at Omega_m = 0.29, eps = 0.0031, and is above 0.46. (d a'^2/d Omega_m = 1/a - a^2 >= 0 and d a'^2/d eps = a^2 - 1 <= 0 for a <= 1, and a' - eps/a' grows with a' and falls with eps.) The future part up to t_h is >= 0. With h = sqrt(g/24) and x = a_h - 1:

- g >= 0.08: h^2 >= eps, so the future part is at least h x^2 (x+3)/3 >= h x^2. And G <= 3.63 a_h eps/sqrt(g) + 16 eps^(3/2)/g <= 0.075 + 0.040 x. At g = 0.08, the worst case, D - G >= c' - 0.0001 - 0.075 - 0.040 x + 0.057 x^2 > 0.3.
- g < 0.08: a_h >= e^125. D >= h a_h^3/4, which exceeds G by an enormous factor.

So **D > G in every case**. The closure integral is strictly negative, by a margin that does not depend on the cut, for every pair of cuts with the past one at a <= 0.001 and the future one in the collapse.

**Theorem (under the premises above).** No history with a linear potential meets the global closure and matches today.

**Used and not used.** Not used: W, H, g >= 72 eps/a1^2, any lower limit on g, any assumption on the sign of u today, any property of the collapse beyond a' < 0 at the cut.

**Scope.** One potential. Every value of the constant V0 is covered, negative ones too. It says nothing about curved potentials or shelves. It says nothing about inhomogeneity, interaction, a bounce, or w outside [-1, -0.9]. It does not challenge that a linear potential ends the expansion. It does not touch the local form of O5.

**Ferreira and Avelino** (arXiv:1508.00631). Their abstract: no solution compatible with observations if the scalar field drives both the present acceleration and the collapse, linear potential. They use |w+1| < 0.1 and, per R333, |Omega_k| < 5e-3, with analytic estimates and numerics. The priority for the conclusion is theirs. This run gives an inequality for every history in our box, with any field velocity today that fits the w window (they fix the early velocity by C = 0). Our box has a narrower curvature range (0.0031). We include radiation; they say other fluids would not change their conclusion.

## F04 · Side result: any potential

Found by reviewer 2 ([review-2.md](review-2.md)) after the plan, not a planned target. Rederived here by the author. No novelty claim.

**Premises.** The class of R333 F04 with **any** potential V: GR, closed homogeneous space, one expansion and one collapse, radiation, conserved dust, one canonical scalar, no interaction. Omega_m >= 0.29, eps <= 0.0031. No w window. Cuts: past at a <= 0.001, future in the collapse at a <= a1/2.

**Statement.** A history that meets the closure has **a1 > Omega_m/(4 eps) >= 23** (today = 1).

**Proof.** Suppose a1 <= Omega_m/(4 eps). Here rho + p = rho_m + (4/3) rho_r + u^2 >= 3 Omega_m/a^3.

- *One slow interval.* a'' = -(a/2)(rho + p) + (a'^2 + eps)/a. If a'^2 <= eps then a'' <= -3 Omega_m/(2a^2) + 2 eps/a <= -Omega_m/a^2. So a' can only fall inside the band, and it crosses the band once.
- *Gain.* dt <= a^2 |dv|/Omega_m with v = a', so G <= (4/3) eps^(3/2) a1^3/Omega_m <= 8.0e-4 a1^3.
- *Debt.* On both halves d(rho/3)/da = -(rho + p)/a <= -3 Omega_m/a^4, and rho/3 = eps/a1^2 at a1. So a'^2 >= Omega_m/a - eps - Omega_m a^2/a1^3. For a <= a1/2 this gives a'^2 >= Omega_m/(2a) >= 4 eps. Then abs(a') - eps/abs(a') >= (3/4) abs(a'). The two halves give D >= sqrt(Omega_m/2) ((a1/2)^(3/2) - a_cut^(3/2)) >= 0.134 a1^(3/2).
- D > G because a1^(3/2) <= 23.4^(3/2) < 114 < 0.134/8.0e-4. So the closure fails.

The review wrote 7.9e-4; the value is 7.94e-4, so 8.0e-4 is used. The number 23 stands. The result says nothing about larger a1.

## Corrections

2026-12-24, after [review 1](review.md) and [review 2](review-2.md). Each point was rechecked. No constant of F01 to F03 changed.

1. Error (size step): H' <= -g/8 + eps/a^2 was claimed from t_h. It holds from t_h + tau, where u^2 >= g/4. Paragraph replaced.
2. Gap: the existence of t_v is now argued.
3. Gap: the choice of the least c' is now argued by derivatives, not only sampled.
4. Wording: "every cut" narrowed to the stated pairs of cuts; the past-cut premise cites R333 reading 7.
5. Wording: plain summary and the comparison with Ferreira and Avelino.
6. check.py: one assert was true for every h and tested nothing; replaced. A negative control was added: a closed dust history with a negative constant that does meet the closure.
7. F04 added.

## Weakest step

The lemma is new to this project and has one author so far. The delicate places are the bound u >= min(g s/2, sqrt(g/3)) across the turnaround (it uses H <= h, not |H| <= h) and the small-g branch of F02. On the physics side the premises carry the result: homogeneity over the whole history, and the w window.

## Failed or dropped

- Proving W as worded (one interval with a in [a1/2, a1]): not done. Defining t_h by the density made it unnecessary.
- A first route took t_h as the first slow time and used a_h >= Omega_m/(2 eps) when V >= 0 there. It needed g above about 5e-5 and a separate debt bound. Replaced by the density threshold.
