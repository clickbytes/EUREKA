# R348 review

2026-12-24. Reviewer worker. I derived the four numbers and the leading E3/Cs law before opening NOTES.md. R301's 1.9e-3 was in the plan, so this was not blind. Opened: Piazza and Pospelov (1003.2313, passages around eqs. 7 to 17 and 21), Dent, Stern and Wetterich (0808.0702, sec. 3.1, eqs. 38 to 42), and R346 notes. Pages were treated as data. check.py was read; I did not run it.

## Derived independently (agrees)

- d ln Lambda_3 / d ln v = 2/9.
- d ln alpha / d ln v = (alpha/2 pi) sum b_i r_i, b = (4/3) N_c Q^2 per Dirac fermion, and **-7** for the W with its Goldstones. The sign is opposite to the fermions. With u, d, s following Lambda: (alpha/2 pi)(43/27) = 43 alpha/(54 pi).
- c = 43 alpha/(42 pi) = 2.38e-3. Range 1.49e-3 (r_h = 0) to 5.48e-3 (r_h = 1).
- E3/Cs: R = -8.78 a - (1 - s + kappa) x.
- DSW eqs. 40 and 41, opened: 2/9 and (43/27)(alpha/2 pi) d_H. **Exact agreement.**

## F01: OK

Not rechecked: Graham et al., Banerjee et al., Damour and Donoghue, scenario 3 of 0812.4130.

## F02

**GAP G1. The Piazza and Pospelov discrepancy can be resolved.** Their reason is that light quarks enter at two loops in the chiral limit. That suppression holds for photon momentum well above the hadronic scale. There the vacuum polarisation does not depend on hadron masses, up to alpha_s/pi terms. In the static limit q^2 << Lambda^2, the hadronic part of 1/alpha contains (sum b/2 pi) ln(mu_0/Lambda) by dimensions. Heavy quarks move Lambda by an order-one amount (2/9), so the effect is not suppressed. Their eq. (11) sums e, mu, tau, which is the static regime, so the 10 % estimate does not apply to d ln alpha(0). Replace
> Their estimate concerns the decay coupling; we did not reconcile the two sizes.

with
> Their two-loop argument holds for photon momentum well above the hadronic scale. For a static field (momentum far below Lambda) dimensional analysis gives the light sector an order-one dependence on Lambda, and Lambda follows v with 2/9. So their 10 % estimate does not apply to the drift of alpha(0). This is our reading; the paper does not discuss it.

**WORDING W1.** r_h = 0 means hadron thresholds that do not move although Lambda does. After the table, add: "r_h = 0 is kept only to compare with Piazza and Pospelov; it is not a physical case, since Lambda moves. r_h = 1 is also an extreme."

**WORDING W2.** "only W and top count: -7 + 16/9 = -47/9" is the heavy-loop limit. Add "(heavy-loop limit; the real loops at 125 GeV differ in size, not in sign)".

The table, the low-energy theorem normalisation (alpha/8 pi), 2/7 x and d_e = 0.0018 d: OK.

## F03

**ERROR E1. "An alpha drift larger than 2.4e-19 refutes" is wrong in three ways.** (a) The E3/Cs 2 sigma interval of R is [-9.9, +3.7]e-17, so the allowed alpha drift is not symmetric. It is [-0.9, +2.4]e-19 (central c). A negative drift of -1.5e-19 would already be in tension. (b) "2 to 5" drops the r_h = 0 row. The upper end over the table is 1.5 to 5.4e-19, the lower end -0.6 to -2.0e-19. (c) It ignores the error of the future alpha measurement.

Summary, replace
> an α drift larger than about 2 to 5 × 10⁻¹⁹ per year would already refute the link, given today's caesium result.

with
> today's caesium result predicts an α drift of (0.8 ± 0.8) × 10⁻¹⁹ per year; a measured drift that disagrees with this by clearly more than the two errors combined would count against the link.

