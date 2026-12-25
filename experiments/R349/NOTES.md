# R349 · Which form of the closure survives a bounce? Notes

Plan: [PLAN.md](PLAN.md). Check: [check.py](check.py). Sources: [sources.md](sources.md). Run: [RUN-001.md](RUN-001.md). Status: corrected after [review 1](review.md) and [review 2](review-2.md); the corrected text has not been reviewed again.

**Summary.** Q1 is answered only under a named premise (P1), and the author still chooses. P1 says that the bounce term belongs to gravity and contains neither Λ nor the matter scale λ, with the matter-loop part of the Planck mass small; then Λ = κ⟨T⟩/4 follows in the global version and ⟨R⟩ = 0 is a different statement. For a kinetic bounce the difference in the 4-volume integral does not shrink when the bounce density grows, while for w < 1 it does. A closed universe in which every singularity is replaced by a bounce goes on repeating, so the global form has no finite history in this model yet.

Notation: κ = 1 (reduced Planck units), T = −ρ + 3p, x = ρ/ρ_c, ⟨·⟩ the 4-volume average, C² = ρa⁶ for kination.

## F01 · The gap

Proved here, for the flat effective bounce H² = (ρ/3)(1 − x), ρ̇ = −3H(ρ + p), p = wρ.

Λ can enter in two ways. (a) is the main case: a gravity operator cannot tell Λ from the other sources. (b) is kept for comparison.

| Placement | R |
|---|---|
| (b) Λ/3 added outside the bounce factor | 4Λ − T + 2(1+3w)ρ²/ρ_c |
| (a) Λ added to ρ inside the factor | 4Λ − T + 2(ρ+Λ)(ρ+3p−2Λ)/ρ_c |

So in (b): ⟨R⟩ − (4Λ − ⟨T⟩) = 2(1+3w) ∫ρ²a³dt / (ρ_c ∫a³dt).
In (a) the integrand is 2(ρ+Λ)((1+3w)ρ − 2Λ)/ρ_c. It differs from (b) by terms of order Λ/ρ_c.

- The gap is positive for every w > −1/3 in (b). It is zero only at w = −1/3, or in general relativity (no ρ² term).
- Kination, exact: ρ = ρ_c/(1+3ρ_c t²), a³ = a_b³(1+3ρ_c t²)^{1/2}. Then V₄ × gap = (16/√3) a_b³ √ρ_c = 16C/√3, with V₄ = ∫a³dt.
- C is fixed by the matter far from the bounce. So **for kination the gap in the integral does not depend on ρ_c**. A higher bounce density does not remove it.
- **Kination only.** For constant w, with C = ρa^{3(1+w)}, the integral goes as ρ_c^{(w−1)/(2(1+w))}. It vanishes as ρ_c grows for −1/3 < w < 1 (dust ρ_c^{−1/2}, radiation ρ_c^{−1/4}) and grows for w > 1.
- Compared with V₄⟨T⟩ of the same kination window the gap is 8/ln(4/x₀). It falls with ρ_c, but only logarithmically.
- Why: Ra³ = 6 d(a³H)/dt − 6a³H². Through a bounce a³H goes from −C/√3 to +C/√3. A singular history has no such passage. The jump gives 12C/√3 and the changed H² gives 4C/√3.
- Consequence for H12. V₄⟨T⟩ through the bounce is (2C/√3) ln(4/x₀), x₀ the value of x where the window starts. V₄⟨R − 4Λ⟩ is −(2C/√3)(ln(4/x₀) − 8). So H12's "cutoff at 4ρ_c" is right for Λ = ⟨T⟩/4. Under ⟨R⟩ = 0, for pure kination and placement (b), the same bounce would act as a cutoff at 4e⁻⁸ρ_c ≈ 1.3 × 10⁻³ ρ_c. That is 3.5 decades lower. It is an equivalent number for Λ, not a density where anything happens.

