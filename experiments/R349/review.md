# R349 · review 1

2026-12-25. Reviewer 1. [PLAN.md](PLAN.md), [NOTES.md](NOTES.md), [check.py](check.py).

Order kept: R, its gap, the kination integral and the sequestering variations were derived before NOTES.md was opened. check.py was run (PASS R349, under 1 s). STO was opened only for rows O5, C1, C5, H10, H12 at 27f8d868. No paper was opened: the action was taken from the notes and my brief (standard result, source not opened).

## Derived independently (κ = 1, x = ρ/ρ_c)

- Outside placement: Ḣ = −(1/2)(ρ+p)(1−2x), R = (1−3w)ρ + 2(1+3w)ρx + 4Λ. Gap to 4Λ − T: 2(1+3w)ρ²/ρ_c. Agrees.
- Inside placement: 2(ρ+Λ)((1+3w)ρ − 2Λ)/ρ_c. Agrees.
- Kination: a³ = a_b³(1+3ρ_c t²)^{1/2}, ∫gap a³dt = 16 a_b³ √(ρ_c/3) = 16C/√3. Agrees.
- Vary Λ: V₄ = σ'/(λ⁴µ⁴). Vary λ: ∫√g T = 4Λσ'/(λ⁴µ⁴). So Λ = ⟨T⟩/4 without the metric equation. It is general given: the measure √g of the Einstein-frame metric, V₄ finite and nonzero, λ entering only the protected sector as stated, and T the stress of all of that sector, **vacuum part included**, Λ excluded. ⟨R⟩ = 0 then needs the trace equation. Agrees.
- Jordan variables (κ² = λ⁻², Λ_J = Λ/λ⁴): the statements swap roles. Agrees.

## Findings

**1. ERROR (summary, H12 text).** "The difference does not shrink when the bounce density grows" holds only for w = 1. At fixed C = ρa^{3(1+w)} one has a_b³ ∝ ρ_c^{−1/(1+w)}, so ∫gap a³dt ∝ ρ_c^{(w−1)/(2(1+w))}. It vanishes as ρ_c grows for −1/3 < w < 1 (radiation: ρ_c^{−1/4}), is constant for w = 1 and grows for w > 1.
Replace the first summary sentence with: "Through the bounce of H12 the two forms differ; for a kination bounce the difference in ∫√g does not shrink when the bounce density grows (for w < 1 it does)."
The F05 reason and "We expected ... It is not" also need "for kination".
Also: relative to ∫√g T of the kination window the gap is 8/ln(4/x₀). It falls, but only logarithmically, with ρ_c.

**2. ERROR (H12 replacement text).** It drops κ. STO writes Λ = κ⟨T⟩/4, so "⟨R⟩ − (4Λ − κ⟨T⟩) = 2(1+3w)⟨ρ²⟩/ρ_c" is not consistent. It also does not name the placement.
Replace the last sentence with: "The form ⟨R⟩ = 0 is then different. With Λ outside the bounce factor, ⟨R⟩ − (4Λ − κ⟨T⟩) = 2κ(1+3w)⟨ρ²⟩/ρ_c for one fluid of constant w (with Λ inside, the same up to order Λ/ρ_c). For a kination bounce the integral of this over 4-volume does not depend on ρ_c."

**3. ERROR (sign, F01 consequence).** For w = 1, T = −ρ + 3p = 2ρ > 0. So V₄⟨T⟩ = +(2C/√3) ln(4/x₀), not V₄⟨−T⟩. The second formula, V₄⟨R − 4Λ⟩ = −(2C/√3)(ln(4/x₀) − 8), is right.
Replace "V₄⟨−T⟩" with "V₄⟨T⟩".

**4. ERROR (F03, split placement).** "V does not drop out under either form: the bounce equation keeps −(2ρV + V²)/(3ρ_c)" is wrong for ⟨R⟩ = 0. There ⟨R⟩ = 0 gives Λ = −V + V²/ρ_c − (terms in ρ and ρV)/4, which cancels the pure V² term. What is left is −2ρV/(3ρ_c) locally and an average ∝ ⟨ρV⟩/ρ_c. For pure vacuum H² = 0 under ⟨R⟩ = 0, while Λ = ⟨T⟩/4 gives H² = −V²/(3ρ_c).
Replace the bullet with: "If V is inside the bounce factor and Λ outside, V does not drop out fully. Under Λ = ⟨T⟩/4 the equation keeps −(2ρV + V²)/(3ρ_c). Under ⟨R⟩ = 0 the V² term cancels, but terms in ρV/ρ_c remain."
So vacuum energy does separate the forms in this placement, in favour of ⟨R⟩ = 0. The conclusion "does not decide" then rests on rejecting the placement. The reason given (V and Λ multiply the same √g) is sound and should be stated as the premise. check.py tests only dV ≠ 0 in the general expression.

