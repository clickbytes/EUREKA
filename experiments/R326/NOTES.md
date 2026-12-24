# R326 · A fading field, the global closure and a small closed curvature

Plan: [PLAN.md](PLAN.md). Sources: [sources.md](sources.md). Check: [check.py](check.py). The global closure is not adopted by the STO author. Homogeneous universe only. No novelty claim. Reserved: E-281.

**Plain summary.** Range: eps = -Omega_K at most 0.001, a homogeneous universe, ends cut off; the result holds under two unproved assumptions (W and H, F03). In a homogeneous universe like ours with |Omega_K| <= 0.001, a linear fading potential and the global closure do not fit, provided the turnaround is single and the expansion stays fast until half its final size. This is a conditional inequality, not a proof for all histories. It does not challenge that such a potential ends the expansion.

**Verdict.** For eps <= 0.001, present Omega_m = 0.315, classical GR with cut ends: incompatible under premises W and H and g >= 72 eps/a1^2; otherwise open (scaling arguments only). This does not refute Kaloper and Padilla: they give an O(1) estimate and no size for the curvature. The reviewer's numerical control is recorded in [review.md](review.md) as a control only, not as evidence.

## F01 · What Kaloper and Padilla claim (1409.7073v3)

V = m^3 phi, closed FRW, closure <tau> = 0 (their eqs. 8-9). The expansion must stop (proof after eq. 9). With m^3 about M_Pl H0^2 the turnover is at about 1/H_age (eq. 15), after at least an e-fold of acceleration, possibly only O(1) e-folds. "Collapse cannot occur in at least the first 10 billion years"; with the slope saturated "the universe is on the brink of collapse today". No sharper time is given. The closure is met by an O(1) estimate (eq. 17), and they state Omega_k < 0 with no size.

## F02 · Closure and the R325 bound

H0 = 1, 8 pi G = 1, k = eps, u = phidot, V = V0 - g phi:

  H' = -(rho+p)/2 - u^2/2 + eps/a^2,   u' = g - 3 H u.

V0 is absorbed by a shift of phi, so the closure fixes the starting value. It reads

  int a (eps - a'^2) dt = B,   B = -[a^2 a'] >= 0.

