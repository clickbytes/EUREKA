# R466: independent review of R463 (and the R465 reading note)

2026-12-25. Reviews [R463 notes](../R463/NOTES.md) and [R465 notes](../R465/NOTES.md). Own script: [check.py](check.py) (pure Python, about 35 s, ends `PASS R466`; full RK4 to a = 1, no adiabatic shortcut). STO read at 1e99ddb4889c7d97223ec4f6ae617697d73b9d93 with `git show | sed -n` only. Reviewed files not edited.

## Verdict

R463's central result holds: the induced mass, its factor and sign, the matter-era exponent and every number recomputed here. No MUST. The wording of the premise STO should state needs repair, and one consequence left as "not checked" (electrons at e+e- annihilation) is large and applies to c = 0 too.

## MUST

None.

## SHOULD

**S1. The premise sentence is stronger than the result, and it defines δv two ways.** "Requires" c = 0 and uncoupled dark matter is a sufficient condition, not a necessary one: what enters is C Σ(c + f_X)Ω_X. "δv read as the value before recombination" also conflicts with the later section, which says the premise should be u(z = 1100) = 1 %. Corrected wording:

> "The field is treated as free. The mass C Σ q_X ρ_X/M_Pl² induced by cosmic matter is neglected. This is good to about 2 % in today's envelope if C ≈ 0.25, only v moves (c = 0) and dark matter masses do not depend on φ; at C = 1 the error is 4 to 7 %. It is not good if the coupling also moves Λ_QCD/M_Pl (c = 2/7: 7 to 12 % at C = 0.25) or if dark matter shares that coupling (35 to 54 %). C > 0 is assumed. δv = 1 % here means the frozen value; the value at z = 1100 is lower by the factor in column (a)."

**S2. "c = 0: N12 stands at C = 0.25" needs "at the smallest C the row allows".** N12 gives C ≥ 0.25 with no upper bound. At C = 3 (c = 0) the envelope is 0.80 to 0.88 of free, at C = 10 it is 0.46 to 0.64. R463 says so two lines later; the sentence proposed for STO should carry it.

**S3. e+e- annihilation is not small, and c = 0 does not remove it.** Electrons have q_e = 1 + c, so q_e = 1 when only v moves. My estimate: ∫(ρ − 3p)_e/ρ_tot dln a = 0.187, so Δu/u = −6 q_e C × 0.187 to first order. That is −0.28 at C = 0.25, c = 0 and −0.36 for the portal: u before annihilation is about 1.3 to 1.4 times the frozen value (roughly 3 to 4 times at C = 1). It does not change R463's tables, which start after annihilation. It does break N12's "the same shift at BBN ... when the field is frozen" (helium is set while this happens). This is a first-order estimate, not a BBN calculation. Add to the premise: "the frozen value is the one after e+e- annihilation; at nucleosynthesis δv is larger, by about 30 % at C = 0.25."

**S4 (small). Neutrinos are not mentioned.** If neutrino masses follow v (q = 1 + c Dirac, 2(1 + c) seesaw), then today qΩ_ν is 0.6 to 1.2 times the c = 0 baryon term (masses 0.05 and 0.009 eV assumed). The effect is nevertheless small, because they act only late: at most 0.2 % in the envelope at C = 0.25, and at C = 3, c = 0, 0.795 → 0.776 at the lower edge. One line in "Premises" suffices.

## Holds

1. **Induced mass.** From ½(∂φ)² − ½m²φ² − Σ n_X m_X(φ): ∂ρ_X/∂φ = ρ_X q_X Cφ/M², so m_x² = C Σq_Xρ_X/M² = 3CH₀² Σq_XΩ_X/a³. Factor and sign are right. The source is ρ − 3p: photons and massless species drop out; nonrelativistic baryons act in the radiation era too, with m_x²/H² ∝ a. The exception is mass thresholds (S3). The F = 1 + Cφ²/M² of `quadratic_field.py` multiplies v, not the Ricci scalar, so there is no extra ξR mass.
2. **Matter era.** μ = 3CΣqΩ/Ω_m (0.467 qC for baryons). φ ∝ a^(−p) gives p² − (3/2)p + μ = 0 and p = ¾(1 − √(1 − 16μ/9)). The radiation-plus-matter equation x(1+x)φ'' + (2 + 5x/2)φ' + μφ = 0 is hypergeometric with a + b = 3/2, ab = μ, c = 2, as written.
3. **Integration** (lower / upper mass; theirs agree to the digits quoted):

