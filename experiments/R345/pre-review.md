# R345 · Review of the draft before freezing

2026-12-24. Opened: the order, ROADMAP-05, DRAFT.md, DECISIONS (roadmap 5), P186 README, R344/decisions.md, STO docs/theory.md, proofs/desert.py, proofs/anomaly.py, docs/decision-o5.md. Not run: any STO proof. Not opened: Kaloper and Padilla, Shaposhnikov and Wetterich, Froggatt and Nielsen; what is said about them beyond STO's own text is "standard result, source not opened".

"theory.md" below is related/SPECIAL-THEORY-OF-OBJECTIVITY/docs/theory.md.

## 1. The gate is already answered (ERROR in the plan)

K1 asks for a number fixed by STO and not by one of its sources. The texts already say no, row by row.

| Part | Exact quote | What follows |
|---|---|---|
| Whole | theory.md, status: "Every ingredient is known physics; what is proposed is how the pieces are put together." | Only a joint relation could count. |
| O4 | "**postulate.** Known from Shaposhnikov and Wetterich 2009." | Its relations belong to a source. |
| O4 | "With new fields, F1 and F2 can always be met by choosing two couplings (D4). The foundation becomes a prediction only with a third, independent condition." | With new fields, nothing is fixed among observables. |
| D4 | "they fix couplings and predict no observable." | Same. |
| O5 | "Sequestering itself (a finite history, a future collapse) is imported, not derived" | Its relations belong to Kaloper and Padilla. |
| O5 local | decision-o5.md: "exactly GR with a free Λ, plus the cancellation" | Nothing is removed. |
| Selection rule | "the demand cannot be refuted by a null result, since a field may couple arbitrarily weakly" | It adds fields and fixes no value. |
| All | P186: "As far as this project found, it forbids nothing that the frameworks it uses allow." | A fixed number would forbid something. |

The last row is a search result of this project ("as far as this project found"), not a proof. ROADMAP-05 itself and DECISIONS already state the answers for O4 and O5 one by one. DECISIONS, roadmap 2, records the lesson: "a gate whose answer is known when it is written is not a gate."

**What is still open.** Only one thing: does any pair give a joint relation that neither member gives alone? Section 4 tries this on paper and finds none that survives. So the run should be short (one table and three checks), and the plan should say that the expected answer is "no".

## 2. The counting rule is not well defined (ERROR)

- **Counterexample 1, a restriction by hand counts.** N1 sets "α fixed (d_e = 0) and every fermion mass following the Higgs value". Against Damour and Donoghue this removes four of five couplings. Delete the assumption and they are free again. No single source fixes them. So the rule counts them for STO, although they were put in by hand. N1 is not one of O1 to O6. O3 does not imply it: constant Yukawas and constant α are extra.
- **Counterexample 2, stacking counts.** ROADMAP-05's question, "fewer free numbers than the known theories they come from", is answered "yes" by any union. O4 removes two numbers from the Standard Model and O5 removes one from GR. Together they remove three, more than either source. The rule under "Rules" says "no". The two texts disagree.
- **Counterexample 3, redundancy.** If two postulates each imply the same relation, deleting one frees nothing, so the relation never counts, even if no source has it.
- **"A number" depends on the solving.** F1 = 0 may be read as fixing m_H, m_t or α_s. Count independent equations, not named numbers.
- **"Source theory" is not listed.** Freeze the list, or it can be chosen after the result.

Fix: count joint relations only (see the text below).

## 3. What the draft forgets (GAP)

- **Standard Model.** All Yukawas, CKM angles and phase, three gauge couplings, v, the Higgs self-coupling, θ_QCD.
- **Neutrinos.** Masses, mixing angles, phases (1 or 3), Dirac or Majorana. D4 and L11 use y_N and a heavy mass.
- **Dark matter.** It is not in "Standard Model plus GR", but ⟨T⟩ contains it. Name its mass or fluid law and its abundance.
- **Non-minimal couplings.** ξ for the Higgs and every added scalar. T2's trace depends on ξ.
- **Gravity beyond Einstein.** Coefficients of R², Weyl² and Gauss-Bonnet; M_Pl.
- **Trace anomaly.** The a and c coefficients follow from the field content and add no number. The □R coefficient depends on the R² counterterm. □R integrates to a boundary term; Gauss-Bonnet to a topological one; Weyl² vanishes on FRW.
- **Sequestering's own inputs.** The function σ and scale μ in Kaloper and Padilla (standard result, source not opened), flux constants in the local form, the topology of space.
- **Extra sectors.** The transient dark energy required by H8; H10's scalar potential and mass; the singularity cutoff ρ_cut, on which Λ_res depends logarithmically.
- **Selection-rule fields.** V(φ), the coupling differences, φ and φ̇ at the start.
- **History.** Curvature, densities of each component, baryon and dark matter abundances, perturbation amplitude. "Uniform universe" drops the last and all inhomogeneous collapse (C6).

