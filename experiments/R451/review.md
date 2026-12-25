# R451: review of R443 and R444

2026-12-25. One reviewer who wrote neither note. [Plan](PLAN.md), [check](check.py) (passes; R443 and R444 checks also rerun and pass). Papers read as arXiv PDFs; journal versions not compared. STO read at 1e99ddb and 867415b only.

## A. R443 (sensitivity of 229Th to quark mass)

### Holds

- arXiv:2112.13195 eqs. (2)-(5): K_α = ΔE_C/f, δE_S/E_S = −1.45 δm_q/m_q (its ref. [37], arXiv:0807.4943), K_q = 1.45(K_α − 1). Table I: K_α = −0.82e4, K_q = −1.19e4 (13%).
- −1.45 is the light-quark sensitivity of the total binding energy of nuclei with A ≤ 9 (entries −1.08 to −1.93).
- Beeks et al. K = +5900(2300) is positive (eq. 10: −18400 + 24300; same convention ΔE_C/E). The same relation would give about +8.6e3.
- "K_α neither bounds nor fixes the sign of K_q" follows.
- T = 0.94 to 16 years at σ = 1.1e-13, r = 2.2e-18 /yr.
- Hayes-Friar (nucl-th/0702048): "no obvious reasons to expect any enhanced sensitivity" to the strong interaction.

### MUST

1. **"2508.07266 neglects the strange quark" is false.** The paper sets δm_s/m_s = δm_q/m_q. Its eq. (12) has m_N coefficients 0.909 (Λ), 0.084 (m_q), 0.043 (m_s). Then 12×(0.084+0.043) − 6×0.5 = −1.48, the printed −1.5. Without strange it is −2.0. So:
   - delete "(the paper neglects the strange quark)", "Unless other quark masses carry −5.4" and "2508.07266 neglects it";
   - 0.89e4 includes a strange term tied to u,d. It is not a "u,d" value. The smallest printed u,d-only value in the table is 1.19e4 (T up to 12 yr). "0.9e4 to 1.5e5" must drop "u,d" or say "one end includes strange".
2. **Sum 6.4: real inconsistency; correct the wording.** Suggested:
   > In arXiv:2508.07266v4, eq. (30) gives δE_S/E_S = 7.9 δΛ/Λ − 1.5 δm_q/m_q, with m_s varied together with m_q. An energy whose only scales are Λ_QCD and the quark masses (fixed α) needs coefficients summing to 1; these sum to 6.4. The paper keeps only nucleon and pion mass derivatives (12 and −6, which sum to 6) and says it omits the Δ and vector-meson ones (footnote 2). Restoring them from Table III of 0807.4943 does not restore the sum, so that hadron-mass method does not by itself give a consistent Λ dependence. We would not use the −7 K_α on Λ. Journal version not checked.

   With k_q = −1.45 and the sum rule, the Λ coefficient of δf/f would be about −1.45 K_α, not −7 K_α.
3. **Sign in 0807.4943: real inconsistency in the printed text (v1 and v2); magnitude unaffected.** Eq. (1) and the text give E_so ≈ −1.04 MeV, E_b ≈ +1.04 MeV; eq. (2) with −0.22 and −1.45 then gives −1.28 MeV (1.6e5 in size; −1.23 MeV with the rounded 1 MeV). Eqs. (6), (7) print +1.2 MeV, +1.5e5. The prefactor in eq. (2), +1.3e5, is |E_so|/ω, so an absolute value was probably taken. Suggested:
   > The signs of eqs. (2), (6), (7) do not follow from the paper's stated E_so < 0; we read this as a dropped sign. The size is unaffected. Journal version (PRC 79, 034302) and any erratum not checked.

   Do not write "the magnitude agrees" without "to rounding". Do not use 2112.13195's negative K_q as confirmation: it uses a different split.

### SHOULD

