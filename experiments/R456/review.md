# R456: review of R450 and R452

2026-12-25. The reader wrote neither note. [Check](check.py) passes. Authors' files not edited.

## A. R450 (prior art): holds, no MUST

Sources read as arXiv PDFs converted with pdftotext; only the passages named, not whole papers.

| Claim | Passage | Result |
|---|---|---|
| Dvali, Zaldarriaga hep-ph/0108217 has both ingredients | (10) "η ≈ 10⁻³λ²"; (15) "(Δφ/M_P)² ~ (1 + ω_φ) ρ_φ/ρ" | holds. Order of magnitude; used to discuss λ; no limit per year |
| Wetterich hep-ph/0203266 | (80) η = −1.75·10⁻² (∂ln α/∂z)² ΔR_Z/[Ω_h(1+w_h)]; (2) adds (1 + Q̃); (82) φ̇²/H² = 3Ω_h(1+w_h) | holds |
| Damour, Piazza, Veneziano gr-qc/0204094 (18) | d ln e²/(H dt) ≃ ±3.5×10⁻⁶ √(1+q₀−3Ω_m/2) √(10¹² Δa/a); text gives ±0.9 and ±2.0×10⁻¹⁶ per year | holds |
| Dent, Stern, Wetterich 0809.4628v2, scenario 3 | §2: d_H = 1, d_M = d_X = d_S = 0, "we neglect variations of Yukawa couplings". §4.3: "Combining this with the upper limit from WEP on the fundamental coupling β_X or β_H in each unified model, we bound the present rate of variation"; "β_H is limited to 9.5×10⁻⁶ (1σ) and time variation is bounded by \|∂t ln(⟨φ⟩/M_X)\| ≤ 3.3×10⁻¹⁶"; Table 2, WEP column, 0.33 (10⁻¹⁵ per year) | holds |

**The main question.** The number is an upper limit from free fall × cosmology, as R450 says. It is β_H ≤ 9.5×10⁻⁶ times φ̇_max ≃ 3.5×10⁻¹¹ per year (36), with w_h ≤ −0.9 and Ω_h ≃ 0.73. No clock or astrophysical datum enters. The free-fall input is Be–Ti, η = (0.3 ± 1.8)×10⁻¹³ (37), Schlamminger et al. 2008; 1σ. In the same table clocks give 2.6, so for this scenario free fall was the stronger bound.

**7/9.** Eq. (40) of 0808.0702, Δln(Λ_c/M_X)/l = (2π/9α_X) d_X + (2/9) d_H + (4/9) d_S, gives 2/9 for scenario 3. So ln(v/Λ) moves by 7/9 of ln(v/M_X): 2.6×10⁻¹⁶ per year. Justified.

**Later redo with MICROSCOPE.** Four web searches found none. Only result snippets were seen; nothing new was opened, and citations were not walked. "Not found" is the right strength.

SHOULD:

1. §3: "2×10⁻¹⁶ √(1+w0) is 6.3×10⁻¹⁷" is the value before R448's correction. Use 1.9×10⁻¹⁶ √(1+w0), 6.1×10⁻¹⁷ (Ω = 0.7).
2. Say that scenario 3 keeps M_X/M_P fixed (d_M = 0), so it is exactly the portal case c = 2/7. It is not the "v alone" or gluon case.
3. Table, Wetterich row: the bound w_h < −0.9 (3) comes, in the introduction, from the quasar value combined with Oklo, not from a free-fall limit run backwards.

## B. R452 (joint table)

Recomputed and holding: 2.29, 4.87, 1.45×10⁻¹⁶; 6×10⁻¹⁷ and 2×10⁻¹⁷; thresholds 0.30 and 0.065 (gluon 0.74); Oklo average 2.2×10⁻¹⁸. STO's text was read only at the pinned checkout 27f8d868.

### MUST

**M1. The quadratic row uses the old Earth charge (f_E = 0.048); the other rows use 0.081.** With 0.081 the largest drift in STO's window (C = 0.25, H₀ = 67.4) is 0.30 (portal) and **0.61** (v alone) of N5, not 0.31 and 0.77. Corrected cell: "for STO's smallest coupling C = 0.25, free fall allows at most 0.30 (portal) to 0.61 (v alone) of N5 anywhere in the mass window". Also "a ceiling exists for each mass and coupling" should read "the ceiling β_max H₀ √(6Ω_φ) does not depend on mass or C". "Not checked" must then drop "not propagated into R449" or say it is done for this row only.

**M2. The verdict is overstated.** Clocks "have not yet reached" the ceiling only if 1 + w₀ < 0.30 (portal). A detection near 10⁻¹⁶ is allowed by free fall and expansion if 1 + w₀ > 0.30 (portal), 0.065 (v alone) or 0.74 (gluon). At c = 0 and 1 + w₀ = 0.1 the ceiling is 1.3×10⁻¹⁶, above N5. "Whatever the potential" also dropped R448's correction 4.

Corrected verdict: "If STO's drift is carried by one light canonical field, unscreened and with range beyond the Earth's radius, free fall and the expansion limit it for any such potential, at a level set by 1 + w₀ and by the number c that STO does not fix (no limit from the Earth if c is near −f_E). For the portal, today's clocks reach that limit only if 1 + w₀ > 0.30. A detection near 10⁻¹⁶ per year would therefore need 1 + w₀ above 0.30 (portal), 0.065 (v alone) or 0.74 (gluon); otherwise a premise fails. The Oklo number is far below this, but bounds today's rate only for a field that has not turned, and only with u and d quarks."

**M3. Item 2: "with these couplings" is not enough.** Corrected: "A drift above the ceiling, for a measured 1 + w₀ and a stated c, would show that at least one premise fails: one canonical field; no screening and a long range; that value of c (the Earth limit vanishes near c = −f_E, and a Sun limit is 6 to 20 times weaker, from memory); α and Yukawa couplings fixed; no component with ρ + p < 0." Delete "but not the two simple field models STO names as examples", or say which: the free linear (N7) and quadratic (N12) fields, without screening and at a stated c. No passage naming "two examples" was found. The same phrase in `FINDINGS/session-61.md` ("would rule out the simple field models") needs the same condition.

### SHOULD

1. Item 1: add the second Oklo solution (up to about 10⁻¹⁷ per year, R434) as a third way. The strange quark has no rigorous upper bound (R438).
2. Item 3 reads against item 2. Corrected: "For the portal and 1 + w₀ ≤ 0.1, a drift between 6×10⁻¹⁷ and 1.04×10⁻¹⁶ is excluded by free fall and expansion; a clock seeing it falls under item 2."
3. Heading "Four limits on one field … linear coupling": the fourth row is quadratic. Say so. Its premises also include no screening and a stated c.
4. Prior art: Dvali–Zaldarriaga has both ingredients, not the ceiling as a formula; Wetterich has the relation for η, drift and w. For the 2008 number say "unified coupling and Yukawas fixed (α moves only through thresholds); w ≤ −0.9, Ω = 0.73; 2.6×10⁻¹⁶ on ln(v/Λ), portal case".
5. For STO: the line to add must carry c, 1 + w₀ and the premises. The 2008 reference supports the method and the portal case, not the repository's number.
6. `R452/check.py` does not check the quadratic row.
