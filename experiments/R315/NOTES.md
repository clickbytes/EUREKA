# R315 notes: does the helium limit on v/Λ stand?

2026-12-24. [Plan](PLAN.md) · [sources](sources.md) · [check](check.py) · [run](RUN-001.md). Known physics. No novelty claim. No refit.

Notation: x = Δln(v/Λ) during helium formation against today. S = d ln Y_p / d ln(v/Λ). k_d = d ln(B_D/Λ) / d ln(m_q/Λ), m_q = (m_u + m_d)/2.
Held fixed: α, Yukawas, G_N Λ², baryon-to-photon ratio η, species. Then m_e, m_u, m_d are all ∝ v.

## F01 · Second derivation

Done from arXiv:0705.0696 (Tables 1, 4, 5) before the R313 folder was opened.

- Table 1, ⁴He row: τ_n 0.73, m_e −0.71, Q 1.55, m_N −0.07, B_D 0.68, B_T, B_³He, B_⁴He 0.
- Table 4: τ_n goes as ⟨φ⟩⁴, m_e^1.52, (m_d − m_u)^−10.4; Q as (m_d − m_u)^1.59; m_N as m̂^0.048; B_D as m̂^−4 (that is k_d = −4).
- G_F through τ_n: +2.92. m_e: 1.52·0.73 − 0.71 = +0.40. m_d − m_u: −10.4·0.73 + 1.59·1.55 = −5.13. m_N: −0.003. Deuteron: 0.68 k_d.

**S = −1.81 + 0.68 k_d.** At k_d = −4: −4.53. Table 5 gives 2.9 + 0.40 − 5.1 − 2.7 = −4.5.

Comparison with R313 F05 and its review: same columns, same terms, same S(−4), same measurement shift. They write −1.8 + 0.68 k_d. **The derivation stands.** It uses the same matrix, so it checks the arithmetic and the reading, not the matrix.

Measurement: Y_p = 0.2458(13), standard 0.2467(2). Δln Y_p = −0.0037 ± 0.0054.

## F02 · Deuteron response

All converted to k_d at fixed Λ. "S" and limits use the Dent sum; limits are 2σ on x; z is the distance of x = +1 % from the measurement, measurement errors only.

| Source | k_d | S | x range (%) | z(+1 %) |
|---|---|---|---|---|
| Berengut et al. 2013, chiral NNLO | −0.86 (+0.45, −0.50) | −2.40 | −0.29 to +0.60 | 3.8 |
| Flambaum and Wiringa 2007, AV28 / AV14 / AV18+UIX | −0.75 / −0.84 / −1.39 | −2.3 to −2.8 | −0.30 to +0.62 (−0.75) | 3.7 to 4.5 |
| Carrillo-Serrano et al. 2012, one-boson exchange | −0.91 | −2.43 | −0.29 to +0.59 | 3.9 |
| Bedaque, Luu, Platter 2011 | −2.67 ± 0.85 (converted) | −3.62 | −0.19 to +0.40 | 6.1 |
| Epelbaum et al., chiral NLO (quoted by Berengut) | −2.8 ± 1.2; −2.9 ± 1.8 | −3.7 | −0.19 to +0.39 | 6.3 |
| Kaplan–Savage–Wise (quoted by Berengut) | −7 ± 6 | −6.6 | −0.11 to +0.22 | 11.6 |
| Dent et al. 2007 adopted | −5 to −3 | −4.5 | −0.16 to +0.32 | 7.8 |
| Meyer and Meißner 2024, cubic fit to lattice points (Dent sum at their k_d, **not their limit**) | +4.7 (computed here; no error) | +1.4 | −1.05 to +0.52 | 3.2 |

