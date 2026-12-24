# R320 review

2026-12-24. Independent reviewer. Derived from the plan and R298 cards before reading the R320 notes, check and sources. `check.py` replayed: PASS. Not reopened: DESI, Planck, Wagner, MICROSCOPE and Damour–Piazza–Veneziano PDFs.

## Own derivation (agrees)

1. M²∇²φ = α_E ρ gives φ = −2α_E GM_E/r, so η_AB = 2α_E(α_A − α_B) for small couplings. With φ_DD = φ/√2 and α_DD = √2 α this is DD's α_DD,E Δα_DD. The factor 2 is right.
2. d ln v = (9/7) du and d ln Λ = (2/7) du. α_E = (2/7 + f_E)u' = 0.386 u', with f_E = 0.100 from a = 0.30. α_Ti − α_Pt = −2.83·10⁻³ u'. η is negative, so 7.0·10⁻¹⁵ is the correct side. u' ≤ 1.79·10⁻⁶. It matches R298's |d_h| ≤ 3.3·10⁻⁶ after the √2.
3. |φ'| = √(3Ω_φ(1+w)) = √(6Ω_kin). The maximum is √6 for V ≥ 0, flat space, non-negative other densities.
4. Every table number reproduces: 3.02, 1.79, 1.28, 0.93 and 0.33 (·10⁻¹⁶ per year), ratios 2.9, 1.72, 1.23, 0.90 and 0.32, H0 = 6.89·10⁻¹¹ per year. The "only v" values 3.5·10⁻⁶ and 5.9·10⁻¹⁶ and the product bound 1.24·10⁻¹² also reproduce.
5. N = 1.61, 6.99, 19.52 and |Δu| ≤ 7.1·10⁻⁶, 3.1·10⁻⁵, 8.6·10⁻⁵.

## Findings and exact fixes

**1. Two-source estimate is wrong for hydrogen (F01, check.py).** The code gives H the value Q = 0.093. That includes the volume binding term, which a free proton does not have. The plan already supplies fp = 0.048. With f_H = 0.048 and He unchanged, f_S − f_E = −0.028, not +0.0051. Then u' ≤ 5.6·10⁻⁵ and the drift is ≤ 9·10⁻¹⁵ per year. Fix: in check.py use `fS = 0.74*0.048 + 0.26*Q(4,2)`; quote these numbers; replace "H and He pull in opposite directions" by "H is set to fp; the liquid-drop value for He is rough". Keep the old figure as a failed estimate. Including the α_E bound in u'²|f_S − f_E| ≤ |u'α_S| + |u'α_E| does not change the two digits, and makes the closure hold for any α_E, not only α_E ≈ 0.

**2. Pure kinetic field: the stated condition is empty.** A field's kinetic energy can never exceed the total energy, which includes it. The number used (K ≤ matter + radiation at z = 3·10⁸) is a different, real premise: the expansion at helium formation is near standard. Fix the sentence to: "Assume (helium abundance) that at z = 3·10⁸ its energy does not exceed that of matter plus radiation." The result 10⁻²¹ and 8·10⁻¹¹ is then right. "No visible drift" also needs no dark-matter coupling that drives φ. P5 does not fix that coupling. The R319 matter-drive remark covers ordinary couplings only, so state it.

**3. "A slow enough one looks like a drift" (clustered field).** Remove it for the dark-matter case. At m = 10⁻²² eV the period is about 1.3 yr, and lighter fields cannot be the galactic dark matter. The amplitude 8.7·10⁻¹⁴ per year is right (local/critical = 8·10⁴; the density is from memory). It is a peak amplitude of an oscillation, not a drift ceiling.

**4. P4 can be stated better.** For an unscreened linear field with mass at or below H0, local sources add only a nearly static profile. The local time derivative is then the cosmic one, and P4 follows from P3 (the Shaw–Barrow type of argument; source not opened). For H0 ≪ m ≪ 3·10⁻¹⁴ eV the field oscillates and may cluster. There is then no steady drift, and P4 is a separate assumption that can fail by about 10⁵ in energy. Fix: say P3 allows the whole light range for free fall, but the **drift** reading is for m ≲ H0 (or for a smooth field).

**5. "With no cosmological data" is too strong.** The row uses the measured H0, flat space and GR. Write "no dark-energy data (H0 only; V ≥ 0; flat)". Do the same in "Result" and F04.

**6. P1 is incomplete.** Both the kinetic identity and the 1/r force need a two-derivative canonical kinetic term. A P(X) theory with positive energy can screen or change the relation. Write "canonical two-derivative kinetic term" and add P(X) to the evasions.

**7. History bound.** |Δu| ≤ 3.1·10⁻⁵ is valid. It uses the trivial share Ω_kin ≤ 1 at every epoch, so Cauchy–Schwarz adds nothing there; it is just |φ'| ≤ √6. Cauchy–Schwarz matters only for the mean-share version, where the mean is over ln a. Say "trivial (positivity) bound, not sharp". The premises are P1 to P3, V ≥ 0 at all times and P7. P7 carries the whole statement. Note also that the z = 4 figure (7·10⁻⁶) is no stronger than the quasar measurement itself (R316: 5.3·10⁻⁶, 3σ).

**8. Several fields.** The inequality is correct: η = 2(0.386)Δf|∇u|² and |du/dN| ≤ |∇u||φ'|, also with a positive curved field metric. State that P3 and P4 apply to **every** direction along ∇u. A short-range component drops out of η. The orthogonality counterexample is correct.

**9. Cassini.** The claim holds for α_E = 0 with the orbiting bodies like the Earth: γ − 1 ∝ α_Sun α_P = 0 even though α_Sun ≠ 0. Add one clause: planets of other composition (Jupiter) give a term of order u'² times small charge differences, which is negligible. "Cassini does not close it" is about this structure, not about a fit.

**10. Small.** f_E = 0.10 carries ±0.04 from f_N = 0.30 ± 0.03 (about 5 % in the ceiling); say so. The DESI+CMB row comes with a lower H0 (about 64) and Ω_de about 0.65 in its own fit (memory), so 67.4 and 0.7 err on the loose side. The thorium figure 3·10⁻¹² per year follows from K_q ≈ 10⁴; I confirmed that value and the definition on the arXiv abstract page. The title in sources should be checked: it is a Mössbauer-transition paper.

## Prior work

"Known" is the right label. The search was short and says so.

## Verdicts

| Target | Verdict |
|---|---|
| F01 ceiling today | Accept the linked, V ≥ 0 and data rows with fixes 4 to 6. Two-source figure: reject as written (fix 1). Pure-kinetic wording: fix 2. |
| F02 history | Accept with fix 7. Loose and conditional on P7. |
| F03 two fields, nonlinear | Accept with fixes 6 and 8. Fix 3 for the clustered paragraph. |
| F04 clocks | Accept. |
| F05 prior work | Accept, label "known". |

**Result I would accept.** For one canonical light (m ≲ H0) unscreened scalar with V ≥ 0 in flat GR, coupled to matter only through Λ and v with d ln Λ = (2/9) d ln v, MICROSCOPE and H0 give |d ln(v/Λ)/dt| ≤ 3.0·10⁻¹⁶ per year (1.8·10⁻¹⁶ if 1+w ≤ 1), one to three times the present clock limit; this is a known relation, translated.

**Weakest step.** The link, which is what keeps α_E away from zero. Without it only |u'α_E| is bounded, and the ceiling is lost. Within the linked case the weakest step is the homogeneous, non-oscillating field (P3/P4).
