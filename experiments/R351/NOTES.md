# R351 notes: can any set of postulates of STO fix a number?

2026-12-25. [Plan](PLAN.md) · [sources](sources.md) · [check](check.py) · [run](RUN-001.md). Corrected after review ([review](review.md), [review-2](review-2.md), [review-3](review-3.md)); the last repair (the cycles) is not reviewed again. No novelty claim.

**Summary.** I found no joint equation or inequality among the postulates of STO in the formalisation of F01, under the premises listed there. The plan's sentence "one free quantity per extra postulate is enough" is false, and F02 gives a corrected condition. The Higgs postulate (O4) and the global closure do not meet it, but I found no restriction that needs them together with another item. For the selection rule with the global closure this rests on a constructed future, which needs a smooth free potential, a field that reaches new values and an expansion that can pass the dust stage. Another way of writing the postulates, or another meaning of "measured", can change the result.

"theory.md" is STO's `docs/theory.md` at commit `27f8d868`.

## F01 · Setting

Three kinds of quantity. **Measured** x: has been or can now be measured (couplings, v/M_Pl, Λ_QCD/M_Pl, the total dark energy today, curvature, drifts). **Unmeasured** p: everything else. **History** quantities are averages over the whole history; they include the future, so they are unmeasured. With a rolling field the split of the dark energy into Λ_res and V is not measurable. R345's review calls history averages measurable in principle; see the end of F03.

"Known physics" K is general relativity, the Standard Model with its running, the trace formulas and the clock response formula. Extra matter content is allowed in the history. New particle fields in the running are not (with them O4 can absorb its two equations in new couplings, D4).

**Premises that carry the result.** V(φ) is smooth, not analytic, so its values on unvisited φ are free of the past. V is free enough to absorb field-dependent loop terms. The field reaches new values in the future. Masses and couplings are free functions on those values. The history is finite, from bang to crunch with a density cutoff.

| Item | Equations taken | Unmeasured quantities in them | Choice made here |
|---|---|---|---|
| Selection rule: v/M_Pl and Λ_QCD/M_Pl are fields | none until an action is chosen; then the field equation ⟨V'⟩ + ⟨βρ⟩ + J = 0 | the function V, the coupling function β, initial data (J) | V, β free smooth functions; ρ and β are shared with the closure |
| O1 two structures | none beyond identities of K (T1 to T3) | none | the sentence "matter does not carry the causal class" is not an equation |
| O2 time is broken scale | identity ∫(-T) = Σ mτ | none | read as a theorem for classical point matter, as theory.md states |
| O3 two sources | identity of K (trace anomaly, A1, A2) | none | "only two sources" is not read as a new equation |
| O4 Higgs postulate | λ(M_Pl) = 0, β_λ(M_Pl) = 0 | **none** in the Standard Model | couplings are constants |
| O5 global closure | Λ_res = κ⟨T⟩/4; v = (sequestering factor) × v_bare (the factor is from theory.md G1) | ⟨ρ⟩, ⟨V⟩, ⟨φ̇²⟩ over the history; the factor, v_bare | finite history, any content, ρ and β shared with the rule |
| O5 local closure | Λ = κ⟨T⟩/4 + ΔΛ | the same, and ΔΛ | ΔΛ any real number |
| O6 observability | the clock formula of K, read as the only observable | drifts are measurable | O6 adds no equation |
| N1 (assumption, not a postulate) | dα = 0, d ln(m_f/v) = 0 | none | low-energy statement only |

Corrections to R345's ingredient table: O6's formula is part of K, not an extra relation; σ and μ enter only through the sequestering factor and ⟨R⟩ = 0.

## F02 · Structure

**The definition has to be sharpened.** The plan says: a relation is an equation that follows from the union and from no proper part. Read literally this is useless. If A gives f = 0 and B gives h = 0, then f + h = 0 follows from the union only. Definition used here: write π(S) for the set of measurable values allowed by S. A set I of postulates (two or more) has a **joint restriction** when π(union of I) is strictly smaller than the intersection of π(J) over all proper parts J of I, each with K. This covers equations and inequalities. It is R345's rule of counting independent relations. Its price: a relation that follows by substituting one measured relation into another is not counted (N1 put into O4 is such a case). So two items that share no unmeasured quantity can never give a joint restriction, and the verdict depends on what is labelled measured.

