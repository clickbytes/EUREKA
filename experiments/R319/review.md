# R319 review 1 (independent, adversarial)

2026-12-24. Reviewed: PLAN, NOTES, check.py, sources; STO theory.md (O, F, S, G, N, H, L, E rows) and bridges.md section 1. `check.py` was replayed and passes. No web source was opened. No outside paper was re-read.

## Summary

The verdict **G3 = no stands**. Two statements about the counting are wrong as written (E1, E2), and STO's trace-coupling row is missing from the premises tested (G2).

| Target | Verdict |
|---|---|
| F01 allowed form | Action correct. Premise P3 and the count need repair (E1, G1) |
| F02 premises | Fix the scale-symmetry count (E2), the constancy condition (W1) and add the trace coupling (G2) |
| F03 relatives | Accept as a shallow comparison, as already labelled |
| F04 map | Added row rederived and correct under its premises |
| F05 gate | "No" accepted. Scope and u = const wording (W3, W4) |

Weakest step: F01. Two independent fields χ1, χ2 are assumed together with "pure numbers fixed".

## ERROR

**E1. P3 contradicts two independent fields.** With the high-scale strong coupling, the Yukawas and the thresholds fixed, Λ/M is a function of v/M: that is premise D. F01 says that "without P3 ... the high-scale gauge couplings are further free functions", so under P3 they are fixed. Then D follows from P3 and the count is two functions of one variable, not four of two. Section D itself lists "high-scale strong coupling ... fixed" as an added premise, so the intended P3 does not contain it.

Fix:
- P3: "The Yukawa couplings, the low-energy α and pure numbers are fixed. The high-scale strong coupling is **not** fixed: an independent Λ/M means that g3 at a fixed high scale depends on χ."
- F01 count: replace "no direct coupling to F² (by P3, not by the principle)" with "no direct coupling to the photon term. A coupling to the gluon term at the high scale is present; it is what makes χ2 independent of χ1."
- "Without P3" sentence: replace "the high-scale gauge couplings" with "the other high-scale gauge couplings".

**E2. "Seven functions" is one too many.** With exact scale invariance ln ρ appears only through derivatives and not in matter. The shift ln ρ → ln ρ + g(χ) therefore costs nothing in the coupling and removes one function from the mixed terms K_ρa (two components, functions of two variables). The invariant count is **six**: K_ρρ, one of K_ρa, three K_ab, and V. Moreover the conserved shift current lets ρ be eliminated: once it has redshifted away, the ratios see the metric K_ab − K_ρa K_ρb / K_ρρ and V, again four.

Fix: "ρ adds K_ρρ and K_ρa. One function is removed by redefining ρ, leaving six; at late times ρ can be eliminated and four remain." In the table write "4 (6 with the spare field before ρ is eliminated)". In check.py, `count(3)==7` counts components, not invariants. `count()` is a tautology and should not be read as evidence for any count.

## GAP

**G1. Dark matter and other masses are left out of the count.** P1 says the ratios are carried by two fields "and nothing else". A dark-matter particle mass (or a heavy neutrino mass) not built from v and Λ is then a further free function m_DM(χ)/M in S_m. F05 mentions it as part of the missing premise, but F01, F04 and F05 count "four". Fix: "four functions of two variables in the visible sector, plus one for every further independent mass ratio (dark matter, neutrino scale)".

Related: S_m also assumes that matter depends on χ only through masses and one common metric. P2 allows ∂_μχ^a J^μ couplings to non-conserved currents, with further free functions. Add to P3 or to Limits: "no derivative couplings of χ to matter currents".

**G2. STO's trace coupling is not tested.** theory.md L8 ("Model B follows from a coupling to the trace") and L15 are the nearest thing in STO to a selection of the coupling. L15 states that a pure trace coupling leaves v/Λ unchanged at linear order, and leaves the reading to the author. This premise would remove the motion of u altogether, with no free number for u. It is not a postulate (O1 names T but states no field coupling), and it conflicts with the rule that v/Λ be a field. Add a row to F02 and F04: "Field coupled to the trace only (STO L8, L15, open question): masses move together, u is not sourced; K and V of u are not fixed. Not a postulate."

