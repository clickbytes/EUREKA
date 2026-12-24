# R315 review (independent)

2026-12-24. Opened first: arXiv:2403.09325v3 and arXiv:1301.1738, then the notes. Also opened in part: 1012.3840, 2402.08626, 0705.0696 (Tables 1, 4). `check.py` replays with PASS. Helium measurement values were not rechecked.

## Extraction from the two main sources

| | Meyer, Meißner 2024 | Berengut et al. 2013 |
|---|---|---|
| Deuteron | cubic lattice fit, slope dB_D/dM_π = +0.149 at the physical point: B_D grows with v. Their appendix one-boson model gives an almost flat, slightly falling B_D | K^q = −0.86 (+0.45, −0.50): B_D falls with m_q; contact terms by resonance saturation, whose own uncertainty is not included |
| Helium slope | dlnY_p/dln v = −1.20 (eq. 6.1) | −4.0 ± 0.3 (eq. 7.7) |
| Fixed, scaling | Yukawas; Λ ∝ v^0.25, applied to M_π only in what is described; QED part of Q fixed in MeV | all masses ∝ v relative to Λ; gauge and Yukawa couplings fixed |
| Included | G_F, m_e, Q, g_A, m_N, B_D and a_s in n+p → dγ | τ_n (G_F, m_e, Q, g_A), B_D, a_s, A = 3, 4 binding |
| Own limit | He, 2σ: −1.4 % ≤ δv/v ≤ +2.6 %. D, 2σ: −0.47 % to −0.13 % | \|δv/v\| < 0.9 % (He 0.000 ± 0.009, apparently 1σ, He 0.249 ± 0.009) |

## Findings

**OK.** Dent entries and S = −1.81 + 0.68 k_d. Berengut k_d = −0.86 with its sign. Bedaque k_d = 139.57/(2 × 2.2246) × (−0.085) = −2.67 ± 0.85. The fit conversion k_d ≈ +4.7 (with their M_π = 138.03 it is 4.62; immaterial). z(+1 %) = 1.6 and 2.3. The reading that Berengut's −4.0 omits the direct Q and m_e terms (+1.75). A = 3, 4 binding and a_s do not explain the slope gap: Berengut's Table VII has 0.01, 0.01, 0.00, 0.01 for them in Y_p.

**ERROR 1. The authors' own limits are missing.** Add to F04: Meyer–Meißner He −1.4 % to +2.6 % and D −0.47 % to −0.13 % (2σ, per ln v); Berengut |δv/v| < 0.9 %; Burns (v2 or later, their He, PDG) −0.1 % to +0.8 %; Bedaque −1 % to +0.7 % in m_q with m_e held fixed, so not a v limit. Meyer–Meißner's deuterium excludes +1 % (their range also excludes 0, so their D baseline is not reliable enough to carry a verdict).

**ERROR 2. F05 "k_d negative (all effective-theory and potential-model values opened)".** Burns et al.'s one-boson model has B_D growing with v (very large for δv > 0, unbound for δv < 0), and Meyer–Meißner say it agrees with their lattice fit. Fix: "negative in the effective-theory and most potential-model values; positive in the lattice fit of Meyer–Meißner and the one-boson model of Burns et al. Meyer–Meißner's own more detailed one-boson model is nearly flat."

**ERROR 3 (existing note, docs/STO-T00-TRANSFER.md).** "A response near zero or positive (about +0.5 to +3.7)" is wrong: at k_d = 0, z = 2.7. Only about +0.55 to +3.7 rescues +1 %. The "0.4 %" and "4 × 10⁻³" there and in the next paragraph are superseded.

**GAP 1. Why Meyer–Meißner differ (inference, not proved).** Their B_D slope is d ln B_D/d ln v ≈ 9.3 × 0.625 = 5.8. With Dent's 0.68 that adds +3.9 to the helium slope. The Dent terms without the deuteron, with their Q slope 1.87/1.29 = 1.45 in place of 1.59, give about −1.35, close to their −1.20. So their helium seems to carry almost no deuteron-bottleneck dependence. The paper describes B_D entering the forward n+p → dγ formula and never mentions the reverse rate or reaction Q-values (Bedaque state that they vary these). Rate changes elsewhere are not the explanation on Dent's or Berengut's matrices. Add as the leading open question; do not call it an error of theirs.

