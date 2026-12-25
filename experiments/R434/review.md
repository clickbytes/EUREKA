# R434: separate review

2026-12-25. [Script](review_check.py): own integrator (RK4 in ln t), about 7 s. The reader wrote neither the notes nor the check. Published limits on w were not checked.

**Verdict.** The mathematics holds. The Oklo conclusion holds for a field that has not turned, inside the u, d premise. Two statements about the ways out need correction.

## MUST

1. **"At full coupling u(0.89) = 6.6×10⁻⁷ breaks methanol" is the worse orientation only.** The sign of sin θ₀ relative to the roll depends on which vacuum is ours. The other orientation gives u(0.89) = 4.0×10⁻⁷, inside 4.2×10⁻⁷. So coupling × 0.6 is not needed. Other r have tuned turns too: the limitation "not scanned" can be replaced.

   | r | ψ_i | x per year (ceiling / allowed vacuum) | u(0.89), better orientation |
   |---|---|---|---|
   | 2 | 0.674 | 1.8 / 1.2×10⁻¹⁷ | 3.1×10⁻⁷ |
   | 3 | 0.244 | 3.6 / 2.7×10⁻¹⁷ | 4.0×10⁻⁷ |
   | 4 | 0.109 | 5.4 / 4.2×10⁻¹⁷ | 4.3×10⁻⁷ (needs the 4.5×10⁻⁷ of SHOULD 3) |
   | 6 | 0.337 | 4.4 / 3.2×10⁻¹⁷ | 1.9×10⁻⁸ |
   | 10 | 0.052 | 10 / 7.9×10⁻¹⁷ | 1.9×10⁻⁷ |

   The way out is therefore a family of curves in (r, ψ_i), each finely tuned. It reaches near 8×10⁻¹⁷, not only 3.6×10⁻¹⁷.

2. **The strange quark is presented only as a way out.** In this model m_s follows v by the same fraction as m_u and m_d. A cancellation is not something the model can arrange: it is a fixed number of nuclear physics, and nobody here has found it. The term can also make Oklo much stronger. R309 quotes Flambaum and Shuryak: |δ(m_s/Λ)/(m_s/Λ)| < 1.2×10⁻¹⁰, about 30 times tighter (with a second solution near −0.6×10⁻⁹). Say "unknown, either way", not "ways out found".

## SHOULD

1. **"At most about 2.4×10⁻¹⁸" comes from one case** (r = 0.3, ψ_i = 1). Over the non-turning cases the cap reaches 3.2×10⁻¹⁸ (sin θ₀ at the ceiling) and 4.0×10⁻¹⁸ (allowed vacua). Write "about 4×10⁻¹⁸". On the second Oklo solution (10⁻⁸) it is then up to 1.0×10⁻¹⁷, not 6×10⁻¹⁸.
2. **The x column is a ceiling that the vacua do not reach.** The sign of V_N can be fixed: C < 0 (top), so θ = 0 is a maximum and sin θ₀ = sin((ψ₀ + 2πk)/10). The best allowed values give x = 1.2×10⁻¹⁷ (table says 2.0) for r = 0.3, ψ_i = 1.5; 3.7×10⁻¹⁷ (6.0) for r = 1, 0.5; and 3.6×10⁻¹⁷ (5.5) for r = 3, 0.5. So "that a suitable one exists is assumed" can be replaced by: it does not exist exactly; the drift is 1.3 to 1.7 times lower in these cases.
3. **Proton strange share.** All quark masses follow v here, so R317's fp = 0.09 to 0.11 applies: methanol 4.5×10⁻⁷, clocks 1.10×10⁻¹⁶. "Marginal at r = 1" then reads: met (u(0.89) = 3.1 to 4.0×10⁻⁷ for ψ_i = 0.5). At r = 3, ψ_i = 0.1 it is 4.5 to 8.3×10⁻⁷, also orientation dependent.
4. The DESI comparison (r ≈ 1 to 3) should say in the same sentence that those cases break u, d Oklo by a factor of tens unless tuned.

## Holds

- θ′ = √(3 Ω_DE (1 + w₀)) is exact. w is that of field plus Λ₀; ρ + p = θ̇²M²; M is the reduced mass.
- Rows recomputed, theirs in brackets: θ′ 0.1462 (0.146), 0.4405 (0.440), −0.398 (−0.40); 1 + w₀ 0.0102 (0.010), 0.0924 (0.092), 0.0755 (0.075).
- x = 1.99×10⁻¹⁶ √(1+w₀): chain, H₀ = 7.16×10⁻¹¹ per year and the factor 7/9 are right. The clock row of R317 limits u = ln(v/Λ), the same quantity. The free-fall ceiling is inherited from R432 and not rechecked.
- Oklo use: it limits (7/9)(δ/2)|cos θ(z = 0.14) − cos θ₀| directly. Lookback 1.76 Gyr. u, d only and the second solution are stated.
- Methanol limits μ = m_p/m_e, d ln μ = −(1 − fp) d ln(v/Λ). No strange-term or Sm model is involved.
- Tuned turn at r = 3: ψ_i = 0.2437, θ′ = −0.262, x = 3.59×10⁻¹⁷, w₀ = −0.967, width 0.0108 (0.17 % of the circle). Reproduced.
- Largest θ′ at r = 3: 1.083.
- A second escape, cos θ stationary inside the last 1.8 Gyr without a turn, was tried. With the sign of V_N above it needs a crossing of a maximum from rest, so it does not exist.
- Ω_m = 0.3 with Ω_DE = 0.7 and H(0) = 1 is consistent. Start at rest is reasonable under Hubble friction, given R426's small early forces. A uniform spread of ψ_i is an assumption, already listed.
