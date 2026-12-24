# R339 · Review 1

2026-12-24. Reviewer 1. I derived both bounds and computed both constants before opening NOTES.md. Then I compared and ran check.py (PASS R339). One review only. A conclusion about STO needs a second one.

## Own derivation (units k = 1, matter m = 1, so a is in m/eps)

- v = abs(a'). Total rho is nonincreasing beyond dust, so v >= v0(a; A), closed dust plus the constant that turns at A. J falls with v. So J <= 2 J0(A).
- With a = A y: v0^2 = (1/A)(1/y - y^2) - (1 - y^2). It falls with A at fixed y. So J0(A)/A^2 rises and has one root C. Hence a_max >= C. Dust plus constant attains it.
- Lifetime, C <= A <= 1: J = 0 gives T >= L(A) = 2 ∫0^A [(1 - a/A)/v0 + (a/A) v0] da. Here v0^2 >= A/a - 1, so the bracket rises with v. dL/dA >= 0 analytically: with y = a/A and s = 1/A, the derivative integrand times 2 v^3 is y v^4 + (1-y)(3 - y - y^2) v^2 + (1-y)(1-y^2) >= 0. L(C) is the dust lifetime at C.
- Lifetime, A >= 1: J = 0 and Cauchy-Schwarz give ∫a/v >= A^2/2 per half, so T >= A >= 1.
- Radiation only raises v0. Both bounds stay, and C rises.

Constants (30-digit quadrature): **C = 0.515994913**, **K = 0.912845959**. With radiation, r = Omega_r eps/Omega_m^2: r = 1e-6 gives 0.515997 and 0.912851; r = 3e-6 gives 0.516002 and 0.912860.

Control with other matter: the bounds are proofs for any rho + p >= 0, so dust, constant, radiation and a decaying dark energy are covered by v >= v0. A massless field gives J = -infinity without a cut, so it has no uncut closed history. I did not build a separate numerical family.

## Comparison

The two derivations agree. kappa* = 0.5159949 and K = 0.912846 match. The author's lifetime proof (multiplier 1/(eps a1) up to 3/4, 1/(1.3 eps a1) above) is correct. It is not minimised at fixed a1: the lifetime bound at larger a1 is larger. So the answer to "is it the same extremal history when a_max is free" is yes, for uncut ends.

## Findings

**1. ERROR (rounding).** The rounded bounds are above the true constants. 0.516 > 0.515995, 0.913 > 0.912846, and 1.938 < 1.938004. The extreme history itself would violate them.
- Summary: "at least 0.516 Omega_m/eps" -> "at least 0.5159 Omega_m/eps"; "at least 0.913 Omega_m" -> "at least 0.912 Omega_m".
- F02 and RUN-001 F02: "<= 1/kappa\* = 1.938" -> "<= 1/kappa\* = 1.9380 (1.938004)"; "at most 1.938" -> "at most 1.93801".

**2. WORDING (summary).** Replace "Both constants are the best possible: the extreme case is" with "Both constants are the best possible when today's H0 is not imposed (or as eps -> 0): the extreme case is".

**3. GAP (F01, can be strengthened).** The limit a_c <= a1/2 is not needed. J*_half(a_c) falls and then rises to J*_half(a1) = -a1^2 v*(a1) = 0. So J*_half(a_c) <= max(J*_half(0), 0). Replace "Also dJ*/da_c ... No cut term survives." with: "Also dJ*/da_c = -(a_c/v*) (m/(2 a_c) + 2 L a_c^2). For kappa < 1 it changes sign at most once, from minus to plus, and J*(a1) = 0. So J*_half(a_c) <= max(J*_half(0), 0). For kappa < kappa* a kept region with a_c < a1 therefore has J < 0, for any cuts, equal or not." (kappa* < 1.) In Premises, "cut while expanding at a_p <= a1/2 and while contracting at a_f <= a1/2" may then be kept for the general form and F03 only.

**4. ERROR (cuts in F03, scope).** The lifetime bound does not hold for the kept time when the cut is shallow. Counterexample in the same units: dust plus constant with a1 = 0.70, both ends cut at a_c = 0.5675 (0.81 a1). J = 0 on the kept region. Kept time 0.793 < 0.9128. The whole time of that history is still above K. But matter outside a cut is not tied by J, only by rho + p >= 0, which gives no lower bound on time there. Replace the "Cuts:" paragraph with: "Cuts: F03 is proved for uncut, convergent ends. With cuts near the Planck density the loss is of order a_c^(3/2)/sqrt(m) and negligible. For shallow cuts the bound on the kept time fails: dust plus constant with kappa = 0.70 cut at 0.81 a1 meets J = 0 with 0.793 m eps^(-3/2)."
Also add to the summary after "meets the closure": "(for the lifetime: with uncut or very deep cuts)".

**5. GAP (F04, premise of the continuation).** "Take any past to today" is too wide. The extra part today must be at least 3L for every kappa used. L is at most 0.5 m/a1^3 > 0 at kappa = 3/2. The past also needs a bang end that converges or is cut. A stiff early field gives J = -infinity. Replace "Take any past to today with rho + p >= 3m/a^3," with "Take any past to today with rho + p >= 3m/a^3, a convergent or cut bang end, an extra part today above 1.5 m/a1^3 in density over 3 (true for the observed one),".

**6. WORDING (F04, "sharp").** The comparison v >= v* holds for a slow fall too. Replace "It needs a sharp change after today, or a potential built for it." with "It needs a change after today, or a potential built for it. The change need not be sharp; a fall with w <= 1 should suffice (not proved here)."

**7. WORDING (F05).** Replace with: "K2: in a closed uniform universe with one turn and rho + p >= 0 beside dust, the closure demands a largest size of at least 0.5159 Omega_m/eps and, for convergent ends, a life of at least 0.912 Omega_m eps^(-3/2) Hubble times, but by itself it limits nothing measurable today except the sign of the curvature (the last part at fluid level)."

**8. OK.** F01 scaling, monotonicity and extreme history. F01 general form a1 > m/(4 eps), including the 1/6 and 1/4 constants. F02 and the match with STO H3 (checked by grep of the H3 line). F03 proof for uncut ends and table arithmetic for a1. The age bound 1.25.

## Verdicts

| Target | Verdict |
|---|---|
| F01 best constant | Confirmed; fix rounding; cuts statement can be stronger |
| F02 turnaround | Confirmed; fix rounding |
| F03 lifetime | Confirmed for uncut or deep cuts; shallow cuts are a counterexample for the kept time |
| F04 today | Holds at fluid level with the added premises |
| F05 gate K2 | Accept with the replacement in 7 |

Radiation: does not weaken any bound.

Weakest step: F04. It is a fluid continuation made for the purpose, not a potential in the R333 class. In F01 to F03 the weakest premise is homogeneity up to the collapse.

Not checked: Avelino's paper, H0, R325 and R334 comparison numbers, interval bounds for quadratures, the matched constant at finite eps.
