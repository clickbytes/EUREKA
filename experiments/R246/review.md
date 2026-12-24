# R246 independent review

2026-12-24 · [Plan](PLAN.md) · [Case FR26](../../reconstruction/FR26.md) · [checks](review_independent.py). The five targets were derived from the plan before the notes were opened. The coordinator's brief named the points to attack, so those points are not blind. Replay: `.venv/bin/python experiments/R246/review_independent.py`.

**Result.** The outcome CONDITIONAL stands. The algebra of F01–F05 is correct where I rederived it, including the converse direction of F04. Four statements are wrong (E1–E4). Two verdicts in the case table do not hold as written: "stationary thermal state REDUNDANT" and "Einstein's equations REDUNDANT".

## Own derivation (before reading the notes)

- **T1.** Static `g_tt=−f`, `g_rr=1/f`, simple zero: `ds_E²≃dρ²+ρ²(f'/2)²dτ²`, smooth iff `τ` has period `4π/f'`. A thermal state of period `ħ/T` fits only at `T=ħf'/4π`. The state premise is stationary and Hadamard on both horizon sheets. Boulware drops regularity. Unruh is stationary but regular on one sheet. Excitations are regular and not stationary. In 2D, `⟨T_uu⟩=t_u+(2ff''−f'²)/192π` fixes `t_u=t_v=f'(r_h)²/192π`.
- **T2.** `f=1−2GM/r` gives `dS=8πGM dM/ħ`, `S=A/4Għ+S₀`. A first law on one hole cannot fix `S₀`. A 4D Gauss–Bonnet term adds `4πα/G` (Wald; also from `∫GB=32π²χ` with `χ=2`) and no field equation changes. A second law across formation or mergers would restrict `S₀`, because the number of horizons changes. The `1/G` enters through `r_h=2GM`.
- **T3.** 5D Gauss–Bonnet: `S=(A/4G)(1+12α/r²)`. In 4D an area law can survive in non-Einstein theories on solutions that also solve Einstein's equations.
- **T4.** `T δS=δQ` on shear-free patches gives `R_ab k^a k^b=8πG T_ab k^a k^b`, then `G+Λg=8πGT` by conservation. It restates the field equation, given temperature and heat.
- **T5.** Nothing counts states. A merger observation tests `ΔA≥0`. For `S=h(A)` it tests `h(A_f)≥h(A_1)+h(A_2)`.

## ERROR

**E1. "Any increasing function of A would pass" is false** (FR26 §5; F05 "the same statement"). A merger has two horizons before and one after. The second law compares `S(A_f)` with `S(A_1)+S(A_2)`, not with `S(A_1+A_2)`. With the central values of GW250114 (33.6, 32.2 → 62.7 solar masses, final spin 0.68, initial spins set to 0) the total area grows, but `√A_f < √A_1+√A_2`. So an increasing `S∝√A` would fall. For `S∝A^p` the sign flips between `p=0.60` and `p=0.62` (check 5; central values only, no error propagation). Any superadditive `h` passes. The sentence must go. With the second law and negligible radiation entropy, the observation does constrain the form a little. It still fixes neither proportionality nor `1/4`.

**E2. "The same theory has further static black holes (Lü et al.)" is false** (F03). The paper's action is `R−αC²+βR²`. It proves that static black holes have `R=0`, so the `R²` term "makes no contribution", and the non-Schwarzschild branch needs the Weyl term `α≠0` (text opened, pages 1–2 of arXiv:1502.01028). For `R+αR²` alone the same argument with `R=0` leaves `R_μν=0`. Replace the sentence. The correct statement is stronger for the author: within that paper's assumptions the static asymptotically flat black holes of `R+αR²` are Schwarzschild.

**E3. "Einstein's equations, for S∝A: REDUNDANT" is not shown.** The premise in F02 is FEQ: "the metric solves the vacuum Einstein equation". In both witnesses (`R+αR²` Schwarzschild; Brans–Dicke with constant `φ`) the metric does solve it. The premise is not removed. `f'(R)=1+2αR` equals 1 only because `R=0`; the factor does not even change. What is shown: the Einstein **action** is not necessary for the area law on these solutions. A redundancy proof would need the area law for a horizon that does not solve Einstein's equations, or a proof from the other premises, which F03 itself refutes. Verdict: UNRESOLVED, or rename the premise to "the action is Einstein–Hilbert" and limit it to these solutions. The same applies to RUN-001 and to F03's verdict table.