**5. GAP (P1 against placement (a)).** P1 says the correction has no Λ, but in (a) the correction to H² contains (ρ+Λ)²/ρ_c. These are compatible only if the premise is about the action or the operator E(g) before solving for H². Also, (b) treats Λ and matter differently although both are sources. F03 puts V outside in (b) too, while V comes from the same L as matter.
Add after the P1 table: "P1 is a statement about the gravity operator E(g), not about H² written in terms of ρ and Λ. In placement (a), H² contains (ρ+Λ)² and P1 still holds. Placement (a) is the one that follows if the gravity side sees the total source; (b) is kept only for comparison."
If (a) is adopted as the main case, quote its gap in H12. No covariant action was opened, so this stays a premise.

**6. OK with a suggestion (P1 against P2).** The argument from ρ_c ∝ M⁴ is right and can be made stronger: a correction whose only dimensionful constant is the Planck mass of the metric it is built from is unchanged by the constant rescaling, so it cannot depend on λ. P2 needs a second, fixed scale. The premise that ρ_c comes from no other scale should be named. Not proved: that a quantum-gravity correction leaves the sequestering variations and the classical global variables as they are.

**7. OK (cutoff numbers).** ∫ρa³dt over the window is (C/√3) ln(4/x₀). A singular history cut at ρ_cut gives (C/√3) ln(ρ_cut/ρ_edge), so ρ_cut = 4ρ_c. Under ⟨R⟩ = 0 the logarithm is reduced by 8, giving 4e⁻⁸ρ_c = 1.34 × 10⁻³ ρ_c, 3.5 decades lower. This holds for Λ outside, pure kination, leading order in x₀. It is an equivalent number for Λ, not a density where anything happens. Add "for pure kination".

**8. OK / WORDING (local version).** ⟨R⟩ = flux ratio and Λ = ⟨T⟩/4 + ⟨R⟩/4 − ⟨E⟩/4 follow (κ = 1; KPSZ not opened by me, footnote on infinite V₄ not checked). "Nothing is measurable from it": ⟨E⟩ depends on the history, so replace with "one constant Λ cannot separate the flux from ⟨E⟩".

**9. WORDING (F04).** "As a limit both averages go to 0" is true for the single kination bounce with Λ → 0, not for any infinite ends (de Sitter ends give nonzero limits). Add "for the kination bounce above". This also means the gap in the averages, unlike the gap in the integral, vanishes there. "Two singular or turnaround ends": a turnaround is not an end; write "two singular ends".

**10. WORDING (O5 text and reasons).** "Fails where the gravity equation is modified" is conditional. Write "and need not hold where the gravity equation is modified by a term free of the global variables, as at the bounce of H12". "H12's cutoff 4ρ_c is correct only in this form" is agreement with the existing text, not independent support; say so. The claim that C3 and H1 to H11 are computed from this form was not checked by me.

**11. GAP (check.py, small).** The two variations giving Λ = ⟨T⟩/4 are not asserted; only the combined identity with s is. The F03 "sum" assert is an identity, (T − 4V)/4 + V = T/4, and does not test ⟨R⟩ = 0.

## Verdicts

| Target | Verdict |
|---|---|
| F01 gap | formulas confirmed; fix sign (3) and limit ρ_c-independence to w = 1 (1) |
| F02 which form | confirmed, conditional on P1 and finite V₄; wording of P1 (5) |
| F03 vacuum energy | confirmed for the sum-only placement; split-placement statement wrong (4) |
| F04 finite or repeating | accept with (9) |
| F05 proposal | recommendation supported as conditional; replacement text needs (2) and (10) |

The plan's failure criteria are not met: the gap is nonzero, and under P1 the forms are not equally derived. Weakest step: P1 for an effective bounce with no covariant action.
