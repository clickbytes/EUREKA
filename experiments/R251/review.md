# R251 · FR31 · independent review

2026-12-24. Reviewer: separate worker. The derivation in part A was made from [PLAN](PLAN.md), FR18 and FR19 before the author's notes were opened. Checks: `.venv/bin/python experiments/R251/review_independent.py`. The author's `check.py` also passes.

## A. Own derivation

1. **F01.** A classical ideal gas is stable, has C > 0 and has S(T,V₂) − S(T,V₁) = Nk ln(V₂/V₁) at every T. Canonical weight holds. So FR18 does not exclude it. It has no lower bound on S. A finite-level example is a change between ground degeneracies 1 and 2.
2. **F02.** For a fixed system with a gap and finite Z(β₀), S → k ln g₀. For N → ∞ first, the limit is set by the number of levels within Nδ, then δ → 0. It is not set by g₀: N spins with splitting → 0 already show this.
3. **F03.** With C > 0, finite or common −∞ values of S(0,X) and S_final ≥ S_initial, HS gives UN. UN gives HS only if a step can reach (0,X₂) from some T > 0. An ideal gas obeys UN and breaks HS. For a finite quantum system and unitary steps, a full-rank state never becomes a ground projector, so UN holds there whether or not HS does.
4. **F04.** The joint state has eigenvalues at least λ e^{−βΔ}/Z, Z ≤ d_B. The projector off the ground space has rank (d_S − g₀)d_B. So w ≥ (d_S − g₀) λ e^{−βΔ}. The bound is not tight: for a maximally mixed qubit the best value over baths of even dimension with span Δ is r/(1 + r), r = e^{−βΔ}, against the bound r/2. Rank of the start above g₀ already gives a floor in finite dimension.
5. **F05.** The level premise is HS in other words. Calorimetry of ice tests a zero entropy of the substance as cooled, not equilibrium.

## B. Comparison

Theorem 1, theorem 2 (all three steps of the proof), the pinned-ice count, F03 part A and B1, B2, and F04 results 1–3 agree with part A or were verified line by line. The findings follow.

## C. Findings

### ERROR

**E1. F03, "OVER follows if 𝒳 is connected, S(0,·) continuous and C > 0" is false.** Take X ∈ [0,1] and S = k[2X + T/(T + T_*)]. All three conditions hold. S(0,1) = 2k, but S(T,0) < k for every T, so OVER fails for the pair (0,1). The proof given shows something else: if S(0,·) is not constant, then *some* pair is joined, so UN fails. Hence "connected, continuous, C > 0, REV ⇒ (UN ⇒ HS)" stands. Restate it that way. Change the case-table row "follows from connected X, continuous S(0,X) and C > 0" to "not needed if X is connected, S(0,·) continuous and C > 0".

**E2. F03 part A, "HS (all S(0,X) = s₀; s₀ may be −∞)".** For s₀ = −∞ this is not HS. The ideal gas has S(0,V) = −∞ for every V, so it satisfies this wording, while the table below and F01 say that it breaks HS. HS implies that all S(0,X) are equal in [−∞, ∞). The converse needs finite values. The implication HS ⇒ UN is unaffected. Define HS by differences and derive the equality from it.

### GAP

**G1. M2 and M3 do not have positive heat capacity at X = 0.** At B = 0, C = 0 for all T. The plan asks for consistent systems with positive heat capacity. F03 (corrections) rejects the same zero-field paramagnet because its temperature is not fixed by the energy. Repair: M1 already suffices for COUNTEREXAMPLE. For a finite-level example use one ground state against two, each with a level at gap Δ. Then S → 0 against k ln 2 and C > 0 on both sides (checked). F02 does not contain this example, although F01 points there.

**G2. The countermodel to "discrete spectrum" does not keep "g₀(X) independent of X".** For the ideal gas the zero-energy set is all positions, of volume V, so g₀ is undefined or depends on V. Repair: classical oscillators of frequency ω have one ground point for every ω, canonical weight, and S = k[ln(kT/ħω) + 1]. So S(ω₁) − S(ω₂) = k ln(ω₂/ω₁) at every T. The verdict NEEDED then stands.