Assumptions: the flat equation is used near the bounce. A closed space is needed by the global form (H5). If the curvature term −k/a² stands outside the bounce factor, the gap formula is unchanged. The actual closed-space equation of loop quantum cosmology has another form and was not treated. For kination k/(a_b²ρ_c) goes as ρ_c^{−2/3}, so curvature at the bounce is small for large ρ_c (an estimate).

## F02 · Which form is derived

The global action of Kaloper and Padilla (eq. 11) is
S = ∫√g [R/2 − Λ − λ⁴L(λ⁻²g^{µν}, Φ)] + σ(Λ/(λ⁴µ⁴)).

**From the two global variations alone** (their eq. 14). Vary Λ: V₄ = σ'/(λ⁴µ⁴). Vary λ: 4Λσ'/(λ⁴µ⁴) = ∫√g T. So Λ = ⟨T⟩/4. No gravity equation is used. Known (their eq. 14); what we add is only the remark that it survives a change of the gravity side.

For a correction S_c = ∫√g L_c without Λ the two variations give exactly 4Λ − ⟨T⟩ = ⟨λ ∂L_c/∂λ⟩. The step from P1 to Λ = ⟨T⟩/4 is therefore immediate. The whole question is whether P1 is true of the bounce.

**⟨R⟩ = 0** needs one more step: the trace of the metric equation, integrated. With a corrected equation G + Λg + E = T, this gives ⟨R⟩ = 4Λ − ⟨T⟩ + ⟨E^µ_µ⟩ = ⟨E^µ_µ⟩. For the bounce this is the gap of F01.

**The other set of variables.** Put g_J = λ²g, κ² = 1/λ², Λ_J = Λ/λ⁴. This is how Kaloper, Padilla, Stefanyszyn and Zahariade write it (their eq. 3):
S = ∫√g_J [κ²R_J/2 − Λ_J − L(g_J, Φ)] + σ(Λ_J/µ⁴).
Here the variation of κ² gives ⟨R_J⟩ = 0 directly, and Λ_J = ⟨T⟩/4 needs the trace equation. There is no contradiction: a change of κ² at fixed g_J is a change of λ together with a constant rescaling of g. So the κ² equation is the λ and Λ equations combined with the integrated trace equation (checked in check.py).

In general relativity the two are therefore one theory. A modification separates them.

| Premise about the correction | Exact statement |
|---|---|
| **P1.** Built from g and the bare Planck mass only; no λ, no Λ (Einstein variables) | Λ = ⟨T⟩/4. Then ⟨R⟩ = ⟨E⟩ ≠ 0 |
| **P2.** Built from g_J only, with no κ² (Jordan variables) | ⟨R_J⟩ = 0. Then Λ_J differs from ⟨T⟩/4 |
| Anything else | neither form in general |

P1 is a statement about the gravity operator E(g), not about H² written in ρ and Λ. In placement (a) H² contains (ρ+Λ)² and P1 still holds.

**Why we take P1.** In the sequestering construction λ multiplies only the matter sector. A quantum-gravity correction belongs to the gravity side. A correction whose only dimensionful constant is the Planck mass of the metric it is built from does not change under the constant rescaling, so it cannot depend on λ. The premise is that ρ_c comes from no other scale. The bounce density of loop quantum cosmology is proportional to the fourth power of the Planck mass (standard result, source not opened); in the Jordan variables it is proportional to κ⁴. P2 would need a second, fixed scale. The physics of the choice is that ρ_c follows the gravitational Planck mass and not the particle masses.

**Matter loops.** KP's matter regulator couples to λ²g, so matter loops add δλ²∫√g R/2 and the observed M_Pl² is M² + δλ². In general relativity this changes nothing. With a correction built from the bare M it gives 4Λ − ⟨T⟩ = (δλ²/M²)⟨E⟩. So P1 reads: **built from g and the bare Planck mass, with the matter-loop part of M_Pl² a small fraction.** If instead all of the gravity action came from matter loops, it would carry λ and P1 would fail.

