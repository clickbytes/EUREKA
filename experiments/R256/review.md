# R256 · FR35 · Independent review

The reviewer derived F01 to F04 from [PLAN.md](PLAN.md) alone and then read the author's notes and the case page. Replay: `.venv/bin/python experiments/R256/review_independent.py`.

## 1. Reviewer's derivation

**F01.** Let `s = σ(e)`, `σ(0) = 0`, with `σ` differentiable at 0 and derivative `C` invertible. Then every family of solutions with `e → 0` has `e = C⁻¹s + o(|s|)`. Differentiability alone is not enough: `σ = e³` has `C = 0`. A stable energy adds `C = Cᵀ ≥ 0`, not invertibility (`W = e⁴`). No energy and no sign of `C` is used. At `T > 0`, `d⟨x⟩/df = Var x/kT > 0` if `Z(f)` is finite on an interval around 0 and `x` is not almost surely constant.

**F02.** Count by characters. Without energy the number is `⟨χ²⟩`; with energy it is `⟨(χ(g)² + χ(g²))/2⟩`; `χ` is the character on symmetric tensors. Results: none 36/21; `SO(3)` 2/2; `O`, `T_d`, `O_h` 3/3; `T`, `T_h` 4/3; `SO(2)` 3/2; `O(2)` 2/2. Central pair forces, affine motion, no initial stress and no thermal motion make `C` fully symmetric: 15 constants, `λ = μ`.

**F03.** `W(QF) = W(F)` gives `W = Ŵ(FᵀF)`, hence `σ = FSFᵀ/det F`, symmetric. Without energy, objectivity gives `σ = Rσ̂(U)Rᵀ`, which also removes the rotation to first order about a stress-free state. With prestress `S₀` the term `ωS₀ − S₀ω` stays.

**F04.** Positive energy: `μ > 0`, `K > 0`, so `−1 < ν < 1/(d−1)`. Real speeds: `μ > 0`, `λ+2μ > 0`.

The results agree with the author's. All counts and formulas were reproduced.

## 2. Findings

1. **ERROR, short answer of the case page.** It lists stress a function of strain, stress-free reference, and invertible derivative, then says that small loads give small deformations in proportion. This omits SMB, which the page's own table marks NEEDED. `W = e²(1−e)²` meets every stated condition, and a small load is also held near `e = 1`. Say "there is a small deformation in proportion to the load", or "the states near the reference". Existence of that state also needs continuity near 0, not differentiability at the one point. The same short answer says that a solid with no preferred direction has two constants, but omits the first-gradient premise and the absence of extra fields, both marked NEEDED. It also uses "no preferred direction" for the material (MSY), while the table defines those words as ISO, a property of space.

2. **GAP, strain-only law, FGR "UNRESOLVED (not tested)".** It can be decided with what the run already has. (a) If the claim is "the stress depends on the strain at the point", FGR is NEEDED: `s = Ce − ℓ²C∇²e` from F02 is isotropic, has an energy, is stress-free and has no extra field. (b) If the claim is "the rotation itself does not enter", FGR is REDUNDANT at linear order for any finite order of gradients: `u_{i,jk} = ∂_kε_ij + ∂_jε_ik − ∂_iε_jk`, so higher gradients are strain gradients, and objectivity removes the first-order rotation. The row must say which claim it judges.

3. **GAP, symmetric stress, FGR.** "UNRESOLVED" is safe, but the reason can be made exact. For the model `β|∇θ|²` the couple-stress force stress has antisymmetric part `A` with `A_xy = β∇²θ`. The symmetric tensor `τ = −β∇²(ε − (div u)1)` has `div τ = div A` identically (checked). So in this model a local symmetric stress with the same bulk forces exists. The verdict therefore depends on the definition of stress: NEEDED for the variational force stress with a separate couple stress; not shown NEEDED if any tensor with the right divergence counts. Boundary tractions were not compared.

