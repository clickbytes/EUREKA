# R335 review 2

Independent reviewer 2. 2026-12-24. review.md was not opened.

**Order of work.** I read the brief, R333 F04 with its note and PLAN.md, then built my own argument and ran a control before opening NOTES.md. My own argument did **not** prove the case for every slope. So the agreement below on the full result is a check of the notes, not a second derivation.

## Verdicts

| Target | Verdict |
|---|---|
| F01 (fall lemma in place of W) | OK. Every step re-derived by hand. W as worded stays unproved, as the notes say. |
| F02 (lower limit on H) | OK. Both branches hold. |
| F03 (linear potential cannot close) | OK for every slope that fits the match, under the listed premises. Wording changes below. |

No ERROR and no GAP found.

## My own argument (written before the notes)

It covers any potential, but only a largest size a1 <= 23 (today = 1). H0 = 1, 8 pi G = 1.

- Closure: int a (eps - a'^2) dt + [a^2 a'] = 0. The bracket is negative at any cut with expansion at the start and collapse at the end.
- a'' = -(a/2)(rho + p) + (a'^2 + eps)/a, and rho + p >= 3 Omega_m / a^3 for a canonical scalar.
- **Slow stage.** If a <= Omega_m/(4 eps) (about 23) and a'^2 <= eps, then a'' <= -Omega_m/a^2. So there is one slow interval. Gain <= (4/3) eps^(3/2) a1^3 / Omega_m <= 7.9e-4 a1^3.
- **Debt.** With y = a'^2 + eps the same identity gives d(y/a^2)/da <= -3 Omega_m/a^4, in both halves. So a'^2 >= Omega_m/a - eps - Omega_m a^2/a1^3. For a <= a1/2 this gives a'^2 >= Omega_m/(2a) >= 4 eps. Debt over a <= a1/2, both halves, is at least sqrt(Omega_m/2) (a1/2)^(3/2) >= 0.134 a1^(3/2).
- Debt exceeds gain for every a1 <= 23. Premises: Omega_m >= 0.29, eps <= 0.0031, cuts denser than the state at a1/2. No w window, no potential shape.

This is a side result for the coordinator. It has had no other check. For larger a1 the matter term is too weak and the field velocity is needed. I had only a heuristic there: a slope small enough to allow loitering cannot bring the potential down in time. The notes' density threshold rho = g/4 closes exactly this.

## Control (not evidence)

scipy is in the system python but not in the project venv; I used a small RK4 of my own, the ordinary equations, cuts at density 1e5 to 1e6, sizes stopped at 300. Grid: eps = 0.0031 and 0.0005, Omega_m = 0.29 and 0.345, u today in {-0.4, -0.2, 0, 0.2, 0.4}, g from 0.32 to 100 (14 points).

- No history that matched w and collapsed had a positive integral. The closest was about -192 (g = 1.58, u = 0.4, a1 = 4.0).
- Matched collapsing histories had a1 from about 4 to above 700. Smaller slope gave larger a1 and a far more negative integral.
- Positive values appeared only in runs stopped at large size while still expanding. Those are not closure integrals.

## Check of the notes

Agreement with my argument: the closure form and the sign of the bracket; the split into gain and debt; debt collected before the slow stage; the bound on gain through a lower limit on |a''| in the slow stage. The difference: they take |a''| from the field velocity (a g/12), I took it from matter. Theirs works at large size.

Points checked and found right:

- u changes sign only once, and the uphill case is removed by V >= 1.86 > g/4.
- u >= min(g s/2, sqrt(g/3)) needs only H <= h and u > 0, so it survives the turnaround.
- V falls by at least g/4 in the time g^(-1/2); then a'' <= -a g/12.
- Gain: the factor a cancels in the later part. eps a1/sqrt(g) + 16 eps^(3/2)/g.
- ln(a1/a_h) <= 1.289.
- Small slope: t_v >= 1.5/g^2, ln a >= 125.
- F03 arithmetic at g = 0.08: margin about 0.39. I recomputed c' = 0.4725 with separate code.
- check.py ran and ends with PASS R335. It tests identities and constants, not the logic of the lemma.

**"For every slope".** Justified. g -> -g is a relabelling of phi. g = 0 gives no collapse. Large slopes fail the match (g < 2.5). Small slopes are covered by the second branch of F02, with no lower limit on g.

**Premises.** I found no hidden one that changes the result. Three are used quietly and are all inside the class: a turnaround exists (needed for a1 and for t_h); a' > 0 at all times before today (no earlier bounce); matter density is non-negative in rho >= V. The past cut at a <= 0.001 rests on the R333 rule that the field is below 1 per cent for a < 0.15; a cut denser than 1e10 then does lie below a = 0.001.

## Ferreira and Avelino (arXiv:1508.00631v2, opened)

Read: the whole text via pdftotext. The SHA-256 matches sources.md. They use matter, curvature and the field; |w+1| < 0.1 and |Omega_k| < 5e-3; an estimate at the turnover plus numerics with density cuts. They state that other fluids with -1/3 < w < 1 give the same conclusion. They set the constant C = 0, so the early field velocity is fixed. The priority is credited fairly.

- WORDING, F03, "Ferreira and Avelino". Replace "This run gives an inequality for every history in our box. Our box has a narrower curvature range (0.0031) and includes radiation." with: "This run gives an inequality for every history in our box, with any field velocity today that fits the w window (they fix the early velocity by C = 0). Our box has a narrower curvature range (0.0031). We include radiation; they say other fluids would not change their conclusion."
- WORDING, same paragraph. "Their abstract: no solution compatible with observations if the scalar field drives both..." is correct. "with analytic estimates and numerics" is correct.
- WORDING, plain summary, first sentence. "Within a short time" is not short for a small slope (the time is g^(-1/2)). Replace with: "Once the density falls to a level set by the slope, the straight slope drives the potential below zero within a time also set by the slope, and after that the expansion can only slow down."
- WORDING, header. "Not yet reviewed" should be updated by the author after adjudication.

## Weakest step

The physics premises, not the mathematics: exact homogeneity over the whole history and the w window. In the mathematics the most delicate place is the small-slope branch, which rests on V falling from 1.86 to 0.9 taking at least 1.5/g^2. I found it correct. My side result for a1 above 23 and a numerical test of the lemma's intermediate bounds were not done.
