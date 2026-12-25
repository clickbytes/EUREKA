# R351 review 2: shared unknowns in the physics

2026-12-25. Reviewer 2. Read: PLAN.md, theory.md (postulates and the table with H5 to H13), NOTES.md, the first 60 lines of check.py. review.md not read. The four cases below were worked by hand after reading NOTES, so this is not a blind derivation. No script was run. No novelty claim.

## Verdict

- **K3 answer "no joint restriction": holds for rule + global closure**, by the construction below, under named premises. This fills the gap NOTES leaves open. The argument in NOTES does not give it.
- **One ERROR** (zero drift), three GAPs, two WORDING items.

## Setup with the unknowns actually shared

Premises: one scalar φ, canonical; closed FRW with scale factor a, curvature k; masses m_i(φ); V(φ) smooth (C-infinity, not analytic) and free; finite history from bang to crunch.

- Rule: φ'' + 3Hφ' + V'(φ) + Σ β_i(φ) ρ_i = 0, with β_i = d ln m_i/dφ.
- Closure: Λ_res = (κ/4) <-ρ_m + φ'² - 4V>.

The same V, φ, ρ_m are in both. check.py gives the rule `dV_avg, J` and the closure `V_avg, kin_avg, rho_hist` under different names. So the matching finds them independent by construction. It cannot test this.

Put U = V + Λ_res/κ. Then Λ_res cancels and the closure is

    <-ρ_m + φ'² - 4U> = 0,   that is   ∫ a³ R dt = 0.

With a³R = 6(a²ä + a ȧ² + k a), one integration by parts gives

    [a² ȧ] from bang to crunch  +  ∫ a (k - ȧ²) dt = 0.      (C)