At a kinetic crunch (and a kinetic bang) B stays finite (a^2 a' -> -K at the crunch, so B = +K) but the integral of a a'^2 grows as (K/3) ln(1/cut), so int a (eps - a'^2) dt -> -infinity. The equality as written then fails for every eps: <R> diverges unless the ends are cut off. **Assumption: the ends are cut off.** Premises W and H are used only for the reading that does not depend on the cut: the cut end pieces are dropped, and they only make the debt larger. **R325 used only the sign of B. Its lower bound on T stays valid; the end term can only hurt.** The past term does not need the LCDM proxy if dark energy obeys NEC: rho_DE(past) >= today's, so the past debt is c' = 0.483 - O(eps) (check.py).

So T >= about 2900 Gyr (eps <= 0.001) is necessary. Slow roll (scaling only) gives T about 1.7/g^2 in 1/H0, hence g below about 0.1 H0^2 M_Pl. KP's saturated g about 1 gives T of order 1/H0 and fails. T is not sufficient: see F03.

## F03 · Clash

Let a1 be the turnaround size, and W the set of future times with |a'| < sqrt(eps). Only there is the integrand positive.

Premises. **W:** W is one time interval (one turnaround, no bounce) with a in [a1/2, a1]. **H:** H >= h H0 while a goes from 1 to a1/2. Also g >= 72 eps/a1^2.

Window lemma. Put U = sqrt(32 eps)/a1. From a'' = -a[(rho+p)/2 + u^2/2] + (a'^2+eps)/a:
- outside the band (|u| > U): a'' <= -4 eps/a1;
- in the band (|u| <= U): a' can climb back, a'' <= +4 eps/a1. There u' >= g - 34 eps/a1^2 >= g/2, so t_band <= 4U/g <= 0.315 a1/sqrt(eps).

Over W, a' falls by 2 sqrt(eps), so t_out <= a1/(2 sqrt(eps)) + t_band. Hence |W| <= a1/(2 sqrt(eps)) + 2 t_band <= 1.13 a1/sqrt(eps), and the gain int_W a(eps - a'^2) <= 1.13 sqrt(eps) a1^2.

Debt. Past c', plus for a1 >= 2 the expansion cost h((a1/2)^3 - 1)/3 - eps(a1/2 - 1)/h (dropped if negative). Contraction outside W and B only add. So the closure is **impossible** if for every a1 >= 1

  **c' + max(0, h(a1^3/8 - 1)/3 - eps(a1/2 - 1)/h) > 1.13 sqrt(eps) a1^2.**

check.py evaluates this on a grid of a1 (up to 10^7.9; beyond, the cubic term plainly wins): it holds for eps = 0.001 with h = 0.1, 0.5, 1, and for eps = 0.0001 with h = 0.05. At eps = 0.1 it fails, so nothing is excluded there (negative control).

Why near de Sitter growth is fatal: the debt grows as a1^3, the payback as sqrt(eps) a1^2. A long coast at large size would need H about 0 with a nearly still field, but the slope keeps pushing the field (u' = g at H = 0). Matter with NEC only speeds the turn.

## F04 · What a potential would need

It must let the universe stay with a'^2 < eps for a time of order c'/(eps a). That is an almost static stage, with total density below 2 eps/a^2 (H0 = 1) and u^2 of order eps/a^2. It needs V' about 0 there: a flat shelf or a minimum tuned to a value near the curvature term (and such a static point is unstable; standard result, source not opened). A slope that stays nonzero does not give it. No such potential was built or solved here.

## F05 · Verdict for STO

The closure, small closed curvature and a linear fading field do not fit together (conditions above). The ways out: eps is not small, the potential is not linear, the closure is not the global one, premise W or H fails, or g < 72 eps/a1^2. This does not touch KP's collapse proof, only the claim that the closure selects a history like ours when |Omega_K| is small. STO was not edited.

Next: prove premises W and H for the linear potential, or solve the history with the closure to find the smallest eps that works.

## Weakest step

Premise H, and premise W. That H >= h with h of order sqrt(g) until half the turnaround size is a slow-roll scaling estimate, not proved. Very small g (h below 0.1 at eps = 0.001 is not checked; the margin at h = 0.1 is only 0.04) is not covered by the inequality with that h alone; there a1 is expected to be exponentially large (scaling), which only strengthens the clash. Homogeneity is assumed over very long times.

## Failed or dropped

- "T bounds g, so a flat enough slope saves it": fails, a flatter slope gives more growth and more debt.
- A window bound using u' only, with threshold g/(6 delta): it left a time of order 1/g^2 for tiny g; replaced by the threshold U above.

## Corrections

2026-12-24, after [review.md](review.md).

1. **Wrong constant.** The window bound was |W| <= 0.84 a1/sqrt(eps) with g >= 68 eps/a1^2. It ignored that a' can climb back while |u| <= U. With g >= 68 the constant is 1.17, and check.py then fails at eps = 0.001, h = 0.1. Now g >= 72 eps/a1^2 and 1.13. Lemma rechecked by the author.
2. F02: the ends must be cut off; the closure integral diverges otherwise.
3. Plain summary rewritten with the range and the two unproved assumptions.
4. F05: premise failure and small g added to the ways out.
5. Kaloper and Padilla: range attached; no refutation claimed. F01 wording was not checked against the paper by the review.
6. check.py and RUN-001.md updated to the new constant.

## Added 2026-12-24 · Earlier work found later

Ferreira and Avelino (arXiv:1508.00631) studied a linear potential with matter and curvature under global sequestering, and report no solution compatible with observations. The priority for that conclusion is theirs. This run adds an inequality under premises W and H. Found in [R333](../R333/literature.md).