Conversions. Bedaque eq. 1.1: k_d = m_π/(2 B_D) × (−0.085 ± 0.027 MeV per MeV). Meyer and Meißner eq. 3.8: slope 0.149 at the physical point, so d ln B_D/d ln M_π = 9.35 and k_d = half of it. The fit is mostly to lattice points at large pion mass; its sign is opposite to every effective-theory value above (Burns et al.'s one-boson model also has B_D growing with v; Meyer and Meißner's own more detailed one-boson model is nearly flat), and the paper itself says that a bound deuteron on the lattice is disputed.

**Window where a 1 % shift survives 2σ:** +1 % needs k_d in [0.55, 3.70]; −1 % needs k_d in [1.63, 4.77].

**The R313 bound |x| < 0.4 % is too tight for the newer effective-theory value.** With k_d = −0.86 the 2σ range is −0.29 % to +0.60 %. At k_d = −0.41 (upper error) S = −2.09. The envelope over every k_d ≤ −0.41 is the limit to quote (F05).

The negative sign of Berengut's value has a named premise: resonance saturation for the quark-mass dependence of the short-range contact terms. They say its uncertainty is not included, and that earlier naturalness-based analyses used different ranges.

## F03 · Strange quark

m_s follows v, so m_s/Λ shifts too.

- Flambaum and Shuryak 2003, eq. 30: δQ_d/Q_d ≈ −17 δm_s/m_s (deuteron binding Q_d), from a σ-meson exchange model. Coc et al. 2007 use −17 (their combination gives −16 to −19).
- Added to k_d = −0.86 this gives S ≈ −14 and |x| below about 0.1 %.
- Berengut et al. 2013 (Table I and text) find the strange-quark variation of the meson masses smaller than its uncertainty, and doubt that the σ depends strongly on m_s. They give no strange response for B_D.
- Dent et al. leave it out.

**Status: blocked.** The published size runs from "not resolved from zero" to −17. The missing item is a controlled d ln B_D / d ln m_s. The large estimate would tighten the limit. No opened source gives a large positive value, which is what would be needed to cancel.

## F04 · Other response calculations

| Calculation | S | z(+1 %) with the 2026 helium |
|---|---|---|
| Dent et al. 2007 (k_d = −4) | −4.5 | 7.8 |
| Berengut et al. 2013, eq. 7.7 (all masses with v) | −4.0 ± 0.3 | 6.8 |
| Fung et al. 2021, Table 2: 2.9 + 0.40 − 5.9 − 1.0 | −3.6 | 6.0 |
| Meyer and Meißner 2024, eq. 6.1, per ln v | −1.20 | 1.6 |
| same, roughly per ln(v/Λ) (divided by 0.75; not exact, since B_D, m_N and the QED part of Q do not scale with Λ in their model) | about −1.6 | 2.3 |

- **Berengut's −4.0 is not built like the Dent sum.** It adds only the neutron lifetime and the binding and scattering-length terms. The direct Q and m_e columns are not in it. They are 1.59·1.55 − 0.71 = +1.75. The Dent sum at their k_d = −0.86 gives −2.4, and −4.0 + 1.75 = −2.25. So the agreement of −4.0 with −4.5 is partly accidental. This reading is from their section 7 text; their code was not seen.
- Meyer and Meißner give −1.2 per ln v. Dent's sum at their k_d would give +1.4. **Leading open question (an inference, not proved, and not called an error of theirs):** their deuteron slope d ln B_D/d ln v ≈ 9.35 × 0.625 = 5.8 adds +3.9 in Dent's matrix, while the Dent terms without the deuteron, with their Q slope 1.87/1.29 = 1.45 (also in τ_n), give about −1.35, near their −1.2. So their helium seems to carry almost no deuteron-bottleneck dependence. The paper describes B_D in the forward n+p → dγ formula; no mention of the reverse rate or reaction Q-values was found (Bedaque et al. state that they vary Q-values). A = 3, 4 binding and a_s do not explain the gap.
- Burns et al. 2024 use PRyMordial, a one-boson-exchange deuteron and Λ ∝ v^0.25. No slope was extracted.