F03, replace the bullet "Already testable one way ..." with
> - **Already testable one way.** E3/Cs with the link predicts d ln α/dt = (7.6 ± 8.3) × 10⁻²⁰ per year (1σ, central c). A measurement a ± σ_a is in 2σ tension if |a − 7.6 × 10⁻²⁰| > 2 √(σ_a² + (8.3 × 10⁻²⁰)²). Today's 1.8(2.5) × 10⁻¹⁹ agrees. For a very precise a, the allowed interval is −0.9 to +2.4 × 10⁻¹⁹; over r_h the upper end runs from 1.5 to 5.4 × 10⁻¹⁹ and the lower end from −0.6 to −2.0 × 10⁻¹⁹.

In "Prediction of the theory", replace "or a size outside this range" with "or a size outside this range by more than the measurement errors".

**GAP G2. Two proton quark fractions in one theory.** F02 and F04 use 0.093 (all of u, d, s follow v). F03 uses 0.048, STO's number (Flambaum and Tedesco's total, with a small strange part). With s = 0.093, R = -0.930 x at central c, the bound is **1.06e-16** and R/a is about -390. The "α term tightens by 2 %" then compares different inputs from R346, which itself gave 1.09 for s = 0.09 without alpha. Add after the table:
> The table uses s = 0.048, as in STO and R346. F02 and F04 use 0.093. With s = 0.093 the E3/Cs bound is 1.06 × 10⁻¹⁶ and R/a is about −390. The strange-quark content is an open input.

**WORDING W3. "2.1 times better".** The arithmetic is right: the needed sigma is 1.2e-19 against 2.5e-19. It assumes a zero alpha central value and today's E3/Cs result, central value included. Replace "**To win**, the α error must fall below 1.2 × 10⁻¹⁹ per year (central value zero), a factor 2.1" with "**To win**, against today's E3/Cs result, an α measurement centred on zero needs an error below 1.2 × 10⁻¹⁹ per year, a factor 2.1".

Other numbers (3.2 ± 3.5; 1.02; 2.9; 3.6 ± 3.3; 1.2 to 4.6; R/a = -410, -180 to -650; opposite signs): checked by hand, OK. The sign follows from c > 0 and the negative slope of R in x.

## F04

**ERROR E2 (small; the conclusion gets stronger). The linear-drift mass is too high.** At m_phi = 2e-23 eV, m t over 7 years is about 7, a full oscillation. Linearity needs m_phi << hbar/T, about 3e-24 eV. Replace "needs m_φ well below 2 × 10⁻²³ eV" with "needs m_φ well below 3 × 10⁻²⁴ eV". Then A²/(2λ m_φ²) is about 1e26, not 1e24. Replace "to about one part in 10²⁴ or better" with "to about one part in 10²⁶ or finer". The natural |d| and x limits stay valid as upper limits (they become about 7 times smaller: |d| ≲ 7 × 10⁻¹⁹, x ≲ 4 × 10⁻²⁹).

**WORDING W4.** The 1e24 to 1e26 figure is the tree-level cancellation. Add: "Loops alone, of size about A²/16π², would still need a cancellation of about 10²² or more."

The drift ceiling 1.9e-16 sqrt(1+w), |d| < 3.3e-6 (given N2) and the tree-level stability condition: OK.

## F05 and letter

OK. The link is not presented as STO's, and the conflict with N1 is stated. The letter needs no change. RUN-001 line F03 should follow E1 and G2; line F04 is unaffected.

## check.py

Assertions match the derivation. The negative control (dropping W) is weak but valid. After E1 and E2, the printed `a_max` should also give the negative end, and the natural-mass print should use 3e-24 eV.

## Verdict

- F01 OK (not all sources rechecked).
- F02 OK; close G1.
- F03 accept after E1 and G2. The bound holds as 1.02e-16 only with s = 0.048.
- F04 accept after E2; the conclusion stands.
- F05 OK.

Overall: **accept with corrections.** The main claim (Higgs portal gives STO's model apart from c of about 0.0024, published in 2008) stands.