**G3. "Boltzmann state NEEDED (frozen two-level units)".** F05 says this model is not a counterexample to HS. With one Δ it breaks only the Planck form. The table's target is HS. Repair: let X change Δ/kT_f at fixed g₀ = 1. Then h(p(X₁)) ≠ h(p(X₂)) persists at bath temperature 0 (checked). State that HS is then read with the bath temperature, for non-equilibrium states. A frozen product state is Boltzmann at T_f, not at the bath temperature; say so.

**G4. "σ₀(X) independent of X NEEDED" has no countermodel in F02.** The pinned ice has no parameter X. Use N spins at B = 0 and B ≠ 0 (σ₀ = ln 2 and 0), or the ice at ε > 0 and ε = 0.

**G5. The row "finite local dimension, limit of ln Z/N: UNRESOLVED" can be settled.**
- Finite local dimension is REDUNDANT if φ(β) = lim ln Z_N/N exists for all β ≥ β₀. Replace step (b) by Z_N(β) ≤ W_N(δ) + e^{−(β−β₀)Nδ} Z_N(β₀). Then φ(β) ≤ max(liminf ln W_N/N, φ(β₀) − (β−β₀)δ). The rest of the proof is unchanged.
- The limit is needed for formula (5). Take H_N = 0 for even N, and for odd N one ground state with all other states at energy N (in units of the gap). Then σ₀ = ln 2 by (4), but liminf s_N → 0.

**G6. lim_N S_N/Nk is not shown to exist.** Theorem 2 proves a statement on liminf and limsup at fixed β, and rightly so. The displayed equation on the case page writes lim_{N→∞}. Existence of φ does not give existence of u_N's limit where φ has a kink. Write the liminf/limsup form.

**G7. The entropy formula is an untagged premise.** S = −k Σ p ln p is used in F01 and F02. It is not part of FR18's bath route, and HS can change if S is changed by a function of X. Add it (imported, Gibbs–von Neumann) to the premises and to the table.

**G8. "Full-rank system start NEEDED" is stronger than what is true.** The pure-state countermodel shows that some condition is needed. In finite dimension rank ρ_S > g₀ suffices, with w ≥ (r − g₀) λ⁺_min e^{−βΔ_B}, where r is the rank and λ⁺_min the smallest nonzero eigenvalue (same proof). Full rank is what result 3 uses for infinite baths. Say which.

**G9. F01, "The FR11 counting premises (OMG, MUL, ADD, MON) are satisfied by these models' entropies".** No argument is given, and the run does not need it. Delete it or prove it.

**G10. F03 countermodel kXT³.** It is stable for a volume-like X (F linear in X); it is not jointly concave, so X must not be a field. At X = 0 all T give the same U = 0 and S = 0, so the label T is not fixed by the state, the objection raised against the paramagnet. This is unavoidable once C = 0. Say that temperature is then a label of the description, and why it is accepted here and not there.

**G11. ALL is not available under F04's premises.** With unitary steps on a finite system a full-rank state cannot become the ground projector. So route B1 (ALL) does not apply to such systems, and there UN holds although HS can fail (spins at zero and nonzero field). This link between F03 and F04 is missing. It supports independence.

**G12. F05, what the number excludes.** The integral in the opened source starts near 10 K. The step from there to T = 0 is an extrapolation and should be listed. From memory, source not opened: doped ice orders near 72 K and releases much of this entropy (Tajima et al.). If confirmed, it bears on the open question about real ice.

### WORDING

**W1.** The short answer does not say that the level premise is equivalent to the law. A reader can think that an independent cause was found. Add "this is the law restated in terms of levels; no deeper premise was found".

