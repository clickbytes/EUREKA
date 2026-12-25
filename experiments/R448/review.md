# R448: separate review

2026-12-25. [Script](review_check.py) (passes). The reader wrote neither the notes nor the check. No web search. Nothing of the author's was edited.

**Verdict.** The structure holds: the ceiling formula, the factor 2 in du/dΦ, c = 2/7 and the kinetic bound are right. The numbers do not: the Earth's charge uses a nucleon value that omits nuclear binding, while N2 includes it.

## Own derivation

- Action ½M²R − ½(∂φ)² − V, particles −∫m(φ)dτ, M² = 1/8πG, α_X = M d ln m_X/dφ. Static: ∇²δφ = Σα_X ρ_X/M, so δφ/M = −α_E m_E/(4πM²r). With Φ = −m_E/(8πM²r): **δφ = 2 α_E M Φ**, and du = β δφ/M, so du/dΦ = 2βα_E.
- a_A = −∇Φ(1 + 2α_A α_E), η = 2α_E(α_A − α_B) = (f_A − f_B) du/dΦ. c drops from the difference, not from α_E. N2 is independent of c.
- m = Λ(p + qv/Λ) gives α = (c + f)β. Portal: d ln Λ = (2/9) d ln v, du = (7/9) d ln v, so c = 2/7. Gluon (Λ alone): c = −1.
- In Damour and Donoghue's normalisation (κφ, κ² = 4πG) this is du/dΦ = d_q α_E, STO's D.
- ρ_φ + p_φ = φ̇² and ρ_φ = 3M²H²Ω_φ, so |du/dt| = β|φ̇|/M ≤ H₀ √(3 N2 Ω(1+w) / 2|c+f_E|). H₀ = 7.159×10⁻¹¹ per year. N2 = 2.468×10⁻¹², Δf(Ti,Pt) = 2.833×10⁻³.

## MUST

1. **f_E = 0.048 is not the Earth's charge.** N2 divides by Damour–Donoghue's Δq (eqs. 73–75), which includes the change of nuclear binding with the quark mass. The same charges give the Earth **f_E = 0.081** (rough mass fractions; STO theory.md L15 says Q_E ≈ 0.08; DD eq. 86 has 0.093 for bulk matter). 0.048 is the free nucleon, right for the clock bound N5, wrong for α_E.
   Consistent C (N2 = 2.5×10⁻¹²): portal **2.29×10⁻¹⁶** (not 2.40), c = 0 **4.87×10⁻¹⁶** (not 6.33), gluon **1.45×10⁻¹⁶** (not 1.42). x/√(1+w₀) with Ω = 0.7: 1.91, 4.07, 1.21×10⁻¹⁶. Thresholds 1+w₀: **0.30, 0.065, 0.74**. β_max portal 1.84×10⁻⁶.
2. **The "strange quark" rows are mislabelled.** f_E = 0.093 is in DD the u, d value of bulk matter with binding, not a strange term. With the strange quark, f_E is about 0.081 + (0.045 to 0.061) = 0.13 to 0.14 (nucleon sigma term only): portal C ≈ 2.1×10⁻¹⁶, c = 0 ≈ 3.7 to 3.9×10⁻¹⁶. The strange part of the binding, hence of Δf(Ti,Pt) and N2, is not known here; say so.
3. **"For c = 0 present clocks already add something" is wrong or overstated.** With f_E = 0.081 the threshold is 0.065, so at 1+w₀ = 0.05 the ceiling is 9.1×10⁻¹⁷, below N5. And "add something" is true only against free fall plus expansion. [R434](../R434/NOTES.md) finds that Oklo (u, d, field not turned) caps the drift near 2 to 4×10⁻¹⁸, far below N5.
   Corrected: "Against free fall and the expansion alone, clocks say something new for c = 0 only if 1+w₀ > 0.065. History bounds are not used here; for a field that has not turned, Oklo (u, d quarks, R434) is already much stronger than the clocks."

## SHOULD

1. **Headline.** "Does not depend on the potential" needs: "provided it gives the field no mass above about 3×10⁻¹⁴ eV and no screening." Screening is itself made by potentials. Suggested: "|du/dt| ≤ C√(Ω_φ(1+w_φ)) for any such potential; C depends on the unfixed number c."
2. **Loophole 1 can be bounded.** At c = −f_E the Earth's charge vanishes; the Sun's does not. Rough f_Sun = 0.053 (hydrogen 0.047; the helium value is outside the DD formula), so α_Sun ≈ −0.028 β and η_Sun = 2(f_Sun − f_E)β²Δf. With a solar-source Eötvös limit for Be–Ti of 0.5 to 6×10⁻¹³ (**assumed sizes, from memory, not opened**), β < 1.1 to 3.9×10⁻⁵: 6 to 20 times weaker than the portal case, C ≈ 1.4 to 5×10⁻¹⁵, 14 to 50 times N5. So the loophole weakens the ceiling and does not remove it. The tuned point is c ≈ −0.08 (d ln Λ ≈ −0.09 d ln v).
3. **P6 is stronger than needed.** The inequality needs only ρ_i + p_i ≥ 0 for the other components. A negative constant is allowed (R434 uses a free Λ₀). Loophole 5 should say "a component with ρ + p < 0". "1 + w ≤ 2" for a matter-like field needs V ≥ 0.
4. **Several fields.** Correct by Cauchy–Schwarz, with canonical kinetic terms, all long-range, and ∂ ln Λ/∂φ_i = cβ_i (Λ/M a function of u alone). With different c_i the terms in α_E can cancel only if c_i + f_E differ in sign; if all have one sign the smallest |c_i + f_E| gives a ceiling.
5. **c is free:** agreed. [R348](../R348/NOTES.md) F02: "STO leaves Λ/M_Pl open. The theory fixes it, which is an extra premise." The sentence about a change "measured against the Planck mass" is in proposed patches (R347, R422); it was not found on STO origin/main.
6. The comparison "R434 is the portal row" should carry the new coefficient: 1.90×10⁻¹⁶ instead of 1.99. R449's check uses the same N2 relation; verify which f it takes.

## Holds

| | Note | Here |
|---|---|---|
| du/dΦ = 2βα_E, α_E = (c+f_E)β | | same |
| c = 2/7 portal, −1 gluon | | same |
| C at f_E = 0.048 (portal, 0, −1) | 2.40, 6.33, 1.42 ×10⁻¹⁶ | same |
| thresholds at f_E = 0.048 | 0.27, 0.039, 0.77 | 0.269, 0.0386, 0.765 |
| Δf(Ti,Pt), N2 | 2.83×10⁻³, 2.5×10⁻¹² | 2.833×10⁻³, 2.468×10⁻¹² (binding with u, d included) |

N2 omits the α charge Q_e. In the portal case α moves 0.0024 as fast as u, which changes Δf by about 0.2 %. Negligible.

## Not checked

Earth composition from a source; the solar-source Eötvös limits; helium's quark-mass charge; strange terms in binding; prior art; w₀ limits.
