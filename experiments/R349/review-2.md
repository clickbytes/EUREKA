# R349 · Review 2 (premises and wording)

2026-12-25. Reviewer 2. I did not read `review.md`. I read PLAN and NOTES (also `check.py`, RUN-001, sources) before deriving, so this is not a blind derivation. Sources opened: arXiv:1505.01492 (text to eq. 14 and the discussion of ΔΛ), arXiv:1406.0711 (eqs. 11 to 19 and the finite-volume passages), STO `theory.md` at 27f8d868 (O5, T4, C1 to C6, H5 to H13, open list), `decision-o5.md`. arXiv:1409.7073 was downloaded and only searched by word.

Verdicts: **F01** holds, with the scope of one claim to be fixed. **F02** global part holds but is conditional; its local paragraph is wrong. **F03** not re-examined. **F04** holds, with a larger consequence than stated. **F05** proposal acceptable after the text fixes. **Q1 is not answered outright.**

## 1. Is P1 circular?

**OK, with GAP (say it openly).** For any correction S_c without Λ, the two global variations give exactly

  4Λ − κ⟨T⟩ = ⟨λ ∂L_c/∂λ⟩ (taken at fixed g, Λ, M_Pl).

So Λ = κ⟨T⟩/4 holds if and only if the right side vanishes. P1 is a sufficient form of that condition. The conclusion is a one-line restatement of P1, and all the content is in the reason for P1. Suggested sentence for F02: "The step from P1 to Λ = κ⟨T⟩/4 is immediate; the question is whether P1 is true of the bounce."

**The M_Pl in particle units.** This alone does not break P1. ρ_c = cM⁴ in KP's variables has no λ at fixed M, although ρ_c/(λm)⁴ does depend on λ. The variation is taken at fixed M, not at fixed particle units. In Jordan variables the same ρ_c is cκ⁴. So the physics is the choice "ρ_c follows the gravitational M_Pl" against "ρ_c follows particle masses". The change of variables decides nothing, and NOTES does not claim it does.

**GAP: the observed M_Pl contains λ.** KP's matter regulator couples to λ²g. Matter loops therefore add δλ²∫√g R/2 to the action (δ ~ N m_reg², with M the bare value). In GR this is harmless: trace and λ equations still give ⟨R⟩ = 0 and Λ = ⟨T⟩/4. With a corrected gravity equation M_ren²R = 4Λ − T + E, M_ren² = M² + δλ², they give

  4Λ − ⟨T⟩ = (δλ²/M_ren²)⟨E⟩.

So P1 gives Λ = ⟨T⟩/4 only up to the fraction of M_Pl² that comes from matter loops. In induced gravity (all of M_Pl² from matter) one gets ⟨R⟩ = 0 instead. The same applies if ρ_c is set by the renormalised M_Pl. Replace P1 by: "Built from g and the bare Planck mass; matter-loop parts of M_Pl² are a small fraction."

**GAP: where the ρ² term sits.** P1 needs the term to be on the gravity side. A ρ² term written as a matter-side contact interaction with a 1/M_Pl² coefficient is not of KP's protected form λ⁴L(λ⁻²g, Φ), and then neither form follows in general. H12 imports the loop-quantum-cosmology equation without an action, so P1 is assumed, not shown. NOTES says this in part.

## 2. Variables, and the KPSZ quotation

**OK.** KPSZ eq. 3 and the statement "κ² variation gives ⟨R⟩ = 0, combined with the metric equation gives Λ = ⟨T⟩/4" are reported correctly. KPSZ present it as the same theory rewritten ("for reasons of calculational simplicity"). The redefinition is exact for constant λ.

**ERROR: the local-version paragraph of F02, and the C5 sentence of F05.** The paragraph assumes the correction contains no κ², which is the opposite of the P1 that the notes adopt (ρ_c = cκ⁴). Under P1 the correction depends on κ² only through g = (κ²/M²)g_J. The local κ² equation plus the metric trace then give

  4Λ − ⟨T⟩ = 2κ²Φ, with Φ the normalised flux term (that is, 4ΔΛ),

and ⟨E⟩ cancels. So zero flux means Λ = ⟨T⟩/4 exactly, and ⟨R⟩ = ⟨E⟩ at zero flux. There are no "two meanings" under P1, and the gap is not "absorbed".