**The plan's condition, refuted.** "Each postulate beyond the first brings at least one free quantity that occurs in no other equation" is not enough.

1. Two equations, one private quantity. A: x = z. B: y = p, w = z. Then w = x, with x, w measurable and z unmeasured and shared. B has a private p and there is still a joint relation.
2. Range. A: y = z. B: exp(p) = x - z. Each alone allows any (x, y). Together they give x > y.
3. Degenerate coefficient. A: z = 0. B: z p = y. Each alone allows any y. Together they give y = 0, although p is private.

**Corrected statement (proved here; elementary).** Items have equations G_i(x, z, p_i) = 0, with z unmeasured and possibly shared, p_i in a range P_i, the ranges independent, and p_i occurring nowhere else (not in K, not in another item). Call item i **neutral** if for every solution (x, z) of K there is p_i in P_i with G_i = 0. Let all items but item 1 be neutral. Then π(I) = π(item 1) for a set I containing item 1, and π(I) = π(K) otherwise.

Proof. One inclusion is trivial. For the other, take a solution of K (with item 1 if it is in I) and choose each p_i separately; the choices do not interact.

- **Local form.** At a solution (x₀, z₀, p₀) with p₀ inside P_i, with G_i continuously differentiable and ∂G_i/∂p_i of full row rank, the implicit function theorem gives neutrality nearby. Inequalities may still appear far from that point.
- **Exempt item.** Item 1 needs no private quantity.
- **Where to look for a joint relation.** Unmeasured quantities shared between items. A bipartite matching between equations and unmeasured quantities (standard result, source not opened) finds the generic case only. It misses ranges (also when the shared quantity is matched), special coefficients, unknowns that enter only in a combination (x = p + q and y = p + q give x = y), shared unknowns with ranged private ones (x = p + s², z = p - t² give x ≥ z), and one function under two names.

**Free functions and free numbers.** A free number solves one equation. A free function can solve one equation at every epoch, so it absorbs more. It is still not unlimited: V(φ) is one value per φ, so if φ turns back, the two passes must agree. That condition belongs to the rule with a one-field action alone.

## F03 · Application

| Item | Meets the condition? | Why |
|---|---|---|
| rule | yes | without an action there is no equation; with one, J (or V') solves the field equation. J is taken as independent of the history averages; the construction below does not need this |
| O1, O2, O3, O6 | yes | read as adding no equation |
| O5 local | yes | ΔΛ solves the closure for any real Λ (theory.md E4) |
| **O4** | **no** | two equations, no unmeasured quantity (Standard Model running) |
| **O5 global** | **no, or not by a private quantity** | fixed contents: closed space and Λ_res ≤ 0 for fluids (H1 to H7); with a light scalar the sign depends on the cutoff (H10) |
| **N1** (assumption) | **no** | its equations contain only measured quantities |

**O4, global O5, N1 among themselves.** O4 restricts couplings and v/M_Pl; v_bare absorbs the only link to O5. N1 speaks of drifts, which are measured, so with O4 the union is just both lists. No joint restriction by the definition of F02. O4 with constant couplings and O5 form a product.

**Rule with global closure.** This is the case with shared quantities: V, φ, ρ and β are in both equations. The argument is a construction (first given in [review-2](review-2.md), case a; checked here, with one premise added).

Setup. Closed space, one canonical field, dust D/a³ (radiation changes nothing essential). T = -ρ + φ'² - 4V, so Λ_res = (κ/4)⟨-ρ + φ'² - 4V⟩. Gravity sees only U = V + Λ_res/κ. Put V = U - Λ_res/κ into the closure: Λ_res cancels on both sides and leaves ⟨-ρ + φ'² - 4U⟩ = 0, that is ⟨R⟩ = 0. So the split is a convention: fix the zero of V as one likes, and Λ_res = κ(U - V) then satisfies the closure exactly when ⟨R⟩ = 0. With a³R = 6(a²ä + aa'² + ka), one integration by parts gives

(C)  Q = [a²a']_bang^crunch + ∫ a (k - a'²) dt = 0.

