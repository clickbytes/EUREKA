# R262 · Independent review (FR41, four-fifths law)

2026-12-24. F01–F04 were derived from [PLAN.md](PLAN.md) first; the author's files were read afterwards. Checks: [review_independent.py](review_independent.py) (no import of the author's code).

## Own derivation

Premises: incompressible momentum equation, linear viscosity, homogeneity, smooth fields. `u' = u(x+r)`, `δu = u' − u`, `J = ⟨δu |δu|²⟩`, `S₂ = ⟨|δu|²⟩`, `F(r) = ⟨f·u' + f'·u⟩`, `I = F(0)/2`, `ε = ν⟨|∇u|²⟩`.

**F01.** `∇·J = −4ε + 2νΔS₂ + 2⟨δf·δu⟩ − ∂_t S₂`. In a steady state `ε = I` and `∇·J = −2F + 2νΔS₂`. Without a steady state the leading term is the loss `ε`, not the input `I`.

**F02.** Write `B_{ij,k} = a n n n + b δ_ij n_k + c(δ_ik n_j + δ_jk n_i)`. A regular divergence-free trace gives `a + d b + 2c = 0`; the rest gives `c = −(r b' + (d−1) b)/2`. Then `S = −6(d−1) b` and `J_L = (r S' + (d+1) S)/3`. With `J_L = −4Ir/d`: `S = −12 I r/(d(d+2))`. Plane with friction: `+3/2 ε_α r` above the force scale and `+η r³/8` below it.

**Angle average.** Contract `B_{ij,k}` with `n_i n_j` and apply Gauss on a sphere. The same relation `J̄_L = (r S̄' + (d+1) S̄)/3` holds for the sphere averages with **no rotation symmetry**. Hence `S̄ = −12 I r/(d(d+2))` without isotropy. The script checks this exactly on anisotropic fields in d = 2, 3, order by order up to `r⁵`, and checks that it fails direction by direction.

**F03.** Order: `t → ∞`, `ν → 0` at fixed `r`, `r → 0`. The viscous term needs `ν⟨|u|²⟩ → 0` with bounded `ε`. A finite loss is not proved and is not needed for the identity.

**F04.** The balance is one relation at third order. It does not fix `S₂`. A scaling premise gives exponent 2/3.

The author's coefficients, signs and the factor 3 for Burgers agree with these.

## Findings