**The authors' own limits** (rechecked in the opened texts):

| Paper | Own limit | Note |
|---|---|---|
| Meyer and Meißner 2024, Table 1 | He (PDG, 2σ): −1.4 % ≤ δv/v ≤ +2.6 %. D: −0.47 % to −0.13 % | D excludes +1 %; it also excludes 0, so this D baseline is not reliable enough to carry a verdict |
| Berengut et al. 2013, sec. 7 | \|δv/v\| < 0.9 % (He 0.000 ± 0.009, apparently 1σ) | He 0.249 ± 0.009 |
| Burns et al. 2024 (v2), conclusions | −0.1 % < δv/v < +0.8 % (their He result, PDG, 2σ) | abstract says about 0.01 |
| Bedaque et al. 2011 | −1 % ≲ δm_q/m_q ≲ +0.7 % | m_e and other parameters held fixed, so not a limit on v |
- Coc et al. 2007 give limits on the Yukawa coupling in a dilaton scenario; not directly comparable.

## F05 · Gate G1

**Verdict: +1 % disfavoured, conditionally, not excluded; Meyer-Meissner 2024 helium still allows it.** (1.6 to 2.3σ with the 2026 helium; their deuterium does not allow it.) Do not use the gate as a hard stop.

**Quoted limit (about 2σ): −3.5·10⁻³ < Δln(v/Λ) < +7·10⁻³**, or |Δln(v/Λ)| < 7·10⁻³ as one number. It is the envelope of the Dent sum over every k_d ≤ −0.41 (computed −3.4·10⁻³ to +6.9·10⁻³, rounded outward).

- Conditions: k_d ≤ −0.4; α, Yukawas, G_N Λ², η and three neutrino species fixed; strange quark and errors of the matrix left out; Y_p = 0.2458 ± 0.0013.
- **It is not a bound if k_d is positive.** Meyer and Meißner do not reproduce it (about −1.0 % to +2.0 % in v/Λ after the rough conversion by 0.75).
- k_d is negative in the effective-theory and most potential-model values. It is positive in the lattice fit of Meyer and Meißner and in the one-boson model of Burns et al. Meyer and Meißner's own more detailed one-boson model is nearly flat. The negative chiral value rests on resonance saturation for the contact terms.
- Within the Dent matrix and k_d ≤ −0.41, +1 % predicts 2.1 to 5.2 % less helium than standard, where 0.4 ± 0.5 % less is seen: at least 3σ. At k_d = 0 it is 2.7σ.
- What changes the answer: k_d between about +0.55 and +3.7; the Meyer–Meißner calculation; a second field that changes the shift between BBN and recombination; a changed η or number of species (not studied here).
- The large strange-quark estimate does not rescue it (it tightens).
- The Dent and Berengut matrices with effective-theory deuteron input disfavour +1 %; Meyer and Meißner's helium does not.
- These σ values are not a significance.

**Weakest step:** the negative deuteron response together with the reliance on the 2007 matrix for the split of the helium slope. The Meyer–Meißner difference is not resolved.

## Corrections (after [review](review.md), 2026-12-24)

- The first version did not list the authors' own limits (now in F04).
- It said k_d is negative in "all effective-theory and potential-model values opened". Wrong: Burns et al.'s one-boson model has positive k_d.
- It proposed |x| below about 0.6 % (the value at k_d = −0.86) and a gate "no, at 1 %". Replaced by the envelope limit and the verdict above.
- It said weak or n+p → dγ rates in Meyer–Meißner differ "by more than k_d". Replaced by the inference in F04.
- It treated the division by 0.75 as exact. It is a rough conversion.
- docs/STO-T00-TRANSFER.md says a response "near zero or positive" removes the tension, and quotes 0.4 %. Near zero does not (z = 2.7 at k_d = 0), and 0.4 % is superseded by 0.7 %. That file is outside this note and was not edited here.