**E4. The short answer is false as written.** "A static horizon together with a quantum field state that is regular on it fixes the temperature." The Unruh state is regular on the future horizon and has no single temperature (F01 says so). Regular excitations of a thermal state have none either. With two horizons of unequal surface gravity no such equilibrium exists. Needed: a **stationary** state, regular on **both** the past and future horizon, and the existence of such a state.

## GAP

**G1. "Stationary thermal state REDUNDANT" may not be a verdict as written.**
- Stationarity is not removed. It is a hypothesis of the theorem. A wave packet added to the thermal state keeps the metric, the clock, the quantum field and regularity, and is not thermal. At most "thermal" is redundant, given "stationary".
- The attribution is off. Sanders (abstract and introduction opened) proves **existence** of a pure quasi-free invariant Hadamard state that is double-KMS, under conditions such as positive mass, with a wedge reflection. **Uniqueness**, which is what "an invariant Hadamard state restricts to the KMS state" needs, is Kay and Wald's. There it holds on a subalgebra of the free field, and the thermal restriction on a smaller one.
- The 2D argument fixes only the mean stress. It does not determine the state.
- So: write "thermal form REDUNDANT for the observables covered by the Kay–Wald theorem (imported, hypotheses not checked here); stationarity NEEDED". Otherwise the row is UNRESOLVED. An imported theorem seen as an abstract is not this run's proof.