1. **ERROR. The angle-averaged 4/5 law needs no isotropy, and the case page does not say so.** The page says "with no preferred direction, the number is 4/5", marks SIS NEEDED for "4/5 law", and lists only the flux `⟨δu_L|δu|²⟩` as free of isotropy. The longitudinal law `S̄ = −(4/5) I r` is also free of it (derivation above). The paper cited in [sources.md](sources.md), [Bedrossian et al.](https://arxiv.org/abs/1803.09695), states exactly this: Theorem 1.3, eq. (1.7), and the abstract ("spherically averaged 4/5 law"; "approximate isotropy" only for the traditional version). F02 even notes that model A averages to −4/5. Fix: add a row "angle-averaged 4/5 law | SIS | REDUNDANT", restate the SIS row as "4/5 law in each fixed direction", and change the short answer.

2. **ERROR. The law is written with the input `I`, but the steady-state verdicts are about the loss.** C3 is unforced, so `I = 0` and `S = 0` **satisfies** the displayed formula. C3 refutes only `S = −(4/5) ε r`. Likewise "a window average obeys the law with the average loss" is false with `I`. Counterexample to the displayed formula: the C1 shear with fixed `k`, started from rest and read at time `t`. The mode variance is `I(1 − e^{−2νk²t})/(νk²) → 2It`. So WAD, a fixed force scale and uniformly small increments all hold, `I > 0`, `S = 0`, and the loss tends to 0. It drops only STS. Consequences: the sentence "The flow must be steady, or its small-scale differences must vanish uniformly" is false for the formula below it. Fix: say that the number multiplies the energy loss, equal to the input in a steady state; use the forced transient for the `I` form and C3 for the `ε` form.

3. **ERROR (F03).** "Small viscosity before long time ... No finite input appears." A white force has `I = Q(0)/2` at every `ν` and `t`. What vanishes is the loss (the model of finding 2). Write "no finite loss".

4. **GAP. The advective premise can be decided.** Take `∂_t u + c (u·∇)u = −∇p + νΔu + f` with `c ≠ 1`, for example `c = 2`. If `v` is a model of the law (model A, rotation averaged), then `u = v/c` solves this with force `f_v/c`. It keeps INC, SHM, SIS, STS, SMF, FSC, WAD and d = 3, with `I_u = I_v/c²` and `S_u = S_v/c³ = −(4/5) I_u r/c`. So the unit coefficient of the advective term is NEEDED for the number. For `c = 0` the balance is `2νΔC = −2P`, and WAD with FSC forces `I → 0`, so no model with nonzero input exists. The row "UNRESOLVED (no countermodel keeps WAD)" can become NEEDED. It inherits the condition of finding 5.

5. **GAP (wording of the premise). Model A is admissible, but only for a force that depends on `ν` and is not white in time.** The dependence on the solution is harmless. Let `v` be the 2D flow at `ν₀`. The force "noise + (ν₀−μ)Δv" is a random process built from the noise alone. Given that process, the 2D equation with viscosity `μ` has `v` as its solution. So it is a prescribed random force, smooth and convergent as `μ → 0`, and it meets FSC as F01 defines it (a uniform condition on `P`). The page never says that FSC allows this. F01 and F03 lean on white-in-time forces, and a reader will assume one fixed force. Under the premise "one white force independent of viscosity", the SIS, DIM, SSF and advection verdicts would be UNRESOLVED. Fix: state in FSC that the force may depend on `ν` and need not be white, and say in F02 that model A uses such a force.

6. **GAP (F02, model A).** The hypotheses on the source are missing: `b` smooth with zero mean, its noise independent of the velocity noise. The velocity noise must satisfy Assumption 1 of [Bedrossian, Blumenthal, Punshon-Smith](https://arxiv.org/abs/1911.11014) (all modes forced, with a power-law decay), which gives finite, not infinite, smoothness. Theorem 1.3, Proposition 1.2 and (1.7) otherwise say what the note says, including the range `N ≤ μ^{-1/2}`.

7. **GAP. The conditions of the SMF row are not on the page.** The imported theorem needs a periodic box, a fixed white force, stationary martingale solutions with the energy inequality, and WAD. Its conclusion is the **angle-averaged** law. The directional law for rough solutions also needs isotropy at small scales, which a periodic box has only approximately. Existence of solutions with WAD is open (Remark 1.6).

8. **WORDING. ZRL.** "finite nonzero energy loss ... REDUNDANT": only "nonzero" is removable. A bounded input is used in the viscous bound and sits inside FSC.

9. **WORDING. The window-average proof** integrates the balance "without force". The row does not say this. With a force obeying FSC the extra term is `4(I − P) → 0`, so the proof extends; add that line.

10. **ERROR (small).** "The two countermodels for INC and for the 5/3 spectrum, and the one for SIS, rest on imported theorems ... The others are elementary." DIM also rests on model A.

11. **GAP (experiment).** The limit is stated correctly: [Moisy et al.](https://arxiv.org/abs/chao-dyn/9812002) fit both `ε` and `L_f` from the tested equation. "It separates this balance from a flow without it" is too strong: the one-mode flow C1 obeys the same balance with zero third moment. What the data exclude is a vanishing third moment in the range where the viscous term is small. Also, it is the **maximum** of `−S₃/εr`, not a plateau, that is within 3 % of 4/5 above `R_λ ≈ 600`. ±3 % "up to three decades" is in the abstract.

12. **WORDING (experiment).** One opened source does estimate the loss without the third moment: [Ni, Kramel, Ouellette, Voth, arXiv 1411.6072](https://arxiv.org/abs/1411.6072), Appendix B, compares the 4/5-law estimate with tracer-measured velocity gradients. The 4/5 peak is narrow, the gradient value is "slightly smaller" (coarse graining), and no uncertainty on the ratio is given. It is not a better test, so the page's conclusion stands. (Only the header, part of section 4 and Appendix B were read.) No opened source gave a quantitative independent test. A search result mentions a torque-instrumented helium flow; it was not opened.

13. **WORDING (case page).** The short answer omits the advective term, homogeneity and the momentum equation, and says "needs" for STS although it is one of two options. "The law along a line" is unclear without F01; say "in one fixed direction". "Planar Burgers flow" can be read as the plane d = 2; say "plane-wave Burgers flow". "The plane: no forward energy flux survives" needs "in a steady state". The keys MIR and DIM exist in `premises.json`; MIR there means "The flux law is unchanged by mirroring", a different statement, so it should get a new key.

## Points pressed that held

- Model B: it drops only incompressibility. With `p = 0` the momentum equation holds; energy is still conserved by advection because the flow is one-dimensional; homogeneity, rotation and mirror symmetry, white force, STS, WAD and d = 3 hold. Factor 3 is exact.
- `−(4/d) I r`, `−12 I r/(d(d+2))`, `+3/2`, `+1/8`, the force correction `1 − η r²/(14 I)`: correct, with the stated domains. The proof that the forward flux vanishes in the plane is correct.
- C1 drops only WAD. C2 drops only FSC. C3 drops only STS for the law in `ε` (finding 2).
- Homogeneity by a random shift on a periodic box: complete.
- The counterexample to 5/3 is valid under finding 5.

## Verdicts on the premise rows

| result · premise | author | review |
|---|---|---|
| 4/5 · INC | NEEDED | agree, also for the angle average |
| 4/5 · SIS | NEEDED | agree **for a fixed direction only** (1, 5) |
| 4/5 · DIM | NEEDED for the number | agree (5) |
| 4/5 · MIR | REDUNDANT | agree |
| angle-averaged flux · SIS | REDUNDANT | agree; add the longitudinal law (1) |
| box average · SHM | REDUNDANT | agree |
| one point · SHM | UNRESOLVED | agree |
| 4/5 · LDS | REDUNDANT, as a distribution | agree |
| 4/5 · advective term | UNRESOLVED | **disagree: NEEDED** (4, 5) |
| 4/5 · STS | NEEDED | agree; C3 proves it only for the `ε` form (2) |
| window average · STS | REDUNDANT given UCP | agree **for the `ε` form only**; false with `I` (2, 9) |
| 4/5 · FSC | NEEDED | agree |
| 4/5 · WAD | NEEDED | agree |
| 4/5 · ZRL | REDUNDANT | agree for "nonzero" (8) |
| 4/5 white force · SMF | REDUNDANT | agree for the angle average, with conditions (7) |
| 5/3 · SSF | NEEDED | agree (5) |

**Verdict.** The algebra is sound. The case page should not be closed as written: findings 1 and 2 change what the headline says. Run outcome CONDITIONAL is appropriate.

**Weakest step.** The statement of the law itself: which average over directions, and whether the number multiplies the input or the loss.

Replay: `.venv/bin/python experiments/R262/review_independent.py`.

## Second round (2026-12-24)

Read: the revised F01–F05, RUN-001.md, sources.md, [FR41](../../reconstruction/FR41.md), and [P151](../../papers/P151/paper.pdf) (`paper.tex`, registry, README, final-equations page, page 7 of the PDF). The first round above is unchanged. `check.py` passes. [review_independent.py](review_independent.py) now also checks each step of the new sphere proof on anisotropic fields in d = 2, 3: `t·n` averages to zero, `ḡ = (R ā' + (d+1) ā)/2`, `S̄ = 6ā`, `D̄_L = 4ḡ`.

### The six questions

1. **Two laws.** Correct. The proof of law A in F02 is complete: the exchange of points gives `S = 3(a(r) + a(−r))` and `D_L = 2(g(r) + g(−r))` plus the two `t` terms, the flux of `t` vanishes, and Gauss gives the `ḡ` relation with no symmetry premise. Law F adds rotations only where it must.
2. **Loss or input.** Correct. The displayed laws use `ε`. The rows "STS, law with ε" (C3), "window, given UCP" (proof, with the force term) and "law with I, even given UCP" (C4) are each what their model or proof shows. The model from rest keeps WAD and FSC, has `I > 0`, `S = 0` and loss → 0.
3. **Advective term.** NEEDED is justified. `u = v/c` solves the equation with the same viscosity, `I_u = ε_u = I_v/c²` and `S_u = −(4/5)(ε_u/c) r`. The `c = 0` statement is right as a distributional limit combined with FSC. The verdict is starred.
4. **Force premise.** FSC now states what it allows. The four starred verdicts (ADV, DIM, SIS for law F, SSF) are exactly those that rest on model A. No other verdict uses it. C2 uses a viscosity-dependent force on purpose, to break FSC.
5. **Experiment.** Correct and within the evidence. `R_λ = 140` for Ni et al. was checked in the source.
6. **Case page and paper.** No claim of novelty or confirmation. Two omissions remain (R1, R2 below). The case page's short answer names every NEEDED premise: advective coefficient, incompressibility, three dimensions, steady state, force scale, WAD, isotropy for a fixed direction, scale invariance for 5/3. It is readable without the project. Homogeneity is not NEEDED, so its absence is not an omission of that kind.

### First-round findings

| finding | state |
|---|---|
| 1 angle average | resolved |
| 2 loss or input | resolved |
| 3 "no finite input" | resolved |
| 4 advective term | resolved |
| 5 force premise | resolved in the notes, table and paper; short answer of the case page lacks the caveat (R2) |
| 6 model A hypotheses | resolved |
| 7 SMF conditions | resolved |
| 8 ZRL | resolved |
| 9 window proof | resolved; see R4 |
| 10 DIM | resolved |
| 11 experiment | resolved |
| 12 gradient source | resolved |
| 13 wording | resolved, except a stale line in sources.md (R7) |

### Remaining items

No ERROR remains.

- **R1. GAP.** The paper's abstract and [the P151 README](../../papers/P151/README.md) list the needed premises without the steady state (or its window substitute). Add it.
- **R2. GAP.** The short answer of FR41 states "coefficient one", "three dimensions", isotropy and "5/3 does not follow" without condition. These four rest on imported theorems and a force that depends on viscosity; under one white force they are unresolved. One sentence is enough.
- **R3. WORDING.** "Uniformly small velocity differences at small separations can replace this" holds only for an average over a time window. Say so in the short answer.
- **R4. WORDING.** The window result also needs a bounded average loss. In a steady state that is part of FSC; in a window it is not. F03 and the paper's "What can replace the steady state" should state it.
- **R5. WORDING.** In `registry.json`, F02 has parent A04 (rotations) for both of its laws. The graph then says that law A needs isotropy. Split the entry, or note that A04 applies to the fixed-direction law only.
- **R6. WORDING.** The plane laws `+3/2` and `+1/8` are written for one direction and need rotation symmetry (or a bar); the paragraph and the final-equations box do not say so. The final-equations table is headed `d = 3` but has a four-dimensional row. That page stands alone and does not mark the models with a viscosity-dependent force. The paper's table footnote does not say that the INC model also rests on an imported theorem.
- **R7. WORDING.** `sources.md` still says "MIR and DIM reused"; the mirror key is now MRS. F03 (roughness) and F04 write `I` where the steady loss `ε` is meant; harmless there, but the paper uses `ε`.

**Verdict.** All premise rows are now supported as stated, with the stars read as conditions. Run outcome CONDITIONAL stands. The weakest step is the dependence of four verdicts on a viscosity-dependent force (model A).