## 4. The pairs, on paper

These are short arguments, not checked proofs.

**O4 with O5.** O4 is two conditions on dimensionless couplings at M_Pl. O5 removes a constant vacuum energy (C2), so it is blind to the level of the potential that O4 shapes. One link is possible: sequestering makes m/M_Pl historical (G3), and O4's running length is ln(M_Pl/v). But O4's relation among couplings and ln(M_Pl/v) is already Shaposhnikov and Wetterich's. O5 sets the scale factor through σ and the 4-volume, and σ is free. Nothing new comes out. Side point to record: G1 says ratios do not depend on λ, but the couplings evaluated at the gravitational M_Pl in matter units would depend on ln λ through running (conjecture).

**Selection rule with O5 (global).** Let φ carry a ratio. Integrate its field equation over the closed history. The result links the average of V′(φ) to the average of the coupling times T, plus the flux a³φ̇ at the two singular ends. The flux is set by initial data and does not vanish in general. Even without it, V and the coupling are free functions, and ⟨V′⟩ is not ⟨V⟩. No relation between measured numbers. The rule only adds numbers.

**O3 with the closure.** Λ = κ⟨T⟩/4 with T = masses plus running. The constant condensates drop out (C2). What remains is matter's energy, the plasma term of A3 and curvature anomaly terms. All are multiplied by or divided by the 4-volume, which is set by the initial data. So there is one equation that gives Λ_res from the history. That is Kaloper and Padilla's equation. The dust value |Λ|/3 = 0.938 k/a²_max (H3) is a pure number, but it is Avelino's, refers to a future turnaround, and changes when a scalar is added (H10).

**One more pair the draft should test: selection rule with O4.** Suppose the rule applied to the couplings too, so that y_t and the gauge couplings vary. If O4 holds at every point, then at M_Pl, with λ = 0, the one-loop condition is 6 y_t⁴ = (3/8)[2g⁴ + (g² + g′²)²] (standard result, source not opened). This ties a variation of y_t to variations of g and g′. It is a real joint equation, but it does not count: (i) STO applies the rule to mass ratios only (R344 decision 6), so this needs a new postulate; (ii) in the Standard Model alone F2 fails (D3: β_λ = +1.3 × 10⁻⁴); (iii) the rescue by new fields (D4) puts unmeasured couplings into the equation, which empties it. Note also that the rule, taken for all dimensionless numbers, conflicts with N1's fixed α.

## Verdict

Do not freeze the draft as written. F01 to F03 are mostly restatements; say so. Keep the run short.

## Exact corrected protocol text

```
# R345 · Protocol

Status before the run: the expected answer is NO. STO theory.md and P186 already say
that each ingredient is imported and that D4 "predict[s] no observable". This run checks
the one part not yet written down: joint relations between postulates. It is a check of
a known answer, not a discovery test, and not blind.

Question: is there an equation or inequality among quantities that can in principle be
measured, which follows from the background plus two or more STO postulates, and from
no single listed source plus the background?

Background: Standard Model with neutrino masses, a dark matter component, general
relativity with a cosmological constant, FRW initial data.

Sources, fixed now: Shaposhnikov-Wetterich 2009 (O4; also the earlier multiple point
principle of Froggatt and Nielsen); Kaloper-Padilla 2014 and KPSZ 2016 with Avelino
2014 (O5); Damour-Donoghue 2010 (varying ratios); P1-P3 and the trace anomaly (O1-O3).

Counting rule:
- Count independent relations, not named numbers. Equalities and inequalities apart.
- A relation counts only if every premise is a postulate (O1-O6 or the selection rule)
  or background, and it fails when any one of the postulates used is dropped.
- A value or restriction put in by hand (N1: alpha fixed, fermion masses following v)
  is an assumption, not a postulate. Report what it gives separately; it does not count.
- New fields, functions, cutoffs and initial data are added to the count.
- A relation that needs a premise already contradicted by data (F2 in the Standard
  Model alone, D3) is reported and does not count.

F01. Table: for each of the selection rule, O1-O6 and N1: relations given, their
source, numbers added. Include Yukawas, neutrino parameters, dark matter, xi,
curvature-squared terms, sequestering's sigma and mu, transient sector, cutoff, the
field's potential and initial value, initial data of the history.
F02. O4: cite D3 and D4; do not recompute. State the numbers added by a rescue.
F03. Joint relations, four pairs, global form and local form: O4+O5, selection rule+O5,
O3+O5, selection rule+O4. For each: the equation, then which clause of the counting
rule it passes or fails. In the local form Delta-Lambda is free.
F04. Gate K1. "No" means: none found in these pairs, under these premises. It is not a
proof that no relation exists; triples were not examined.

Fails if: a relation is reported as STO's own while one source or a hand-set
assumption already gives it.
```

Also fix in ROADMAP-05: replace "leave fewer free numbers than the known theories they come from" with "give a relation that none of its sources gives alone".
