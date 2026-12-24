# R326 · hostile review · 2026-12-24

**Verdict: conclusion survives, proof as written does not. Fix F03 before recording.**

## Error: the window lemma

The bound "time with |u| > U is at most a1/(2 sqrt(eps))" uses a'' <= -4 eps/a1 there, but ignores that a' can climb back while |u| <= U (a'' <= +4 eps/a1 there). Correct: t_out <= a1/(2 sqrt(eps)) + t_band, so |W| <= a1/(2 sqrt(eps)) + 2 t_band. With g >= 68 eps/a1^2 the constant is 1.17, not 0.84. With 1.17 the check.py assertion FAILS for eps = 0.001, h = 0.1 (margin -0.003 at a1 = 5.98).

Exact fix:
- premise `g >= 72 eps/a1^2` (t_band <= 4U/g <= 0.315 a1/sqrt(eps));
- `|W| <= 1.13 a1/sqrt(eps)`, gain `<= 1.13 sqrt(eps) a1^2`, same constant in the boxed inequality;
- check.py: `K = 1/2 + 2*4*U/72`, `K = mpf('1.13')`, assert `3*2*U < 36`. Replayed in scratch with 1.13: all four (eps, h) cases and the eps = 0.1 negative control pass.

## Other fixes

- F02: at a kinetic crunch (and a kinetic bang) int a(eps - a'^2) -> -infinity logarithmically while B stays finite. So the equality as written fails for every eps: <R> diverges unless the ends are cut off. Say this, state the cutoff assumption, and note that W/H are used only for the cutoff-independent reading (ends dropped, they only hurt).
- Plain summary, "if space is only very slightly closed, the closure condition cannot be met": add "under two unproved assumptions about the history".
- F05: add "or premise W or H fails, or g < 72 eps/a1^2" to the list of ways out.
- KP: "incompatible under two named premises" is fair only with the range attached (eps <= 0.001, homogeneous, present Omega_m = 0.315, classical GR with cut ends). KP give an O(1) estimate and no size of Omega_k, so this does not refute their collapse proof or closure at unspecified curvature. F01 wording was not checked against the paper by this review.

## Numerical control (control, not evidence)

DOP853, matter + field, H = H0 at a = 1 by shooting the initial V; g = 3*lambda in H0^2 M_Pl; I = int a(eps - a'^2) ds from a = 0.001, to a = 0.001 again or a = 3000. Max of I along every run: 0. I never reaches >= 0.

| g | I, eps = 0.001 | eps = 0.01 | eps = 0.1 | end |
|---|---|---|---|---|
| 0.06 | -7.4e9 | -7.5e9 | -8.0e9 | cut at a = 3000 |
| 0.3 | -6.8e9 | -6.9e9 | -7.4e9 | cut at a = 3000 |
| 0.9 (near saturated) | -1.8e5 | -2.2e5 | -1.7e6 | a_max 30-64, integrator stopped late |
| 1.8 | -287 | -299 | -469 | crunch |
| 3.0 | -58 | -59 | -67 | crunch |
| 4.5 | -33 | -33 | -34 | crunch |
| 9 | -24 | -24 | -24 | crunch |

g = 15: no H = H0 solution in the scanned range. Kinetic starts, both signs of phidot (|u| ~ 0.3 to 1 times sqrt(Omega_m) a^-3/2 at a = 0.001; g = 1.8, 4.5; eps = 0.001, 0.1): same I after refitting V; the kick decays. Cut-off values of I depend on the a = 0.001 cut.

So in these runs W and H do not decide the outcome, even at eps = 0.1 where the inequality says nothing.

## Tuned histories

None found (no exhaustive search). A static stage needs density <= 2 eps/a^2 with dust, so a >= Omega_m/(2 eps) (about 160 at eps = 0.001) and V near 1e-7; a linear slope that brings V from 0.7 down that far does not stop there. A past bounce with V >= 0 is excluded for a < 1 (a'^2 >= Omega_m/a - eps > 0). Also u' = g at u = 0, so u changes sign at most once, upward; this helps toward proving W but does not prove it.

## Accepted plain sentences

1. In a homogeneous universe like ours with |Omega_K| <= 0.001, a linear fading potential and the global closure do not fit, provided the turnaround is single and the expansion stays fast until half its final size.
2. This is a conditional inequality, not a proof for all histories.
3. It does not challenge that such a potential ends the expansion.

## Weakest step

The window lemma as written (wrong constant). After the fix: premise H, with h of order sqrt(g) resting on slow-roll scaling; at h = 0.1, eps = 0.001 the margin is small.