Replacement for the paragraph: "**The local version** (KPSZ eqs. 7 to 10). Under P1 the correction depends on κ². The κ² equation and the metric trace give Λ − ⟨T⟩/4 = ΔΛ, a ratio of fluxes, with no term from the correction. So zero flux means Λ = κ⟨T⟩/4, and then ⟨R⟩ is not zero. What changes is C5's identity ΔΛ = κ²⟨R⟩/4, which becomes ΔΛ = κ²(⟨R⟩ − ⟨E⟩)/4 in the notation κ = 1 of these notes. If instead the correction had no κ² (P2), the flux would fix ⟨R⟩."

Replacement in F05: "C5 should say that with a corrected gravity equation ΔΛ is the flux ratio Λ − κ⟨T⟩/4 and no longer equals κ²⟨R⟩/4." Condition (ii) of "What would make it wrong" should be dropped or rewritten the same way.

## 3. Closed space and finite history

**OK for the gap.** Near a kinetic bounce a_b² ∝ (C²/ρ_c)^{1/3}, so k/(a_b²ρ_c) ∝ ρ_c^{-2/3}. Curvature is negligible at large ρ_c (my estimate; the closed-space loop-quantum-cosmology equation was not opened). F02 does not use flatness.

**ERROR (scope): the summary.** "the difference does not shrink when the bounce density grows" is true for kination only. For a fluid, V₄ × gap ∝ ρ_c^{1/2 − 1/(1+w)}: for dust it falls as ρ_c^{-1/2}, for radiation as ρ_c^{-1/4}. Replace the first sentence with: "Through the bounce of H12 the two forms of the closure are different, and for a kinetic (w = 1) bounce, the case of H10, the difference does not shrink when the bounce density grows." In F01, "A higher bounce density does not remove it" also needs "for kination".

**GAP (important): no finite history in H12's own model.** A closed universe in which every singularity is replaced by a bounce, and which recollapses, repeats (standard result, source not opened). Then V₄ = ∞, and by KP the global variation gives no finite λ. F04's "finite" case needs singular ends, which the same physics would remove. So the global closure with this bounce currently has no example history. Λ = ⟨T⟩/4 is then a rule read off a one-cycle or cut-off history, not derived on a solution. H12 already flags this as open. It must appear in the F05 summary and in "Is Q1 answered?".

## 4. Proposed text for O5 and H12

The old O5 string matches `theory.md`. Three faults:

- **ERROR (units):** the H12 formula lacks κ. STO writes T4 as −R + 4Λ = κT. It must read 2(1+3w)κ⟨ρ²⟩/ρ_c.
- **ERROR (false as worded):** "contain neither of sequestering's global variables". In Jordan variables ρ_c ∝ κ⁴ contains one of them.
- **WORDING:** "fails where the gravity equation is modified" is too broad. Only a modification with a non-zero average trace matters, and the result is conditional.

O5, replacement: "**derived under global sequestering** from the variation of its global variables (C1); ⟨R⟩ = 0 then follows with Einstein's equation, and need not hold where that equation is modified, as at the bounce of H12;"

H12, addition after "a physical density.": "This takes Λ = κ⟨T⟩/4, assuming that the bounce term, written with the metric and Planck mass of Kaloper and Padilla's action, depends on neither Λ nor λ. The form ⟨R⟩ = 0 then differs: for a fluid, with Λ outside the bounce factor, ⟨R⟩ − (4Λ − κ⟨T⟩) = 2(1+3w)κ⟨ρ²⟩/ρ_c, and for kination its effect does not vanish as ρ_c grows."

Consistency: line 42 of `theory.md`, T4 and C1 state ⟨R⟩ = 0 as the premise. They stay true in GR. Line 42 could add "with Einstein's equation". C5's "ΔΛ = κ²⟨R⟩/4" needs the same qualifier (see section 2). "C3 and H1 to H12 are computed from Λ = ⟨T⟩/4" is consistent with what I read; I did not rerun those proofs.

## 5. What to tell the author

**Not "Q1 is answered".** Honest wording: "In the global version, if the bounce term belongs to gravity and depends on neither Λ nor λ, use Λ = κ⟨T⟩/4; ⟨R⟩ = 0 is then a different and wrong statement at the bounce. This rests on an assumed premise about a bounce that has no covariant action here. It holds up to matter-loop corrections to M_Pl. With a bounce at every end, no finite history exists yet, and the global version needs one. Global or local (O5) is still the author's choice."

So the choice between the two formulas is settled conditionally. It is not a free convention, and it is not proved.

**Weakest step:** P1 itself, then the existence of a finite history for the global variation.

Check of section 1, 2 and 3 algebra: a sympy script in the session scratch folder reproduced the loop-term result, the local-version cancellation and the fluid exponent. It is not part of `check.py`, which therefore does not cover them.