The bang has a' > 0 and the crunch a' < 0, so the bracket is negative; with the cutoff it is not zero. For k ≤ 0 the integral is not positive either, so the closure alone needs k > 0.

Future. Choose a(t) and read off the field: κφ'² = 2(-Ḣ + k/a²) - κρ, κU = Ḣ + 3H² + 2k/a² - κρ/2. While φ' ≠ 0 the field is monotonic, so U on new values is free, the field equation holds by conservation, and β can be turned smoothly to zero.

1. Expand from today to a radius a_L > a* = κD/(2k), and stop there smoothly.
2. Stay static for a time τ. There κφ'² = 2k/a_L² - κρ > 0 and κU = 2k/a_L² - κρ/2 > 0, R = 6k/a_L² > 0. This adds exactly **+ k a_L τ** to Q. This is the term that balances the rest.
3. Collapse with a fixed shape, down to the cutoff. In kination a'² ∝ a⁻⁴, so this part of Q is negative and grows as a logarithm of the cutoff, plus the negative end of the bracket. It is finite and does not depend on τ. So the kinetic end does not spoil step 2: choose τ after the cutoff.

If Q without the static phase is negative, take τ = -Q/(k a_L).

**If it is positive (repair from review-3, derived again here).** A faster collapse is not enough. With a density cutoff |H| ≤ H_c, so one monotonic collapse from a_L lowers Q, integral and end term together, by an amount of order a_L³H_c at most. Instead, choose a_L > 20a* and add cycles before the static phase. Each cycle goes from a_L down to a₁, with 2a* < a₁ < a_L/10, and back:

- Path: a = a₁ cosh ωt, ω² = k/(2a₁²), so a'² = (k/2)(a²/a₁² - 1). The lower turn is this smooth bounce. At a_L there is a quick smooth turn with Ḣ < 0.
- Friedmann and field: Ḣ = k/(2a²), so κφ'² = k/a² - κD/a³ > 0 for a > 2a*. The field density is positive, falls while the space expands and grows while it contracts. H² ≤ k/(2a₁²) stays below the cutoff. In the quick turns Ḣ < 0 keeps φ'² > 0.
- V: φ' never vanishes, so φ goes on to new values through every cycle. There V is chosen to be what the path requires, κU = 3k/(2a₁²) + k/a² - κD/(2a³) in the smooth parts and strongly negative in the quick turns, with β = 0. So U repeats a similar shape on successive field intervals. This uses the free smooth V.
- Sum: each half cycle adds (a₁k/ω)(S - S³/6), with S² = a_L²/a₁² - 1 > 99, which is negative. The quick turns add as little as wished.

After enough cycles Q is negative, and then the static phase closes it. So a balance exists for either sign of the rest. This is a hand argument with smooth joins assumed.