**GAP 2. The sign of k_d has a named premise.** Berengut's negative value rests on resonance saturation for the quark-mass dependence of the contact terms. They say that this uncertainty is not included, and that earlier naturalness-based analyses allowed much wider ranges. Put this among the conditions.

**WORDING 1.** "Same, divided by 0.75": the model does not scale B_D, m_N or the QED part of Q with Λ, so the conversion is not exact. Write "−1.2 per ln v; roughly −1.6 per ln(v/Λ)".

**WORDING 2.** The range [−1.05, +0.52] % in the F02 row for Meyer–Meißner is the Dent sum with their k_d, not their limit. Label it so.

**WORDING 3.** "Most published response calculations" is better as: "the Dent and Berengut matrices with effective-theory deuteron input disfavour it; Meyer–Meißner's helium does not."

## The single limit for a table

**−3.5 × 10⁻³ < Δln(v/Λ) < +7 × 10⁻³ (about 2σ)**, or |Δln(v/Λ)| < 7 × 10⁻³ if one number is needed. This is the envelope of the Dent sum over every k_d ≤ −0.41. Conditions: k_d ≤ −0.4; α, Yukawas, G_N Λ², η, three neutrino species fixed; strange quark and matrix errors left out; Y_p = 0.2458 ± 0.0013. It is not a bound if k_d is positive, and it is not reproduced by Meyer–Meißner (about −1.0 % to +2.0 % in v/Λ after the rough conversion).

## Verdict G1

"+1 % disfavoured, conditionally; not excluded" is fair, provided the same sentence says that the most recent dedicated calculation allows it on helium (1.6 to 2.3σ with 2026 helium) while its deuterium does not. Do not use it as a hard stop.

**Weakest step:** the negative deuteron response together with the reliance on the 2007 matrix for the split of the helium slope. The Meyer–Meißner discrepancy is not resolved.

## Replacement paragraph for "The point with the largest consequence"

N12, big bang nucleosynthesis. A free field with N12's mass has not started to move under its own mass at nucleosynthesis. A positive quadratic coupling can only lower it on the way (estimate), so the shift during helium formation was at least the shift at recombination. With Y_p = 0.2458 ± 0.0013 (Aver et al. 2026) against 0.2467 ± 0.0002, and the response matrix of Dent, Stern and Wetterich 2007, a +1 % shift of ln(v/Λ_QCD) predicts 2.1 to 5.2 % less helium than standard, where 0.4 ± 0.5 % less is seen: at least 3 standard deviations. The 2σ range is then about −0.35 % to +0.7 %. This is conditional: deuteron binding response d ln(B_D/Λ)/d ln(m_q/Λ) between −5 and −0.4 (effective-theory values; their sign rests on an assumption about short-range nuclear forces); α, Yukawa couplings, G_N Λ², baryon-to-photon ratio and three neutrino species fixed; strange quark and errors of the matrix not included. It is not an exclusion. A response between about +0.55 and +3.7 removes the tension. The dedicated calculation of Meyer and Meißner 2024, with a positive response from lattice points, finds a much weaker helium slope: its helium leaves +1 % at about 1.6 to 2.3σ, although its deuterium disfavours it. We have not resolved this difference. A second field that changes the shift between nucleosynthesis and recombination would also avoid the bound. Fung et al. 2021 already studied the constraint on this model; N12 records 1.2σ and 3.3σ (SIRA M180), reproduced by the values of Feng et al., which use a helium error about three times larger (that this explains the difference is an inference). See [R315](../R315/NOTES.md) and its [review](../R315/review.md).

The paragraph after it should read: |Δ ln(v/Λ)| < 7 × 10⁻³ at about 2σ, under the same conditions; the sentence that the bound does not constrain shifts below 0.4 % should say 0.7 %.
