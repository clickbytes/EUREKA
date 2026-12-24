# Transfer note T00 to the author of STO

2026-12-24. Read against STO commit `27f8d868ed16cc121bd908dd641cb5859611d6a4`. The STO repository was not edited. Each point is a question or a proposal. Nothing here is accepted by STO, and nothing here shows a contradiction in its core.

## Numbers to check

| # | STO item | Point | Size | Basis |
|---|---|---|---|---|
| 1 | N5 | The factor 0.952 between m_e/m_p and v/Λ uses only the up and down quarks. If every fermion mass follows v, the strange quark counts too. FLAG 2024 values give `fp` = 0.093(7) or 0.109(12), so the factor is about 0.91 or 0.89. | bounds that go through m_e/m_p weaken by 5–7 % | [R303](../experiments/R303/NOTES.md) |
| 2 | N5, used in N6, N7, N8, N12 | The clock bound 8.4 × 10⁻¹⁷ per year seems to use a result from which the source had already subtracted a quark-mass part. Recombined by hand it is about 1.0 × 10⁻¹⁶. | 15–25 % weaker | [R302](../experiments/R302/NOTES.md); correlations ignored; with point 1 as well about 1.1 × 10⁻¹⁶ |
| 3 | N4 (N10 reuses it, not checked) | If "Δφ = 1" in reduced Planck units means a canonical field, the code is off by √2, because it uses the field of Damour and Donoghue. The coupling limit 1.2 × 10⁻¹⁰ would become 8.7 × 10⁻¹¹, the cancellation 7 × 10⁻⁸ would become 3.3 × 10⁻⁸. | factor √2 and 2 | [R298](../experiments/R298/F05.md) |
| 4 | N5 table | Two rows are missing between today and z = 2: a methanol line at z = 0.89 (about 4 × 10⁻⁷, 2σ) and Oklo at 1.8 billion years (4 × 10⁻⁹; u and d quarks only, α fixed, with a second, non-zero solution near 10⁻⁸). Oklo depends strongly on a nuclear model and on the missing strange quark. | methanol: about 12 times below the 3σ figure of the quasar row, at another epoch; Oklo: not directly comparable | [R309](../experiments/R309/NOTES.md) |

## The point with the largest consequence

N12, big bang nucleosynthesis. A free field with N12's mass has not started to move under its own mass at nucleosynthesis. A positive quadratic coupling can only lower it on the way (estimate), so the shift during helium formation was at least the shift at recombination. With Y_p = 0.2458 ± 0.0013 (Aver et al. 2026) against 0.2467 ± 0.0002, and the response of Dent, Stern and Wetterich 2007, a +1 % shift of ln(v/Λ_QCD) predicts 3.8 to 5.2 % less helium than the standard value, where 0.4 ± 0.5 % less is seen. This disfavours N12's 1 % case by several standard deviations. It is conditional: deuteron binding response d ln B_D/d ln m̂ between −5 and −3; α, Yukawa couplings, baryon-to-photon ratio and three neutrino species fixed; Λ_QCD fixed (4.5 to 6.5 standard deviations if Λ follows v by 2/9); the strange quark and the errors of the response matrix not included. A response near zero or positive (about +0.5 to +3.7) would remove the tension. A second field that changes the shift between nucleosynthesis and recombination would also avoid it. The constraint of nucleosynthesis on this model was already studied by Fung et al. 2021. N12 already records 1.2σ and 3.3σ (SIRA M180). Those numbers are reproduced by the values of Feng et al., which use a helium error about three times larger. That this explains the difference is an inference; a different nuclear treatment was not traced. This follow-up has one derivation and one arithmetic check, not a second independent review. The helium bound does not constrain shifts below about 0.4 %. [R313](../experiments/R313/NOTES.md), section F05, and the [follow-up in its review](../experiments/R313/review.md).

The same helium value would add a row to the N5 table: |Δ ln(v/Λ)| < 4 × 10⁻³ at about 2σ, under the same conditions.