**Added premise (step 1).** With β = 0 in the future (a choice of this construction) and φ'² ≥ 0 the field's density ρ_φ cannot grow while the space expands. To reach a_L, κρ_φ/3 today must exceed the largest value of k/a² - κD/(3a³), which is 4k³/(3κ²D²) at a*, unless today's radius is already beyond a*. In density parameters: Ω_DE > 4|Ω_K|³/(27 Ω_m²). For Ω_m about 0.3 and |Ω_K| below 0.01 this holds by many orders (arithmetic, not a fit). So with β = 0 review-2's "any U₀ and any matter density" is too wide. The threshold is sufficient for this construction, not necessary: masses that fall on new field values (βφ' < 0) feed the field from the dust and were not examined. Below the threshold the case is open.

Under these premises and above that threshold, the measured past (drift, total dark energy, curvature size, density) is not restricted by rule plus closure beyond k > 0, which the closure gives alone. The premises fail, for example, if V is analytic (the past fixes it everywhere) or the field stays in an already visited well. Then the question is open again. The construction shows existence only; the static phase and the collapse need not be stable (the static phase is of Einstein's type and needs exactly tuned data; theory.md H13).

**Zero drift.** A constant, decoupled field satisfies the rule alone. It does not settle the rule with the global closure: a positive dark energy that never decays gives no crunch and no finite history. Then something must move later: the field, after a past in which it was moving, or another component (K allows one).

**Checks.** [check.py](check.py) runs the matching on all subsets (494 runs). This is **bookkeeping, not evidence**: it restates the typed table. ρ and β now carry the same names in the rule and the closure, and still no circuit appears, because each equation has other unmeasured names of its own. A changed table does give a circuit. The script also checks (C), the static phase and the barrier height, and runs one small quadrature of the construction.

**Rule with O5, the other reading.** If history averages are called measured, the field equation and the closure are one relation each, and the union is their intersection by definition.

**Where the formalisation decides.**

- **O4 at every point, with couplings as fields** (not in the postulates). Then O4 gives two relations among drifts, by itself. N1 fixes some of those drifts, not the weak mixing angle or m_H/v. By the definition of F02 putting N1 into them is not joint in any case.
- **O3 read as fixing the two-origin mass formula, with N1.** Then ratios of clock drifts are fixed by composition. That is Damour and Donoghue's framework with α fixed (theory.md N1). It is not STO's own, and here the formula counts as K.
- **O4 fails the data** (theory.md D3). A union that contains O4 has no solution at the measured Standard Model values. The statements above are about the equations, not about an allowed world. With D4's new fields O4 gains unmeasured couplings and becomes neutral locally, at the price of fields that STO's postulates do not contain.

## F04 · What would change it

None of these is adopted. None is a postulate of STO.

| Added premise | Relation | Needs two postulates? | Excluded by data? |
|---|---|---|---|
| 1. O4 at every point, and every electroweak coupling, m_H/v and the Yukawas fixed (N1 widened) | no drift of v/M_Pl or v/Λ_QCD (conjecture: needs a non-zero Jacobian) | O4 and the premise; not two postulates | the drift part no; O4's values fail (D3) |
| 2. No field at all in the history, dust only, closed space (content fixed) | Λ_res = -2.81 k/a²_max (theory.md H3: \|Λ\|/3 = 0.938 k/a²_max) | no, O5 alone; it contradicts the rule | not as a residual: theory.md H8 bounds \|Λ_res\| below 0.42 % of the observed Λ and needs a separate transient dark energy. The observed positive Λ cannot be this Λ |
| 3. One field, constant β, V = V₀e^(sφ) (functions become numbers) | the field equation at several epochs ties the drifts to s and β | no, rule with the premise | not while every drift is compatible with zero (R345 F05) |

Premise 2 is the only one that fixes a number. The number needs k/a²_max, which is not measured.

## F05 · Negative control

Tree-level electroweak theory, split into two "postulates". Gauge: e = gg'/√(g² + g'²). Doublet: M_W = gv/2, M_Z = √(g² + g'²) v/2, G_F = 1/(√2 v²). Unmeasured: g, g', v. Four equations, three unmeasured quantities. Neither part alone has a relation. The method finds one circuit that uses both, and exact substitution confirms

M_W² (1 - M_W²/M_Z²) = e²/(4√2 G_F) = πα/(√2 G_F).

Spoiled version: give the doublet a free ρ parameter that the theory does not have. The relation is then lost. So an invented free quantity would hide a relation, and each private quantity in F01 has to be one STO really has. The weakest entries are J, V and β of the rule (they need the chosen action) and ΔΛ (it is in the local theory).

This control tests the search for shared unknowns only (g, g', v are declared unmeasured; declared measured, the relation would not count). It tests neither ranges, nor the definition, nor F01.

**K3.** No joint equation or inequality found in this formalisation, under the premises of F01 and the added premise of F03. This is not a flat no.

**Weakest step.** Two places. The table of F01 is a choice: a postulate written as a stronger equation (O3 or O4 above) changes what has to be checked. And the free smooth V does all the work for the rule with the global closure: with a fixed finite family of potentials the count changes and that case is open again.

**What is proved, known, conjectured.** Proved here: the statement of F02 (elementary), its three counterexamples, the electroweak control, identity (C) and the construction of F03 under its premises (a hand argument with exact checks of its formulas and one quadrature, not a formal proof of the smooth gluing). Known and imported: the entries of F01 (theory.md rows, not rerun). Conjecture: the Jacobian in F04 premise 1.