Only U (today's value and slope), the drift and Ḣ are measurable. The split of U into V and Λ_res is not.

## (a) Selection rule + global closure

**Closed space (proved here, any content).** The bang has ȧ > 0 and the crunch ȧ < 0, so the bracket is ≤ 0. For k ≤ 0 the integral is also < 0. So (C) needs k > 0. This is from the closure alone, and the field does not remove it.

**Construction for k > 0.** Take any measured past with drift φ'_0 ≠ 0, any U_0 and any matter density. Choose the future a(t) first and read U off it:

    κφ'² = 2(-Ḣ + k/a²) - κ(ρ_m + 4ρ_r/3),     κU = Ḣ + 3H² + 2k/a² - (κ/2)(ρ_m + 2ρ_r/3).

If φ'² > 0 stays true, φ is monotonic. Then U(φ) is well defined on new field values and the field equation follows from conservation. Set β_i to zero smoothly in the future.

1. Glue a(t) smoothly to today. Let the dark energy fall and expand to a_L, where κρ_m a_L² < 2k.
2. Stay almost static at a_L for a time τ. Here φ'² = 2k/(κa_L²) - ρ_m > 0. This adds k a_L τ to (C). It can be as large as wanted.
3. Turn round and collapse with a fixed shape. Its contribution does not depend on τ. It is finite with a density cutoff (kination) or with a ∝ (t_end - t)^p, p > 1/3.

If the rest of (C) is negative, a suitable τ cancels it. If it is positive with τ = 0, make the collapse faster from the turnaround (deeper negative U). This lowers (C) without bound. By continuity (C) = 0 has a solution. Today's data are untouched.

**Sign trap, checked.** A long de Sitter-like plateau does *not* work by itself. With exit at a_e into kination, in ∫(ρ_m - φ'² + 4U) a³ dt the plateau adds about +2.3 a_e³ (U_1/κ)^½ and the collapse about -0.58 a_e³ (U_1/κ)^½ ln(ρ_cut/U_1). Both scale as a_e³. For a high cutoff the sum is negative for every a_e. This is H10's logarithm. The static phase avoids it because its term grows with τ alone. (Rough matching estimate.)

**Where it can fail.**
- φ must reach new values. A field trapped in an already travelled well with U > 0 never recollapses. Then no finite history exists.
- An analytic V is fixed everywhere by the past. Then this freedom is gone.
- Existence only. The collapse in step 3 with p > 1/3 is unstable (H13).

**Result.** No equation and no inequality among drift, U_0 (observed Λ), curvature size and matter density. Only k > 0, which is one item alone.

## (b) (a) + O4 at every point

New equations: F_1(X) = 0 and F_2(X) = 0, with X = (λ, y_t, g, g', g_3 at scale v, L = ln(M_Pl/v)), all functions of φ. Each drift is X_n' = f_n'(φ) φ'. So 2 equations tie 6 drifts. With m_H = (2λ)^½ v and m_t = y_t v/2^½ these are relations for m_H and m_t.

- The single field adds no tie: the six f_n' are free constants today.
- The field equation is absorbed by V'. This assumes the φ-dependent loop vacuum energy can be cancelled inside a free V.
- The closure: keep the couplings constant in the future. They satisfy O4 if today's do. The construction of (a) is unchanged.

**Result.** Two relations survive, both from O4 alone. They are excluded at the measured values (D3). No joint restriction.

## (c) (a) + N1

N1: f_α' = 0 and f'_(m_f/v) = 0. These restrict the β_i. V' still absorbs the field equation, and the future is unchanged. No joint restriction.

Side note, from the rule with one light canonical field alone: κφ'² ≤ 2(-Ḣ + k/a²) - κρ_m - (4/3)κρ_r. A fifth-force bound limits f'. Together they limit the drift by expansion data: |drift| ≤ |f'| |φ'|. This is an inequality among measurable quantities. It is not joint. NOTES' remark that the field gives no bound should not be read as covering it. It needs the force range and a source; not derived here (standard result, source not opened).

## (d) All together

The equations are (C), the field equation, F_1 = F_2 = 0 and N1. Unknowns: U on future values, β_i, and the drifts of λ, sin²θ_W, g_3 and L (y_t and α are fixed).

- (C) and the field equation are still absorbed by the future U and by V'.
- O4 + N1 leave 2 equations for 4 drifts.
- At one loop, F_2 (β_λ = 0 with λ = 0 at M_Pl) reads -6y_t⁴ + (3/8)(2g⁴ + (g² + g'²)²) = 0 at M_Pl. It does not contain λ. So it ties the drifts of θ_W, α_s and v/M_Pl directly, by O4 + N1. θ_W is free under N1, so clock drift and G drift stay untied. If θ_W were also fixed, they would be tied (Jacobian not computed).
- m_H drift then follows from F_1.

**Result.** No equation or inequality linking Λ, curvature or matter density to m_H, m_t or a drift. What survives: k > 0 (closure alone), the two O4 relations (O4 alone, excluded), and after substituting N1 their differentiated form. See G1 for whether that last form counts.

## Findings

**E1 (ERROR), F03 "The gap".** "At zero drift the decoupled field settles it." False. A constant decoupled field leaves a constant total U_0 > 0 for ever. A closed universe with Ω_K near zero then never recollapses, the 4-volume is infinite and the global closure is not defined. Replace with: "At exactly zero drift a constant field does not settle it: a positive observed Λ must still decay, so the field, or another component, must move in the future." The same applies to "A constant, decoupled field ... always satisfies the rule" if used beyond the rule alone.

**G1 (GAP), F02 definition.** When no unmeasured quantity is shared, π(union) is the intersection by set theory. So "no joint restriction" for O4 + N1 is true by definition. But a substituted equation (N1 put into the differentiated O4) follows from the union and from neither part, which is the plan's wording. Add: "With this definition, substituting one item's measured equation into another's does not count. So two items without a shared unmeasured quantity can never give a joint restriction." Also: the F05 control finds its relation only because g, g', v are declared unmeasured.

**G2 (GAP), F03 "The gap".** It can be closed. Replace "This is not proved. It could leave a joint inequality." with: "For k > 0, φ' ≠ 0 today, a smooth free V and a field that reaches new values, such a history can be built (review-2, case a). Closed space is needed by the closure alone." The author should check the construction, or leave the old sentence and cite it as a reviewer argument.

**G3 (GAP), F01 and F03.** The premises that carry the result are not named: V smooth and not analytic; V free enough to cancel loop terms; the field reaches new values; couplings' future free. Add them to the rule row and to the Summary.

**W1 (WORDING), F01.** "Measurable x: ... Λ" should read "the total dark energy today (with a field, the split into Λ_res and V is not measurable)". H8 bounds Λ_res, so it is not by itself an inequality among measurable quantities. F04 row 2 says this Λ_res cannot be the observed Λ; that stays correct.

**W2 (WORDING), Summary.** "because that needs a self-consistent future history to exist for every measured past" should be updated according to G2.

**OK.** F02 lemma and its three counterexamples (read, algebra checked by eye). O4 with constant couplings and O5: no link. O4 + N1 under NOTES' definition. The conclusion for triples and larger sets, with the gap filled as above.

## Weakest step

The free smooth V. It does all the work: it absorbs the field equation and builds the future. With any fixed finite family of potentials the count changes and (a) is open again.