## Wording to consider

1. **E7.** "Every clock ratio drifts as f_A − f_B" is proved for ratios of rest masses. A hyperfine clock against an optical one moves as 1 − `fp` + k_g. The statement becomes general if f is read as the log-slope of the clock frequency. [R302](../experiments/R302/NOTES.md)
2. **S2, S4.** The "Higgs-made fraction" is defined for m = aΛ + bv and need not lie between 0 and 1. It is above 1 for the neutron–proton difference. The pion mass (log-slope 1/2) and a quartz resonator are not of that form. The log-slope covers all these cases: at fixed α and Yukawa couplings, without gravity, rates are homogeneous of degree one in v and Λ. [R303](../experiments/R303/NOTES.md), [R306](../experiments/R306/NOTES.md)
3. **E5 and O2.** The hole's own tick is a chosen reference frequency. O2 does not supply it, since a vacuum hole has zero trace outside the singularity. [R304](../experiments/R304/NOTES.md)
4. **E9, E9b.** They state no condition on v/Λ. As worded they hold when it is constant. [R300](../experiments/R300/NOTES.md)
5. **P2 and E6.** For a hot gas in a box the particles alone and the closed box give tick counts that differ by 3pV. The walls carry the difference. P2 could say so. [R308](../experiments/R308/NOTES.md)
6. **H4, C3 and A3.** Radiation is taken as traceless in H4 and C3. A3 gives an interacting plasma a trace. The effect is probably tiny and was not computed. [R305](../experiments/R305/NOTES.md)
7. **N1.** α is held fixed while all fermion masses follow v. At fixed high-energy couplings α moves by about 1.9 × 10⁻³ of the relative change in v (one loop, good to some tens of per cent), so the premise is good but not exact. [R301](../experiments/R301/NOTES.md)

## Offered results

1. **A link between v and Λ.** At fixed high-energy coupling and one loop, d ln Λ = (2/9) d ln v from the c, b and t thresholds. This is known (Damour and Donoghue 2010, section 7.5). STO notes the link (bridges.md, N5 caveat i) and treats the two as independent. Adopting the link as a named option would turn many of its bounds into one bound. [R298](../experiments/R298/F01.md) If only v moves, today's clocks then cap an apparent drift of G between 1.6 × 10⁻¹⁷ and 2.8 × 10⁻¹⁶ per year, depending on its definition. That is far below what lunar ranging can see. A confirmed drift above about 3 × 10⁻¹⁶ per year would contradict the clock bound or one of these premises: the link, only v moving, no extra force from the field. [R310](../experiments/R310/NOTES.md)
2. **An exact condition for H3.** The value u* ≈ 0.938 solves 3(1+u)J₁ = 8J₂, where Jₙ = ∫₀¹ aⁿ da / √(a(1−a)(ua²+ua+1+u)). The root is unique; the proof was given by the reviewer. u* = 0.9380036. [R305](../experiments/R305/NOTES.md)
3. **The clock of a hot gas.** Σmτ of a relativistic thermal gas runs at K₁(z)/K₂(z) of laboratory time, z = mc²/kT. This is the known mean of 1/γ. The thermal distribution is imported. [R308](../experiments/R308/NOTES.md)

## What STO does not contain

42 of the 45 cards name a law on which STO is silent. The sorting is in [R311](../experiments/R311/NOTES.md). It gives nine kinds of missing law. That number depends on how the laws are cut; a coarse cut gives five, of which four close 41 of the 42. Every addition would be imported. No listed route derives one from STO's principle. All five heat cards are silent at the level of the formula itself.

Two additions would clash with STO as it stands. Fixed mass ratios would remove its one local observable (O6). A metric as the only gravitational field clashes if a field that sets masses counts as gravitational. It then holds only in the frozen sector (E7).

These points come from work inside this project, with review by separate workers. That is not peer review.