Also record what was searched and found not to restrict K or V: the selection rule with F1 to F3, O4/F2 (conditions on SM couplings at the Planck scale, D4: "predict no observable"), O5 and the H rows (the H10 potentials are examples), L4 (sourcing through gravity), N4 and N7 to N12 (prices of chosen models). I found no STO statement that fixes K or V. theory.md, "What is not proved", itself says the demand "cannot be refuted by a null result, since a field may couple arbitrarily weakly". Quote it in F05: it is the strongest support for the verdict.

## WORDING

**W1. Scale symmetry and constancy.** "v/Λ is constant only if V has an isolated minimum in both ratios and the fields sit there" is too strong and too exact. A valley along u = const can also hold u if K and the matter source do not push across it. At a minimum, matter density still shifts the fields by about ρ_matter divided by the mass squared, with composition dependence. Fix: "Exact scale symmetry leaves the ratios rolling on V. They relax toward a minimum if V has one; u is then constant up to a density-dependent shift and the remaining oscillation, both small for a heavy field. The symmetry does not supply the minimum." In the table: "u ≈ const".

**W2. "u is massless and driven by matter. It moves."** (C strong) Write "generically moves": with free K and free dark-matter response the cosmic source along u can vanish.

**W3. "Every limit is met ... by u = const."** For generic K the two-field action does not have u = const as a solution in the presence of matter. u = const is the frozen sector, where u is not a field, which STO's rule rejects. Fix: "met with no free number by ordinary physics, where u is a constant and not a field".

**W4. Scope of the verdict.** Fix: "No allowed law with a moving u is singled out by the principle or by any premise tested here." A one-number law does exist once D, V = 0 and constant K are added by hand, so the sentence must not be read as "no such law exists".

**W5. Missing premise.** Accurate. Add "and every further mass ratio" after "dark matter's mass". "Its only test is the equivalence-principle signal" should read "its most sensitive test found here": the same β also gives the relations with γ and α in section D.

**W6. Last F04 row.** "plus dark-matter coupling" contradicts the premise that dark matter has the same a. Write "1 number (β); dark-matter coupling set equal by hand". Keep "≤": 1.7·10⁻¹¹ is an upper bound conditional on a_DM = a. A different a_DM rescales it by a_DM/a_Earth, and η does not bound that. a = 0.30 for the Earth is the R298 approximation.

## OK

- **Action.** F(χ)R̂ is removed for F > 0 by ĝ → Fĝ; this shifts χ_a by −½ ln F, keeps u and keeps the form m_A = Λ F_A(u). G(χ)□χ reduces to kinetic terms. The unit-frame rewriting and coefficients are right.
- **Invariant content.** In fixed χ (fixed by the masses) the data are K11, K12, K22, V. In conformally flat coordinates of K the data are one conformal factor, V and two coordinate maps in the masses: again four (up to functions of one variable). So "four" is not an artefact of coordinates, given E1 and G1.
- **Couplings** f_A and 1 − f_A, sum 1; weak-field factor 1 + 2 α_A K⁻¹ α_B.
- **Sequestering row** agrees with G1 to G3: the common ratio is one historical constant, v/Λ is untouched, and STO does not say which combination stays fixed when u varies.
- **Link:** u = (7/9)χ1 and a_A = 2/9 + (7/9) f_A.
- **Least coupling:** (f_A, 1 − f_A) never both vanish.
- **Added row, rederived.** φ = √K χ1, β = a/√K. Matter era: φ̈ + 3Hφ̇ = −3βH², so φ'' + (3/2)φ' = −3β and φ' → −2β. G_AB = G(1 + 2β_Aβ_B), so η = 2β_E Δβ = 2 a Δa/K. Hence |Δχ1| = 2aN/K = Nη/Δa and Δu = (7/9)Nη/Δa. No missing square root or Planck factor. Δa = (7/9)(2.8·10⁻³) = 2.2·10⁻³. With |η| ≤ 7.0·10⁻¹⁵ and N = ln 1101 this gives 1.73·10⁻¹¹. Starting at rest and late dark energy only reduce the motion. (1 − γ)/|η| = 2a/Δa = 273 is consistent. The sign (v larger in the past) is right.
- **G3 = no:** there is no measured non-zero change to explain, and nothing in STO fixes K or V.