1. The relation also assumes E_C does not depend on m_q. 0807.4943 itself gives δr/r ≈ 0.3 δm_q/m_q, and E_C goes as 1/r. With it, K_q = 1.45(K_α − 1) − 0.3 K_α (6.8e3 instead of 8.6e3 for Beeks). Our estimate, not printed anywhere I read.
2. "No published lower bound exists" → "none found in the papers read".
3. "The newer K_α flips its sign" → "would flip it, within the same assumption".
4. Add that the later Hayes-Friar-Möller paper (0805.2454) says the strong-interaction sensitivity cannot be predicted reliably and only upper limits can be set. It does not say there is none.

## B. R444 (audit of STO's N2, N5, N6)

### Holds

- N5 = 1.038e-16; the old 8.4e-17 is smaller by 1.236.
- plan.md:262 "2.9 and 1.3" → 2.3 and 1.06. plan.md:275 "3 years" → 2.4; "38" → 47. All three are stale from the old bound.
- plan.md:346 upper end 1e-12 → 1.24e-12, and 3.9 → 3.2.
- plan.md:11 "~1e-7" is stale (3.3e-8), but from the N4 unit correction, not the clock bound.
- Strange share: 1.09 to 1.11e-16; theory.md lacked the caveat that bridges.md had. The (b) judgement holds.
- Oklo, methanol and helium rows are in bridges.md, so the correction to R439 holds.

### MUST

1. **The window's lower end is not stale from the clock bound.** It is the drift at the upper mass edge, dv·ξH_rec/(1+z_rec)³ × K_q, with no clock bound in it. 1.4e-13 is the ξ = 1 sudden switch; the free field ξ = 3/2 gives 2.2e-13 with either bound. So "27 → 17-18" (18.1) is also a ξ matter. R444's formula "0.18 × N5 × 1.19e4" gives the right new number, but 0.18×8.4e-17×1.19e4 = 1.8e-13, not 1.4e-13. STO's `quadratic_field.py` reproduces all four values.
2. **The switch-off row is backwards.** Small by z ≈ 4 is a *stronger* requirement than small by z ≈ 0.9 (methanol) or 0.14 (Oklo), which are later times. The later bounds do not weaken or replace it. Delete "weaker than STO's own table allows" and the (b).

## Branch 867415b (STO follow-up)

The new numbers 2.3, 1.1, 2.4 years, 47, 3×10⁻⁸, 1.2·10⁻¹², 3.2 and the two new table values agree with the recomputation.

### MUST

1. plan.md, M180 note: "these figures were computed with the old clock bound ... With 1.04 × 10⁻¹⁶ the window is 2.2·10⁻¹³ to 1.2·10⁻¹², 3.2 to about 18 times below". Wrong for the lower end and the 18. Suggested:
   > *Noted 2026-12-25: the upper end 10⁻¹² and the ratio 3.9 used the old clock bound; with 1.04 × 10⁻¹⁶ they are 1.2·10⁻¹² and 3.2. The lower end does not depend on the clock bound: 1.4·10⁻¹³ (ratio 27) is the sudden switch ξ = 1; the free field ξ = 3/2 gives 2.2·10⁻¹³ (ratio 18). The months and the 1.4 to 2.3 used the old top and were not recomputed; a higher top needs fewer months.*
2. FINDINGS.md STO-CORR-02: "four dated notes mark figures that were computed with the old clock bound". The N4 note is not about the clock bound, nor is the M180 lower end. Suggested: "four dated notes mark stale figures, mostly from the old clock bound".
3. theory.md, the O6 table lead-in (unchanged text, now false): "each number is computed in `proofs/core_numbers.py`". The two new rows are not. Add "except the methanol and Oklo rows".

### SHOULD

1. theory.md N5: "the Oklo number is less than 2.2 × 10⁻¹⁸ per year" follows the strange-quark clause. Write "the u, d Oklo number". 
2. Same row: keep bridges.md's condition "taking the solution with no shift (another allows about 1 × 10⁻⁸)", in the N5 row and the table.
