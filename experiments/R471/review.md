# R471: review of R469

Independent derivation and integration: [check.py](check.py) (under 1 s, `PASS R471`). STO read with `git show` / `git grep` at 1e99ddb4889c7d97223ec4f6ae617697d73b9d93 only. Not blind. The physics of R469 holds; one wording must change.

## MUST

**M1. "Above the +0.86 % upper edge" / "The BBN window bites" reads as an exclusion. It is not one.** STO's own note says the confidence level of the window is not stated (`docs/discharge-literature.md`, L17). STO's 1.2σ is reproduced only if the window is read as 1σ about its middle ((1 − 0.19)/0.67 = 1.21). On that reading the factors give 1.72σ (1 MeV) and 1.40σ (0.07 MeV), and a 2σ upper edge would be 1.53 %, above 1.34 %. Corrected wording for verdict 2 and consequence 3: "A 1 % shift at recombination then means about 1.34 % at 1 MeV and 1.13 % at 0.07 MeV (c = 0, C = 0.25, lower edge). This is above the upper end of the quoted interval (+0.86 %), whose confidence level STO does not state; read as 1σ, as STO's 1.2σ implies, the tension rises from 1.2σ to about 1.4 to 1.7σ. It weakens agreement and excludes nothing. A time-dependent v was not run through a BBN code."

## SHOULD

1. **One BBN factor.** The window is He + D. n/p freeze-out (0.8 MeV) precedes the annihilation (factor 1.32), the deuterium bottleneck (0.07 MeV) comes late in it (1.11), and neutron decay runs between. Say "between 1.11 and 1.32 over the value after annihilation; which applies to the window is not computed". Verdict 1's "1.33 (1.44)" is 1.32 (1.44) at 0.8 MeV.
2. **3.3σ.** The arithmetic would give 3.8 to 4.6σ against +0.10 ± 0.27 %, but that value already combines a CMB (Planck + BAO) determination that assumes one constant δv. It cannot be rescaled. Say "not recomputed, and not obtainable by rescaling" in place of "would grow".
3. **Neutrinos.** The note does not state the treatment (the code does: decoupled at 2 MeV, then T ∝ 1/a). This is right and insensitive to T_dec (I_e = 0.1857 to 0.1865 for 1.5 to 4 MeV). It is not an optional detail: ν kept at the photon temperature gives 0.131 (Δu/u = −0.18), ν omitted gives 0.337 (−0.40).
4. **Vacuum energy.** Correct as a premise, not a refutation; it is the usual tuning problem of a light scalar coupled to the Higgs. Three corrections. (a) The sign: with V_min = −λv⁴/4 the induced m² is negative for C > 0. At C = 0.25, c = 0: |m²| = 2×10⁻¹¹ eV², |m| = 4.5×10⁻⁶ eV, about 10²³ times the window masses. The top loop gives 1.7×10⁻⁶ eV. The pion/quark-condensate term gives about 5×10⁻¹² eV even at c = 0; for c ≠ 0 the QCD vacuum energy (Λ⁴) adds its own. (b) The imported model (Fung et al.) writes the Higgs potential as a perfect square, so its tree-level minimum does not depend on φ (**from memory, not opened**; check before quoting). Loop and QCD terms remain. (c) Wording: "The row assumes that the φ-dependence of the vacuum energy (Higgs potential, loops, QCD) is cancelled; otherwise it would give the field |m²| many orders above (10⁻²⁹ eV)². This is the standard tuning problem of a light scalar coupled to the Higgs, not a new objection."
5. **Portal charge above thresholds.** q = c = 2/7 for the QCD anomaly holds below m_c. Between m_c and m_b it is about 0.21, and it tends to 0 above m_t. This only affects the rough portal thresholds row (without the anomaly: ∑q∫Σ = 0.645 instead of 0.70; u_fin/u_ini = 0.37 instead of 0.34 at C = 0.25).
6. **"About 190 %"** (portal, C = 1) is outside the small-shift model (φ = 1.9 M, v changed several-fold). Say "not small; the calculation does not apply".

## Holds (own numbers)

| Item | R469 | R471 |
|---|---|---|
| I_e, peak Σ_e | 0.186, 0.101 | 0.1861, 0.1006 |
| Δu/u, C = 0.25 (c = 0; 2/7) | −0.246; −0.307 | −0.2462; −0.3074 |
| Δu/u, C = 1 | −0.724; −0.829 | −0.7244; −0.8292 |
| u(1 MeV)/u_fin, u(0.07)/u_fin, c = 0, 0.25 | 1.32, 1.11 | 1.323, 1.109 |
| same, c = 2/7 | 1.44, 1.15 | 1.438, 1.146 |
| \|u_aft/u_bef\|, C = −0.25, −1, −3 (c = 0) | 1.3, 2.6, 12 | 1.30, 2.64, 11.9 |
| BBN/rec (a = 0.985) | 1.34, 1.13 | 1.343, 1.126 |
| allowed δv_rec from +0.86 | 0.65 to 0.75 % | 0.64 to 0.76 % |
| Σq∫Σ, 2 TeV to 5 keV (c = 0; 2/7) | 0.49; 0.70 | 0.495; 0.702 |
| u at 2 TeV for 1 % at rec., C = 0.25; 1 (c = 0) | 2.1 %; 28 % | 2.1 %; 28 % |

- **Source term.** E = √(p² + m²) at fixed comoving momenta gives ∂ρ/∂m = n⟨m/E⟩ = (ρ − 3p)/m, also out of equilibrium. 3 + H_N/H = (3/2)(1 − w) and Σ_tot = 1 − 3w give 1 + Σ_tot/2. The equation is right.
- **q_e = 1 + c** with c = d ln(Λ/M)/du = 2/7 (that is d ln Λ/d ln v = 2/9, u = (7/9) ln v).
- **Thresholds.** Each species' integral is close to g_eff/(3g*): t 0.036, b 0.044, c 0.054, τ 0.016, μ 0.086, W 0.022, Z 0.011, h 0.003, π 0.063. The QCD curve is R469's, from memory, and was not checked independently. The anomaly does not enter at c = 0 except through damping (u_fin/u_ini 0.475 with it, 0.473 without).
- **"No bound before BBN is used or known here"** is fair as worded. No search was made.
- C = 10 rows were not rerun.

## The audited row, fairly

N12 (with `docs/plan.md` and `quadratic_field.py`) evaluates BBN with the recombination shift on the ground that the field is frozen, but the e± plasma moves it during annihilation: at C = 0.25 and fixed Λ_QCD, v's shift at BBN is about 1.1 to 1.3 times the value after annihilation (more for larger C up to order 1, or near the upper mass edge). The row should state this; it raises the BBN-window tension from 1.2σ to roughly 1.4 to 1.7σ on STO's own reading of the window, which excludes nothing and is not a BBN calculation.