**G2. The FEQ countermodel does not keep the other premises.** 5D Gauss–Bonnet changes `D` and the sphere in HKS. A 4D witness exists: the static solution of the regularized 4D Gauss–Bonnet scalar–tensor theory, `f=1+(r²/2α)(1−√(1+8αM/r³))` ([Lü and Pang](https://arxiv.org/abs/2003.11552), abstract; theory and metric imported, the formula from memory of that literature). It keeps `D=4`, `f→1`, a simple zero for `r_h²>α`, `dE=T dS` with `E=M`, and gives `S=πr_h²+4πα ln r_h` (check 2). The verdict NEEDED then stands. The Weyl-squared black holes of Lü et al. are a second, numerical, witness.

**G3. S₀.** "Nothing can fix S₀" holds for the listed premises on one hole. F05 counts the generalized second law as part of HEN. Across a merger `ΔS=ΔA/4−S₀` (check 4), and across formation from matter `S₀` enters once. So a second law over changes of topology bounds `S₀`. A merger of a small hole with a large one pushes toward `S₀≤0`, within the semiclassical range. It also bears on the Gauss–Bonnet coefficient (I recall Sarkar and Wall on merger violations; source not opened). State that this is not used, or add it to "Open".

**G4. "S=A/4G+S₀ for every Λ" (F03, FR26).** For `Λ>0` there are two horizons with unequal surface gravity, and F01 shows that its state does not exist. The clock premise `f→1` also fails. The computation is right with a per-horizon temperature as an extra premise, and needs `1−Λr_h²>0`. Restrict to `Λ≤0` or say so.

**G5. EQS witness.** A sheared patch is not an approximate Killing horizon. UNR and HFL are kept only formally (the formula `χ=−κλk` with no local boost symmetry behind it). Jacobson imposes zero shear as part of equilibrium. Say this in the row.

**G6. The variable-density witness is Einstein in vacuum.** With `V=μ(F−1)²` it is Palatini `R+R²/4μ` (check 6): in vacuum `F=1` and `Λ=0`. It differs from Einstein only inside matter, so it does not change any black hole of this run. The verdict stands. "Brans–Dicke instead of Einstein" should say this. The `ω=−3/2` scalar has no own dynamics, as the trace identity shows.

## WORDING

- **W1.** FR26 short answer: two long sentences, "Planck units", "Λ" and "Unruh temperature" unexplained, "up to a constant, but only with the field equations" hard to parse. Suggestion: "For a black hole that neither moves nor changes, a quantum field that is calm on both sides of the horizon has one temperature, and energy bookkeeping then gives an entropy equal to a quarter of the horizon area in Planck units, up to an unfixed constant, provided gravity obeys Einstein's equation. Assuming the area rule for every small local horizon gives Einstein's equation back, so neither explains the other, and nothing here counts microscopic states."
- **W2.** F04, "with any potential": for `V∝F²` (D=4) the trace condition is identically zero, `F` is free and matter must be traceless. The sentence on consistency covers `V=μ(F−1)²` only.
- **W3.** "Not necessary … `R+αR²`" in RUN-001: see E3.
- **W4.** MET witness: two species at two temperatures do not satisfy THS with one `T`. It shows "no common temperature", which is the claim; say so.
- **W5.** "NEEDED for the meaning" (HEN) is not one of the three verdicts. TNF is a choice of unit of time. "T (value)" is derived, not a premise.
- **W6.** HKS assumes `g_tt g_rr=−c²`. In general `κ=½c²√(f'h')`.
- **W7.** F05: "The horizon area is not reversal even" sits badly with "a count would be FR11's cell size". The event horizon is not a function of the state at one time; say that.
- **W8.** F05: the Boltzmann form needs `4πGε²≪1`, that is `ε` far below the Planck mass, not only `ε≪M`.
- **W9.** `sources.md` lists Jacobson–Kang–Myers; no note cites it.

## Verdicts, row by row of the case table

| premise | author | review |
|---|---|---|
| state regular on the horizon | NEEDED | agree; "both sheets" |
| stationary thermal state | REDUNDANT | disagree (G1): stationarity NEEDED; thermal form only by imported theorem |
| all fields on one metric | NEEDED | agree, for a common temperature |
| quantum field | NEEDED | agree, for `T≠0` |
| clock normalized far away | NEEDED | agree; a convention |
| simple zero | UNRESOLVED | agree |
| temperature value | NEEDED | agree; derived quantity |
| Einstein's vacuum equation (entropy) | NEEDED | agree with verdict; replace witness (G2) |
| energy with orbital G | UNRESOLVED | agree |
| orbital G is the laboratory G | NEEDED | agree; Brans–Dicke row rechecked |
| dE=T dS is the horizon's entropy | NEEDED for meaning | a definition; not a countermodel verdict (W5) |
| S=0 without horizon | NEEDED | agree, relative to the listed premises (G3) |
| Einstein for `S∝A` | REDUNDANT | disagree (E3): UNRESOLVED |
| D=4 given FR09 | NEEDED | agree; 5D Wald entropy matches the first law (check 3) |
| constant η | NEEDED (stationary reading) | agree |
| vanishing expansion (constant η) | REDUNDANT | agree; proof complete |
| shear-free patch | NEEDED | agree with caveat G5 |
| Unruh factor; matter heat | NEEDED | agree |
| conservation; all directions; no production | NEEDED | agree |
| counting premise | UNRESOLVED | agree |

On the imported masses: for 5D Gauss–Bonnet and dilaton gravity the Wald entropy does not use the mass and agrees with `dM/T`, so those uses of the first law are consistent. `R+αR²` at `R=0` and Brans–Dicke at constant `φ` agree likewise. The reverse-route equivalence is correct as boxed in F04 (with `η>0`); the short answer omits shear-free patches, matter heat and no production.

**Weakest step:** the two REDUNDANT verdicts (E3, G1).

## Second round

2026-12-24. Read: the revised notes, the case page, [P135](../../papers/P135/paper.tex) with its registry and final page, and arXiv:2003.11552 (pages with the action, the reduced equations, the solution and the entropy). `check.py` passes. Checks 7 and 8 were added to [review_independent.py](review_independent.py).

**Result.** CONDITIONAL stands. The first-round errors are corrected. One verdict pattern is still wrong, and part of it came from my first-round advice. The short answer makes one claim that nothing supports.

### The points asked

1. **4D witness.** Action, reduced equations (18), (19), metric (20) with the minus branch and entropy (23) match the source. `M=(r_h²+α)/2r_h`, `T=(r_h²−α)/4πr_h(r_h²+2α)` and `dM=T dS` are correct. The source notes `dM=T dS` with the scalar's integration constant held fixed. The stated defect is understated: for `λ=0`, `(rφ'−1)²=1/f` also has **no real static scalar where `f<0`**, and `φ∼√(r−r_h)` is not differentiable on either horizon sheet. The verdict NEEDED still holds, because no listed premise asks other fields to be regular and the first law uses only the exterior. The defect can be removed: the same source has members with `λ≠0`. For `λ=−1/ℓ²<0`, `φ=log(r cosh ψ/ℓ)`, `ψ'=1/(r√f)`, solves (19) for the same metric and is smooth at the horizon (check 7). (18) does not contain `λ`, and the extra Wald term is a constant at the horizon, so `S` is unchanged. The price: `φ` grows like `2 log r`, and that theory has no constant-scalar flat vacuum.
2. **`S₀=−1`.** Signs are right. Merger: `ΔS=ΔA/4−S₀+S_rad=ΔA/4+1+S_rad>0`. Formation: `A/4−1+S_out≥S_matter`, true for large holes formed from ordinary matter (check 8). It fails only near the Planck size, outside the domain. NEEDED stands. Positive `S₀` of order one would also pass inside the semiclassical domain; the note does not claim otherwise.
3. **Temperature premises.** THM "UNRESOLVED" is right, and the Kay–Wald and Sanders roles are now correct. "Both sheets" is right. The stationarity row is not (E5).
4. **Area-law and reverse rows.** The action row (UNRESOLVED, with "not necessary" examples) follows the rule. `Λ≤0` is right. The boxed equivalence is correct for `D≥3`, with shear automatic in `D=3`. The shear row for `D≥4` discloses that temperature and heat are used formally; accepted.
5. **Gravitational waves.** Correct. An increasing superadditive `h` gives `h(A_f)≥h(A₁+A₂)≥h(A₁)+h(A₂)`. The `√A` statement holds at the central values. It assumes that the same `S(A)` applies to spinning holes while areas come from general relativity (W13).
6. **Case page and paper.** See E5, E6 and the items below.

### First-round findings

| finding | status |
|---|---|
| E1, E2, E3 | resolved |
| E4 | resolved; the new wording has its own items (E6, G7) |
| G1 | thermal form resolved; the stationarity part is wrong, see E5 |
| G2 | resolved; strengthen with G8 |
| G3, G4, G5, G6 | resolved |
| W1 | partly: plain words, but see E6, G7, W10 |
| W2–W9 | resolved |

### Remaining

**E5. "Stationary state: NEEDED" breaks the rule** (F01 table, FR26 §2, P135 table "model keeping the others"). A thermal (KMS) state is stationary (standard). So no model keeps THM and drops STT: the wave packet drops **both**, as F01 itself says ("has no temperature"). Within the listed premises STT is contained in THM. My first-round G1 ("stationarity NEEDED", same witness) was wrong on this. Fix: "stationarity: part of the thermal premise; regularity alone does not give it (wave packet). Whether stationary and regular gives thermal is UNRESOLVED." The same applies to "Unruh" as a witness for regularity: it is not thermal. Keep Boulware as the witness and Unruh as a remark that one sheet does not suffice for a stationary state.

**E6. "The smallest area that gravity and quantum theory define"** (FR26 short answer). Nothing here, and no established result, says the Planck area is a smallest area. Write "the Planck area, the area built from Newton's constant, Planck's constant and the speed of light".

**G7. The short answer does not state the temperature result and leaves out premises.** "A field that is warm in the thermal sense … has one temperature" is close to assuming the conclusion. The content is that the horizon's shape **fixes the value**. "Neither moves nor changes" should say "does not spin". The quarter also needs all fields to share one spacetime geometry and one Newton constant. Suggestion: "Around a black hole that does not spin or change, a quantum field in calm thermal balance, well behaved on both sides of the horizon, can have only one temperature, set by the pull of gravity at the horizon; with Einstein's equation, one Newton constant for the hole and for ordinary bodies, and ordinary energy bookkeeping, the hole's entropy is then a quarter of its horizon area in Planck units, up to a constant that is not fixed. Run backwards, an entropy proportional to area on every small unsheared horizon patch (with its temperature and the flow of energy) gives Einstein's equation back, so neither explains the other, and nothing here counts the states behind the entropy."

**G8. Optional strengthening.** Add the `λ<0` scalar of point 1, or at least say that the `λ=0` scalar does not exist inside the horizon (F03, P135 F03, RUN-001 G2 row).

**W10.** FR26 "assuming that area rule": backwards the constant is free (`G=1/4ħη`), so say "an entropy proportional to area", not the quarter.

**W11.** "Other gravity theories give other functions" (FR26, P135 abstract): say "some"; `R+αR²` gives the same.

**W12.** RUN-001 F03: "the area law can fail in … two dimensions". A 2D horizon has no area (F03 says so). Say "`S(M)` is arbitrary".

**W13.** FR26 §5 and P135 F05: add "if the same `S(A)` applies to spinning holes".

**Weakest step now:** the temperature premise rows (E5) and the unproved step from stationary and regular to thermal, which is correctly marked UNRESOLVED.