**W2.** The short answer is hard to read without the project: "canonical state", "parameter", "product start", "within Nδ". The fixed-system form (same number of ground states) is missing from it. The bath floor is stated without "unitary motion, Boltzmann bath, full-rank start".

**W3.** F02: "The premise 'few states just above the ground energy' is the law". HS asks for the same σ₀ for all X, not for few states.

**W4.** Case section 4: "A bath with unbounded energies, or growing in size: the floor goes to zero". Size alone does not remove the floor; it is independent of d_B. The energy span must grow.

**W5.** F04 (1) is a bound, not the minimum. Say that it is not tight (part A, item 4).

**W6.** The case page says that the size-first formula needs finite dimension and a limit of ln Z/N. It also needs the Boltzmann state.

**W7.** F03.py's last "control" assertion (x t³ > 0) cannot fail for any claim in the note. F03.py does not test OVER's sufficient condition, where E1 lies.

The source check for F05 passed: Gingras (text opened) gives 0.82 ± 0.05 cal K⁻¹ mol⁻¹ (Giauque and Stout) and describes the comparison with the spectroscopic gas entropy. 0.82/0.05 = 16.4 and (0.82 − 0.806)/0.05 = 0.3 are right. The number separates zero from nonzero calorimetric entropy of ice as cooled. It does not separate σ₀ > 0 from freezing, as the note says. The Masanes–Oppenheim abstract was opened and does state that positive heat capacity is the assumption used. Aizenman–Lieb and Lieb were not checked.

## D. Verdicts on the case table

| row | author | review |
|---|---|---|
| CAN, heat statement | NEEDED | agree after G3 |
| discrete spectrum, finite Z | NEEDED | agree after G2 (finite Z is part of CAN being defined) |
| g₀(X) constant, fixed system | NEEDED, equivalent | agree (equivalent; uses G7) |
| σ₀(X) constant, size first | NEEDED, equivalent | agree; countermodel to add (G4), liminf form (G6) |
| g₀ = 1 for σ₀ | not sufficient | agree; ice count verified |
| finite local dimension; limit of ln Z/N | UNRESOLVED | resolvable: first REDUNDANT given φ, second NEEDED for (5) (G5) |
| C > 0, HS ⇒ UN | NEEDED | agree, with G10 |
| second law, HS ⇒ UN | NEEDED | agree |
| finite S(0), steps, HS ⇒ UN | REDUNDANT | agree (E2 is wording of the premise, not of the proof) |
| finite S(0), UN ⇒ HS | NEEDED | agree |
| joined parameter values | NEEDED | agree |
| overlap of ranges, REV | NEEDED; follows from … | NEEDED agree; "follows from" wrong (E1) |
| MES | NEEDED | agree |
| bath Boltzmann, β finite | NEEDED | agree |
| IND | NEEDED | agree |
| full-rank start | NEEDED | some condition needed; weaker one suffices (G8) |
| finite energy span | NEEDED for uniform floor | agree |
| finite bath dimension, exactness | REDUNDANT | agree; proof complete for full-rank start |
| HS, ADE, RET in bath floor | REDUNDANT | agree |

**Outcomes.** F01 COUNTEREXAMPLE stands (M1). F02 PROVEN stands. F03 PROVEN stands after E1 and E2. F04 PROVEN stands. F05 CONDITIONAL stands. The short answer ("no, not implied by the canonical state; independent of unattainability without extra premises") is right.

**Weakest step.** F03 part B: the claim that OVER follows from connectedness, continuity and C > 0.

## Second round (2026-12-24)

Read: the revised notes F01–F05, FR31, RUN-001, sources, P140 (source, all nine pages as images, registry, README, final equations). Added to `review_independent.py`: the rank condition on a grid, and the alternating model against H = 0. `check.py` passes. The first round above is unchanged.

### The six questions