| case | (a) u(1100)/u_ini | (b) envelope/free | (c) drift/N5 |
|---|---|---|---|
| free | 0.994 / 0.740 | 1 | 1.018 / 0.183 |
| c = 0, C = 0.25 | 0.9851 / 0.7331 | 0.9812 / 0.9891 | 0.999 / 0.181 |
| portal, 0.25 | 0.9347 / 0.6944 | 0.8761 / 0.9263 | 0.892 / 0.170 |
| portal, 1 | 0.7750 / 0.5722 | 0.5829 / 0.7341 | 0.594 / 0.135 |
| portal, 10 | 0.0416 / 0.0259 | 0.0042 / 0.0362 | 0.0042 / 0.0066 |
| portal + DM, 0.25 | 0.6976 / 0.5132 | 0.4628 / 0.6449 | 0.471 / 0.118 |
| portal, −0.25 | 1.056 / 0.788 | 1.140 / 1.079 | 1.161 / 0.198 |

4. **Edges.** Lower (D = N5) at 7.40, 6.53, 3.89 ×10⁻³⁰ eV (c = 0 at 0.25; portal at 0.25 and 1) and upper (B) at 4.53, 2.12 ×10⁻²⁹ eV (portal 0.25, 1): confirmed.
5. **Negative C.** For C = −0.25, |m_x²| today is about 0.012 H₀² against m² ≈ 3×10⁷ H₀². m² + m_x² < 0 only early (z above roughly 1300 at the lower mass), where |m_x²|/H² ≤ 0.04, so growth is mild. No late instability.
6. **Screening.** 1 g/cm³ = 4.31×10⁻¹⁸ GeV⁴ (the task's 4.31×10⁻⁶ is a slip; R463's script is right). ρ_E = 2.37×10¹⁹ eV⁴, m_x = 2.0×10⁻¹⁸ √(qC) eV, m_x R_E = 6.5×10⁻⁵ √(qC). (m_xR)² = 6qCΦ follows from 8πG = M⁻².
7. **Fairness of the verdict.** "For c = 0 good to 2 % at C = 0.25 if dark matter does not couple; for the portal not" is fair, with S2's qualification. q_dm = c is one assumed value, and R463 labels it so.

Not rechecked: the analytic S formula and its quoted accuracy (their assert covers μ < 0.16), the free-fall phase fractions, table (d), C = 3 rows, the He binding share.

## R465

The quotes are at the stated places (paths are docs/theory.md, docs/plan.md, docs/bridges.md, proofs/quadratic_field.py): theory.md:143 and :59, plan.md:345, quadratic_field.py:17, bridges.md:36, :47, :52. All match.

**N4 reading: right, and it has a consequence the note does not state.** DD: α_E = d_g + 0.093 d_q with d_q = d_h − d_g, and c = d_g/d_q. N4 asks |α_E| ≤ 8.7×10⁻¹¹ with d_q = 0.028, hence c = −0.093 to within 3×10⁻⁹ (3.3×10⁻⁸ relative). That is the R448 loophole c ≈ −f_E (0.093 is DD's bulk-matter u, d charge; 0.081 is R448's rough Earth value of the same quantity). So:

- N4's scenario survives free fall only because the Earth's charge is tuned to vanish. The Earth-sourced ceiling of R448 gives no limit there, by construction.
- It does not follow that the scenario is allowed. The Sun's charge does not vanish (f_Sun ≈ 0.053). N4 has β = Δu/Δφ = 0.02; a Sun-sourced η would be about 9×10⁻⁸, and β exceeds the solar-source ceiling by about 400 to 1300 times. The solar limits (0.5 to 6×10⁻¹³) and f_Sun are R448's assumed values, not opened. This applies to a light, unscreened field with range of at least 1 AU.

Suggested sentence for R465: "N4 sits at c = −0.093, where the Earth does not source the field; a Sun-sourced free-fall limit (assumed size, not opened) would still exclude it by a factor of several hundred in β for a light unscreened field."

**Also:** R465 (c) says the edges depend on c and dark matter "at the percent to ten percent level". R463 computes more for coupled dark matter (lower edge 7.55 → 2.7×10⁻³⁰ eV at C = 0.25). Point to R463 there.