This is a premise, not a theorem. We opened no covariant action for the effective bounce. P1 needs the ρ² term to sit on the gravity side; written as a matter contact interaction of another form than λ⁴L(λ⁻²g, Φ), neither closure follows in general. The whole matter content, the rolling scalar included, must be in the protected sector. We have not shown that a quantum-gravity correction leaves the classical global variables and their variations as they are.

**The local version** (KPSZ eqs. 7 to 10). Under P1 the correction depends on κ², through g = (κ²/M²)g_J. The local κ² equation fixes a ratio of 4-form fluxes, and together with the integrated metric trace the correction cancels: Λ − ⟨T⟩/4 = ΔΛ, the flux ratio. So **zero flux means Λ = ⟨T⟩/4**, and then ⟨R⟩ is not zero. In KPSZ's notation C5's identity ΔΛ = κ²⟨R⟩/4 becomes ΔΛ = (κ²⟨R⟩ − ⟨E⟩)/4 (κ² is their Planck variable here, not STO's κ). If the correction had no κ² (P2), the flux would fix ⟨R⟩ instead. ΔΛ remains a free number, so global or local stays a separate choice.

## F03 · Vacuum energy

A constant vacuum energy V sits in the action as √g(Λ + V) (Einstein variables: √g(Λ + λ⁴V)).

- If the corrected gravity equation contains only the sum Λ + V, V drops out under **both** forms: each closure is then an equation for the sum. Under Λ = ⟨T⟩/4: Λ = ⟨T_ex⟩/4 − V, so Λ + V = ⟨T_ex⟩/4.
- If V is put inside the bounce factor with ρ and Λ outside, V does not drop out fully. Under Λ = ⟨T⟩/4 the equation keeps −(2ρV + V²)/(3ρ_c). Under ⟨R⟩ = 0 the V² term cancels, but terms in ρV/ρ_c remain. For pure vacuum ⟨R⟩ = 0 gives H² = 0, and Λ = ⟨T⟩/4 gives H² = −V²/(3ρ_c). So in this placement vacuum energy separates the forms, in favour of ⟨R⟩ = 0.
- We reject this placement. Premise: V and Λ multiply the same √g, so the gravity side sees only their sum.

**So, with that premise, vacuum energy does not decide between the forms.** In (a) or (b) the symbol Λ must mean the sum of the bare constant and the vacuum energy. In (a) that sum is the small residual, so (a) and (b) agree to order Λ/ρ_c.

## F04 · Finite or repeating

The global form needs a finite V₄ (V₄ = σ'/(λ⁴µ⁴); KP 2014 require it for massive matter).

| History | Λ = ⟨T⟩/4 | ⟨R⟩ = 0 |
|---|---|---|
| Finite: two singular ends with a bounce between | defined, derived | defined, not derived under P1 |
| One bounce between two infinite ends | V₄ = ∞. For the kination bounce above, with Λ → 0, both averages and their difference go to 0 as limits; other ends can give other limits. The variation does not allow it | same |
| Exactly repeating | V₄ = ∞. The limit equals the one-cycle average, but that is an added rule, not a variation | same |

**No finite history in H12's own model.** A closed universe in which every singularity is replaced by a bounce, and which recollapses, goes on repeating (standard result, source not opened; with the same matter in each cycle). Then V₄ = ∞ and the global variation gives no finite λ. The finite row above needs singular ends, which the same physics would remove. So the global closure with this bounce has no example history now, and Λ = ⟨T⟩/4 is a rule read off a one-cycle or cut-off history, not derived on a solution. H12 already calls the repeating case open. In the local version V₄ may be infinite and the flux ratio is taken as a limit (KPSZ footnote and discussion).

## F05 · Proposal (for the author; nothing is changed)

**Recommended reading, under P1: Λ = κ⟨T⟩/4.** ⟨R⟩ = 0 follows with Einstein's equation and need not hold where that equation is modified. It is a proposal; the author chooses.

Reasons: it is what the global variables give under P1 (F02). H12's cutoff 4ρ_c agrees with it (F01); this is agreement with the existing text, not independent support. C3 and H1 to H12 are computed from it as far as we read them; those proofs were not rerun. Vacuum energy gives no reason either way if gravity sees only the sum (F03). Against it: no finite history with this bounce exists yet (F04).

Replacement text.

O5, Standing column. Old: "**derived under global sequestering** (C1: ⟨R⟩ = 0 follows);"
New: "**derived under global sequestering** from the variation of its global variables (C1); ⟨R⟩ = 0 then follows with Einstein's equation, and need not hold where that equation is modified, as at the bounce of H12;"

H12. Old: "So H10 and H11 hold with ρ_cut = 4ρ_c, and the cutoff becomes a physical density."
New: "So H10 and H11 hold with ρ_cut = 4ρ_c, and the cutoff becomes a physical density. This takes Λ = κ⟨T⟩/4, assuming that the bounce term, written with the metric and Planck mass of Kaloper and Padilla's action, depends on neither Λ nor λ, and that matter loops give a small part of that Planck mass. The form ⟨R⟩ = 0 then differs: for a fluid, with Λ outside the bounce factor, ⟨R⟩ − (4Λ − κ⟨T⟩) = 2(1+3w)κ⟨ρ²⟩/ρ_c (with Λ inside, the same up to order Λ/ρ_c), and for a kination bounce the integral of this over 4-volume does not depend on ρ_c."

C1 stays true for the field equation of Kaloper and Padilla; T4 and C1 need "with Einstein's equation" only if a modified equation is in view. C5 should say that with a corrected gravity equation ΔΛ is the flux ratio Λ − κ⟨T⟩/4 and no longer equals κ²⟨R⟩/4.

**What would make it wrong.** (i) A derivation of the bounce in which the correction depends on λ in the Einstein variables, or is free of κ in the Jordan variables, or a large matter-loop part of the Planck mass. (ii) A bounce term that is not on the gravity side, or that does not see only the sum of bare constant and vacuum energy; then H12 fails as a use of O5.

**Is Q1 answered?** Only conditionally. In the global version, if the bounce term belongs to gravity and depends on neither Λ nor λ, use Λ = κ⟨T⟩/4; ⟨R⟩ = 0 is then a different statement and does not hold at the bounce. This rests on an assumed premise about a bounce that has no covariant action here, holds up to matter-loop corrections to M_Pl, and has no finite history yet. Global or local is still the author's choice.

## Failed or corrected attempts

- The task hint said that varying the global variables gives Λ = ⟨T⟩/4 and ⟨R⟩ = 0 needs the trace equation. This is true in one set of variables and reversed in the other. The premise P1 is what decides, and the hint alone does not.
- We expected the gap to be a small correction of order ρ/ρ_c. It is not: for kination the integral over the bounce is finite and independent of ρ_c.

## Corrected after review

| What was wrong | Now | From |
|---|---|---|
| "The difference does not shrink when ρ_c grows" was stated for every fluid | kination only | both |
| V₄⟨−T⟩ had the wrong sign | V₄⟨T⟩ | 1 |
| Split placement: "V does not drop out under either form, same remainder" | under ⟨R⟩ = 0 the V² term cancels | 1 |
| Local version assumed a correction without κ², against P1; "two meanings of ΔΛ = 0", "gap absorbed" | zero flux means Λ = κ⟨T⟩/4 | 2 |
| H12 text dropped κ, did not name the placement, and was false as worded in Jordan variables | rewritten | both |
| P1 ignored the matter-loop part of the Planck mass | bare Planck mass, loop part small | 2 |
| Placements (a) and (b) were on an equal footing | (a) is the main case | 1 |
| Finite history was left as "needs other ends" | with every singularity replaced by a bounce there is none | 2 |

One correction to a reviewer: review 2 gives the loop remainder as (δλ²/M_ren²)⟨E⟩. With E built from the bare M, as in P1, we get (δλ²/M²)⟨E⟩. The two agree when the loop part is small.