1. **Entropy ranges.** Correct now. If every S(0,X) is finite, X is connected, S(0,·) is continuous, C > 0, **and a reversible step exists between every pair of states with equal entropy**, then a non-constant S(0,·) lets some step reach T = 0. So UN ⇒ HS. F03 states all of this (B2). The paper, the final equations and the registry drop the existence of the steps (G13).
2. **Size first.** Correct. Assumed: finite Z_N(β) and a finite limit of ln Z_N/N for β ≥ β₀. Proved: liminf and limsup of s_N at fixed β tend to σ₀ as β → ∞. HS per particle is defined as limsup |s_N(X₁) − s_N(X₂)| → 0. With that definition and both settings satisfying the premises, σ₀(X) constant is equivalent to it in both directions. No limit of S_N/N is needed. Finite local dimension is not used.
3. **Entropy formula.** "NEEDED within this list" is right: S + k f(X) keeps the state, the spectrum and g₀ and changes the differences. The Clausius sentence is correct and limited to settings joined by reversible changes. The verdict says nothing beyond the list.
4. **Rank condition.** Correct. Finite bath, finite β, g₀ < d_S: a floor exists exactly when rank ρ_S > g₀. Infinite bath with full-rank γ: full-rank ρ_S never reaches the ground space; for g₀ < rank ρ_S < d_S a unitary does, because both subspaces and both complements are infinite-dimensional.
5. **New countermodels.** M4, the oscillators, the frozen units with two gaps, the N units, the alternating model and the infinite-bath start each drop the named premise and keep the others of their route. The kXT³ remark is right: with the second law, a countermodel to C > 0 needs C = 0 on an interval.
6. **Claims and short answer.** The claims in FR31 and P140 stay within the evidence, apart from G13. The short answer has the right content but opens with the wrong word (E3). It is otherwise readable without the project. The Tajima abstract was opened again here and supports the sentence used; it gives no temperature.

### First-round findings

| finding | status |
|---|---|
| E1 | resolved in F03 and FR31; the shortened statement elsewhere is G13 |
| E2 | resolved |
| G1 | resolved by M4; one phrase left (W8) |
| G2–G5 | resolved |
| G6 | resolved: liminf and limsup in note, case page, paper and registry |
| G7–G12 | resolved |
| W1, W3–W7 | resolved |
| W2 | jargon resolved; the new opening gives E3 |

### Remaining items

**ERROR**

- **E3. FR31, first word of the short answer.** The title asks "Is the third law independent of the others?" and the answer starts "No, the usual rule for thermal states does not give it." The result is that the law is *not* implied, so it is independent: the answer is yes. Write "Yes, as far as the usual rule for thermal states goes: that rule does not give it", or drop the first word.

**GAP**

- **G13. The reversible route to HS lacks a premise.** Paper page 5 ("Under REV the same follows if the entropy ranges overlap"; "then some pair is joined"), the final equations ("reversible steps with overlap") and registry F03 do not say that the reversible steps exist between every pair of settings. REV is defined on page 5 only as "only S_f = S_i steps are used". The paper's own countermodel "a step joining X" has overlap and breaks HS. Write "reversible steps between all settings, with overlap". The final boxed statement needs it most.

**WORDING**

- **W8.** F01 after (1): "a positive heat capacity" should be "a non-negative heat capacity"; M2 and M3 have C = 0 at B = 0.
- **W9.** FR31: "simple models with one or two states of lowest energy … keep a difference" reads as if one model did. Say "two models with one and with two lowest-energy states differ in entropy".
- **W10.** Paper page 3: the alternating model is shown to break the formula. The matrix says the limit is needed for the equivalence. Add the note's sentence that H = 0 has the same σ₀, so HS fails.
- **W11.** F04 and paper page 6: "pure start, U = 1" reaches the ground state only if that pure state is the ground state. Say "pure start, rotated by a unitary".
- **W12.** P140 README: "A finite bath with an uncorrelated thermal start sets a floor" omits unitary motion.

Outcomes and verdicts of the first round's table: all agreed now. **Weakest step:** the shortened statement of UN ⇒ HS in the final equations (G13).