4. **GAP, micro-rotation countermodel (two rows, NXF).** The model is invariant only under infinitesimal rotations, while ISO is stated for all rotations. So "keeps every other premise" was not shown. A completion exists: `W = μE:E + (λ/2)(tr E)² + (α/8)|R(φ)ᵀF − FᵀR(φ)|² + (γ/2)|∇φ|²`. It is unchanged by `F → QF`, `φ → φ + q`, and linearises to the author's energy. The note also does not show that the antisymmetric stress is nonzero in an equilibrium. One is `u = (0, v(x))`, `φ = cosh(x/ℓ)`, `v′ = 2θ`, `θ = αφ/(2μ+α)`, `ℓ² = γ(2μ+α)/(4αμ)`; then `P_yx = 0`, `P_xy = −2α(θ−φ) ≠ 0`. Both are checked. The verdicts NEEDED stand.

5. **GAP, central forces.** F02 puts four premises into CPF: pair forces, affine motion, no thermal motion, no initial stress. The case page defines CPF as "central pair forces" only, and has no row or verdict for the other three. Prestress is plainly NEEDED (under pressure `p` the wave moduli differ by `C₁₂ − C₄₄ = 2p` in a central-force crystal; reviewer's memory, not checked here). Affine motion and zero temperature are untested, so UNRESOLVED. The origin of CPF is "new" in F02 and "imported" in the case table.

6. **GAP, unlisted or unjudged premises.** The strain-only result lists "no memory" and DIF, and neither has a row. The bounds assume a linear law and a stress-free state; only PSD and isotropy have rows. The plane, class `T` and cube rows do not restate their premise sets. The origin "from F03" for SYT is not one of STO, imported, new.

7. **GAP, finite systems and large size.** F01 says "In the limit of large size the derivative can go to 0 or infinity (F05)". F05 proves no such case: it says that large systems "need not" keep finite constants and leaves sheets UNRESOLVED. Either give an example or write "is not proved to stay finite and nonzero". The case page states `Var(x)/kT > 0` for "a finite system in a Boltzmann state" and drops the two conditions of F01: `Z(f)` finite near `f = 0`, and `x` not constant. The first one fails for a solid with breakable bonds under tension, so it matters.

8. **WORDING, Maxwell body.** At a fixed time after a step load, `e = s(1/E + t/η)` is proportional to the load. The model shows that no single function `s = σ(e)` exists, not that proportionality fails. The row is right for the law as stated (`e = C⁻¹s` from a state function). Add this sentence, since the plan asks about proportionality to force.

9. **WORDING, stress-free reference "REDUNDANT for increments".** The proof is right only when DIF, NDG and SMB are moved to the loaded state. Say so in the row.

10. **GAP, fluid comparison.** In the plane without mirrors FR28 has four coefficients, including `ξ`, a pressure proportional to vorticity. The solid has three without energy. The reason is that ISO (objectivity) forbids a rotation term, while FR28 asks only for Galilean frames. F05 does not say this; it is the sharpest difference between the two cases.

11. **WORDING, experiment.** The source gives `C₁₁ = 297.0(1)`, `C₄₄ = 155.7(5)`, `C₁₂ = 95.2(7)` GPa as constant terms of polynomial fits, with zero-pressure points from earlier ultrasonic data included, at 300 K. So the numbers are not a Brillouin measurement at zero pressure alone. The numbers, the difference `−60.5` GPa and the conclusion are right. Say "fit values at zero pressure, 300 K".

12. **WORDING.** The case page says each countermodel is checked and that "a table is in F05". That table covers six countermodels, not the gradient, class `T`, micro-rotation, volume-term, odd-torque, fixed-axes, rigid-turn or bound models. In §4, `σ ∝ e^{2m−1}` is the leading term only, and "the two springs respond linearly, with stiffness ∝ √T" holds at low `T`. The thin-sheet result of F05 (flat sheet: membrane force `∝ w³`) is not on the case page, although the plan asks for thin sheets; F05 argues it by analogy and does not derive it.

Sources opened by the reviewer (fetch summaries): [Zha, Mao, Hemley](https://pmc.ncbi.nlm.nih.gov/articles/PMC17603/) and the abstracts of [1511.02049](https://arxiv.org/abs/1511.02049), [1508.05257](https://arxiv.org/abs/1508.05257), [2009.07329](https://arxiv.org/abs/2009.07329), [1902.07760](https://arxiv.org/abs/1902.07760). The claims taken from the four abstracts agree with them.

## 3. Verdicts

| row of FR35 | author | reviewer | remark |
|---|---|---|---|
| linear law, STF | NEEDED | agree | finding 8 |
| linear law, DIF | NEEDED | agree | |
| linear law, NDG | NEEDED | agree | |
| linear law, SMB | NEEDED | agree | finding 1 |
| linear law, SFR for increments | REDUNDANT | agree | finding 9 |
| linear law, ENE and STB | REDUNDANT | agree | proof complete |
| 2 constants, ENE | REDUNDANT | agree | |
| 2 constants, MSY | NEEDED | agree | |
| 2 constants, FGR | NEEDED | agree | |
| 2 constants, SYT | NEEDED | agree | |
| cube group, ENE | REDUNDANT | agree | |
| tetrahedral class, ENE | NEEDED | agree | |
| plane, ENE given mirrors | REDUNDANT | agree | |
| plane, ENE without mirrors | NEEDED | agree | |
| one constant, CPF | NEEDED | agree | finding 5 |
| symmetric stress, ENE | NEEDED | agree | for the listed set only |
| symmetric stress, ISO | NEEDED | agree | |
| symmetric stress, NXF | NEEDED | agree | proof completed in finding 4 |
| symmetric stress, FGR | UNRESOLVED | agree | finding 3 |
| strain-only, ENE | REDUNDANT | agree | proof complete |
| strain-only, ISO | NEEDED | agree | |
| strain-only, SFR | NEEDED | agree | |
| strain-only, SMG | NEEDED | agree | |
| strain-only, NXF | NEEDED | agree | finding 4 |
| strain-only, FGR | UNRESOLVED | **disagree** | decidable, finding 2 |
| bounds, PSD | NEEDED | agree | |
| bounds, isotropy | NEEDED | agree | |

## 4. Weakest step

The weakest step is the handling of the first-gradient premise in F03 and the stress definition behind it (findings 2 and 3). The weakest sentence on the case page is the short answer (finding 1). No formula or count was found wrong.

## Second round (2026-12-24)

Read: the revised notes, [RUN-001.md](RUN-001.md), [FR35](../../reconstruction/FR35.md) and [P145](../../papers/P145/paper.pdf) with its registry, README and final equations. All seven PDF pages were inspected. New checks are items 10 to 14 of [review_independent.py](review_independent.py). `check.py` passes and its output matches `verification.txt`. The authors' files were not edited.

### Checked and found right

- **Symmetric stress.** The ENE, ISO and NXF countermodels keep the other listed premises. The NXF one now does so at finite rotations. The FGR countermodel also does, provided the stress is defined as in S1 below.
- **Rotation does not enter without FGR.** The proof holds. A uniform turn of the undeformed body kills the antisymmetric part of `A₀`, and every higher gradient of `u` is a strain gradient. See S3 for one condition.
- **Finite completions.** Both are unchanged under `F → QF` and linearise as stated. The static solution satisfies force and field balance in the linearised model.
- **Central forces.** Under pressure the increment is `Cε − p(2ε − (tr ε)1)`. For uniformly spread bonds `C` is isotropic with `λ = μ = c`, so `λ_eff − μ_eff = 2p`. The volume-term model keeps the other three premises.
- **Size and temperature.** The two conditions on `Var x/kT` are now stated. The sheet result `4E(1)δ³` follows from the scaling, with `E(1) > 0` assumed.
- **Short answer.** It is now correct and can be read without knowing the project.

### First-round findings

| no. | status |
|---|---|
| 1 | resolved; see S9 for wording |
| 2 | resolved; see S1 and S3 |
| 3 | not fully resolved: the definition added does not do what the countermodel needs (S1) |
| 4 | resolved; see S7 |
| 5 | resolved |
| 6 | mostly resolved (S6) |
| 7 | resolved in the notes and case page; the paper adds a new overstatement (S2) |
| 8 | resolved |
| 9 | resolved |
| 10 | resolved |
| 11 | resolved; see S5 |
| 12 | resolved; see S8 |

The author's remark on finding 3 is correct: the definition of stress governs all the symmetry rows. Under the wider definition even the fixed-axes model has a symmetric equivalent, `2με − μ(tr ε)1`.

### Remaining items

**S1. ERROR, F03, definition of force stress.** F03 defines it as "the work conjugate of `∇u`", with couples carried as the conjugate of the gradient of a rotation. In the model `β|∇θ|²` that conjugate is symmetric. `∂_xθ = ∂_xε_xy − ∂_yε_xx` and `∂_yθ = ∂_xε_yy − ∂_yε_xy`, so the term does not depend on `∇u` itself, and `∂W/∂(∇u) = 2με + λ(tr ε)1`. The antisymmetric part `A` is not a work conjugate. It is fixed by the moment balance, as the reaction to the constraint `θ = θ(u)`. The same applies to the strain-gradient model used for claim R-a: its conjugate of `∇u` is `Cε`, which would not break R-a at all. A definition that supports both rows: *force stress is the tensor that appears in the local force balance after the higher-order terms are integrated by parts; where couple stresses are used, its antisymmetric part is fixed by the moment balance with `m = ∂W/∂∇θ`*. With that wording the NEEDED verdicts stand. The paper's shorter definition should say the same. (The reviewer's first-round finding 2(a) also assumed this variational stress.)

**S2. ERROR, P145 page 2.** "A finite reservoir-coupled system therefore responds linearly; the range closes as `T → 0`." The second clause is false in general: a harmonic spring is linear for every load and temperature (check 13). It holds for the two unstretched springs. Say "for these springs the range closes".

**S3. GAP, claim R-b (F03, P145, case row J).** The remainder is small only if `H` and its gradients up to order `n` are small. SMG says only that `|H|` is small, and `u = δ³ sin(x/δ²)` has small `H` and large `∇H`. State the stronger condition for row J. The premise "finitely many gradients" has no verdict.

**S4. ERROR, RUN-001.** "F03 is now PROVEN with no open row under the stated definition of stress." Row J still has no memory and DIF as UNRESOLVED, on the case page and in F03. Remark: if DIF means Fréchet differentiability of an objective history functional, the same rigid-turn argument applied to a history `Q(t)` would make memory redundant for R-b. The run did not do this.

**S5. GAP, MgO (case page and P145).** The data are at 300 K, where NTM does not hold. So excluding the four premises jointly says little unless the thermal part is small compared with 60.5 GPa. F05 says it was not estimated; the case page and the paper omit this. Add the sentence.

**S6. GAP, premises without verdicts.** Row G lists LIN and isotropy and has no row for them. F02 still gives the origin of SYT as "from F03" and of LIN1 as "from F01 and FGR"; the case page says "new".

**S7. WORDING, static solution (F03, P145).** It solves the linearised equations, not those of the finite completion. Say "of the linearised model"; any small amplitude times `cosh` is meant.

**S8. WORDING, small items.** (a) P145 page 3: the boxed plane law with `K` needs "no energy, no mirrors". (b) `B₁₂`, `B₄₄` are not defined in the paper. (c) F04 reads PSD as `W(ε) > W(0)`; the case-page and paper keys say only "positive energy". (d) The case-page sheet bullet should say clamped edge and zero temperature. (e) F03's SMG row says `σ = R(Cε)Rᵀ` keeps `R`; write `R(C:E)Rᵀ`.

**S9. WORDING, short answer.** "with a resistance to every kind of small deformation that is not zero" can be read two ways. Suggested: "and resists every kind of small deformation already at first order".

### Verdicts after the second round

All rows of the revised table are accepted. The FGR rows of H and I are accepted only with the definition of S1. No count or formula was found wrong. The weakest step is still the definition of stress behind those two rows.
