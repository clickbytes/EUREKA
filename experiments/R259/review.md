# R259 independent review · FR38

2026-12-24. The reviewer derived F01–F04 from [PLAN.md](PLAN.md) before opening the notes. Checks: [review_independent.py](review_independent.py) (imports no author code, reads no files). The author's checks were replayed and pass.

## 1. Own derivation

**F01.** Take a stationary reference state, a reversal θ that keeps it, and variables with aθ = εa. Then C_ij(t) = ε_iε_j C_ji(t). If the mean displacement obeys a closed law dδα/dt = −Mδα on a time window, then C(t) = e^{−Mt}G. With X = −kG⁻¹δα, the matrix L = MG/k obeys L = εLᵀε. The closed law is what makes L the coefficient in J(t) = LX(t). It cannot hold exactly down to t = 0 in smooth reversible dynamics, where Ċ_ii(0) = 0, so it belongs to a window.

For a force in H no temperature is needed. With θ antiunitary, θHθ⁻¹ = H and ρ stationary and θ-invariant, i⟨[A_i(t), A_j]⟩ = ε_iε_j i⟨[A_j(t), A_i]⟩. A temperature difference is not a term in H. Calling X_U = Δ(1/T) needs G to be the thermal fluctuation matrix of the state.

**F02.** New variables α′ = Pα give J′ = PJ, X′ = P^{−T}X and L′ = PLPᵀ. A scalar factor on top also keeps symmetry and changes J·X. P must not mix parities if the ± form is to survive. Keeping only J·X allows J′ = J + WX with W antisymmetric. With J_q = J_U − μJ_N and the thermal forces, Π = T𝒮.

**F03.** L_ij(B) = ε_iε_j L_ji(−B). Two elastic terminals: unitarity gives T₁₂ = T₂₁, and reversal then makes it even in B. Three terminals: a chiral permutation S is asymmetric at fixed B.

**F04.** A finite permutation is always reversed by some involution that keeps each cycle. So "a reversing map exists" and "the state is unchanged" are automatic there. The content is that the same map keeps the variables. The three reversal premises are one joint premise: there is a θ that reverses the motion, keeps the reference state and maps the span of the variables to itself. A parity basis then exists, since θ is an involution. A small number of particles suffices for the symmetry of response functions. It does not by itself give a constant coefficient.

The notes agree with this on the correlation identity, the mechanical identity, the Kubo–Mori form, the Drude, Hall–Nernst and scattering formulas, the Π = T𝒮 algebra and tight coupling. They differ in the points below.

## 2. Findings

1. **ERROR (case page, F01, F04 "size, mixing, Markov").** L(t) relates the flux at time t to the force of the *start*, t = 0. The page writes "J = LX" and never says this. A reader takes J and X at the same time. For that matrix the claim is false under the same premises. Exact witness: a symmetric four-state chain (detailed balance), variables δ₀, δ₁, all F01 premises. The matrix J(n) per X(n) is symmetric at n = 0 and not at n = 1 or 2. So "Markov property, separated time scales: REDUNDANT for the equality at each t" holds only for the propagator rate. For the constitutive coefficient a closed law (or X(t) ≈ X(0) on a plateau) is needed. State L_ij(t): J(t) = L(t)X(0) on the page, or add the closure premise.

2. **ERROR (F04, LRS row).** The countermodel does not keep CJF as declared. F01 defines CJF with X = −kG⁻¹δα. With that force the N = 4 model is *exactly* linear at any displacement, J = (C(1) − C(0))G⁻¹δα, and the matrix is symmetric. Then ∂J/∂X is symmetric at e^{λ₁} = 3. The asymmetry appears only with X = −kλ, the derivative of the exact entropy. The note switches definition in the row ("X = −kλ exactly"). Repair: define S in CJF as the exact relative entropy, whose derivative is −kλ and reduces to −kG⁻¹δα at first order. Then the countermodel stands. As written the verdict is not shown.

3. **ERROR (F05, page section 5).** The experiment is not a test of the boxed Onsager–Casimir rule. It compares the same type of coefficient, L_αβ(+B) with L_βα(−B) (current at α from heating β). Onsager relates this to the heat coefficient L^{10}_{βα}(−B), which was not measured. The equality tested needs reversal *and* elastic scattering (F03 fact 1). The opened paper says so: these symmetries are "beyond Onsagers relations" and can be broken by inelastic scattering. So "This tests reversal with field in the linear range" is incomplete. "A measured L_qN(B) ≠ L_Nq(−B) would contradict..." does not describe this experiment.

4. **GAP (F05, page section 5).** The Σ of the paper is a correlation of traces after subtracting each mean and dividing by each r.m.s. (its eqs. 7 and 8). It is blind to scale and offset, so it tests the shape of the field dependence, not equality of two coefficients. Say so. The quoted numbers (0.77, 0.78, 0.14, 0.96, 240 mK, ±50 mT, about 0.5 or more at low heating) match the source.

5. **GAP (reversal premises).** TRS, PAR and REQ are one existential premise, but the table gives three independent NEEDED rows.
   - TRS row: "PAR and the θ-part of REQ ask nothing" is not a valid check. With no θ they are undefined, not satisfied. Repair: take θ = identity. It keeps both variables and the uniform state, and only the reversal condition fails. Then the countermodel is clean.
   - PAR row: the biased ring satisfies *all* premises in another basis. Under x → −x, δ₀ − 1/3 is even and δ₁ − δ₂ is odd, they span the same space, and L = εLᵀε holds there. So what the model removes is that the chosen variables are the parity ones. The general statement is L = ΘL(·)ᵀΘᵀ, where aθ = Θa; the premise with content is invariance of the span.
   - REQ, even part: the author's model is, as the note admits, also a PAR failure under x → −x, and by the previous point only a basis failure. So it does not show the state part is needed. It is needed: N = 5, weights 3/4 and 1/4 on s = ±1, a = (δ₀, δ₁ + 2δ₂). No weight-keeping reversal preserves the span, and C is not symmetric.
   - "Reversal alone is empty for finite deterministic models" is right (checked for all permutations up to six states). It is false for stochastic chains, as the author's chain shows.

6. **GAP (thermal row).** REDUNDANT is proven for the equality with forces −kG⁻¹δα or with forces in H. It is not proven for the question of the run, which speaks of temperature and voltage. If the forces are taken from the thermal formulas while the fluctuations of the reference are not thermal, the pair is unequal (algebraic witness in the check). The example "two temperatures on uncoupled parts" is empty for cross effects: between uncoupled parts both cross coefficients are zero. F02 uses X_U = Δ(1/T), so Π = T𝒮 uses CSB (G equal to the thermal fluctuation matrix) although CSB is not listed there. Repair: keep REDUNDANT for "reciprocity of conjugate pairs", and say that CSB is needed to identify those pairs with ΔT and Δμ. Also note that CSB with θH = H already implies REQ (without broken symmetry), so REQ is "needed" only in the set without CSB.

7. **GAP (F02).** "Changes that keep the equality" gives congruences as sufficient. The plan asks which changes keep it. For J′ = RJ, X′ = QX to keep every symmetric L symmetric, R is a multiple of Q^{−T}; the multiple changes J·X. State this.

8. **WORDING (page section 4).** "Space symmetry makes each coefficient tensor symmetric" is too broad. F05 assumes all rotations and mirrors. A plane with a fourfold axis and no mirror allows an antisymmetric part. Say "full rotation and mirror symmetry".

9. **WORDING (page section 4, F05 item 3).** "From unitarity alone" omits elastic, non-interacting carriers and thermal reservoirs. Π = T𝒮 at one terminal follows from the energy weights and the zero-current sum rule; unitarity and reversal together give evenness in B.

10. **WORDING (case page, short answer).** It is one long sentence and starts "forces it", with no antecedent. "Steady situation", "kept" and "reference state" are not explained. The B to −B warning is good. Suggested opening: "Two cross effects are equal when the laws of motion can be run backwards, and the state and the chosen quantities are unchanged (up to sign) by that reversal. The rule links the flux of one quantity to the force belonging to the other, to first order." Then add the timing condition of finding 1.

11. **WORDING (F05 last paragraph).** The list "TRS, REQ, LES or CJF" omits PAR and LRS.

12. **WORDING (F03 Drude).** "R the rotation by ωt" has the opposite sense to the usual convention for q, B > 0; [F03.py](F03.py) uses the clockwise matrix, which is right. Say "by −ωt".

Checked and accepted: the two routes without reversal. Tight coupling needs J₂ = cJ₁ for all forces, conjugate pairs, linearity and a non-negative J·X for all forces; the proof is complete. With opposite parities it gives a symmetric matrix too, which then conflicts with a reversal unless the cross term vanishes. The three-terminal asymmetry is correct. The continuum remark and the Cooper–Halperin–Ruzin statement match the abstract.

## 3. Verdicts

| row | author | reviewer |
|---|---|---|
| TRS | NEEDED | NEEDED as part of the joint reversal premise; redo the check with θ = identity (5) |
| PAR | NEEDED | NEEDED for the ± form in the given variables only; a parity basis restores it (5) |
| REQ, stationary | NEEDED | agree |
| REQ, unchanged by θ | NEEDED | agree with the verdict, not with the witness (5) |
| LES | NEEDED at finite time; later UNRESOLVED | agree |
| CJF | NEEDED | agree |
| LRS | NEEDED | not shown as written; holds with the exact-entropy force (2) |
| FRC | NEEDED | agree |
| CSB thermal state | REDUNDANT | REDUNDANT for conjugate pairs; needed to name them ΔT, Δμ (6) |
| large system, ergodicity, Markov, time scales | REDUNDANT at each t | REDUNDANT for L(t) per initial force; not for J(t) = LX(t) (1) |
| SLL | REDUNDANT, gives no equality | agree |

**Weakest step.** The passage from the proven identity for Ċ(t) to "J = LX", that is to the coefficients a measurement calls Onsager coefficients (finding 1). The constant coefficient stays underived, as the run says.

**Outcome.** CONDITIONAL is right. Findings 1–3 should be corrected before E-214 is appended.

## Second round (2026-12-24)

Read after the corrections: F01–F05, RUN-001, sources.md, [FR38](../../reconstruction/FR38.md), P148 (tex, registry, README, final equations). The source of Panthi et al. was opened. New exact checks are items 12–17 of [review_independent.py](review_independent.py).

### What was checked

**Equal times.** The identity L − εLᵀε = D − εDᵀε with D = M(G − C(t₁))/k is correct. It is an identity, not only a bound. The fast-mode chain is right, and more: with eigenvalues 1, 1 − ε, 1 − 2ε, 0 the relative asymmetry is 1/2 for every ε. The statement about a law down to t = 0 is true, but the printed reason is not enough (N1).

**Joint reversal premise.** The three witnesses are correct for result A. Every weight-keeping reversal of the N = 5 model is a reflection on each sheet, and span invariance forces the two centres to agree. They do not all serve B or C (N2).

**Linearity.** S = −k∫ρ_λ ln(ρ_λ/ρ₀) has dS = −kλ·dα exactly. The countermodel now keeps CJF. Resolved.

**Thermal state.** The split (redundant for conjugate pairs, needed to name ΔT and Δμ) is right. The witness is realisable as a reversible linear Gaussian process, since MG is symmetric and positive.

**Experiment.** The numbers match Table I of the source: T = 320.64–340.65 K, deviations 0.02–0.47 %, 95 % half widths ±0.5 to ±3.1 K. The two coefficients are measured independently. 𝒮 comes from the open-circuit voltage. Π comes from the difference of heater power between short and open circuit, divided by the short-circuit current. No Kelvin relation enters: in linear response Π_meas/𝒮_meas = TL_qN/L_Nq, including the thermal contacts, although the contacts see a different heat flow in the two states. The Matthews text now matches its source.

**Key STA.** premises.json already uses STA for "the sources are static or slow". FR38 does not print the key. F01, RUN-001 and P148 use STA for a stationary reference (N6).

### First-round findings

| # | status |
|---|---|
| 1 timing of J = LX | resolved; remaining N3, N4 |
| 2 linearity | resolved |
| 3, 4 experiment | resolved |
| 5 joint premise | resolved for result A; remaining N2 |
| 6 thermal state | resolved; F02 names CSB |
| 7 changes of variables | resolved; the proof of R = cQ^{−T} is correct |
| 8 space symmetry | resolved |
| 9 two terminals | resolved |
| 10 short answer | partly; remaining N5 |
| 11 list of premises | resolved |
| 12 rotation sense | resolved |

### Remaining items

**N1. GAP (F01, P148 "Equal times").** "Ċ_ii(0) = 0, so the law cannot hold down to 0" does not follow. It gives only (MG)_ii = 0, and a variable can relax through its coupling: the damped oscillator has (MG)_xx = 0 and x decays. The claim is true for another reason. Stationarity gives Ċ(0) + Ċ(0)ᵀ = 0 for all pairs. A law from 0 then makes MG antisymmetric, so δαᵀG⁻¹δα is constant and nothing relaxes. Parity and reversibility are not needed. Use this two-line proof.

**N2. GAP (FR38 table, F04, P148 verdicts).** Rows marked "A, B, C" rest on witnesses built for A.
- B also keeps the closed law. The motion-clause chain has it (its two variables span all mean-zero functions). The state-clause (N = 5) and span-clause (ring of five) witnesses do not. The STA, LES and LRS models were not shown to have it, and the deterministic ones do not in general.
- C needs a force in an energy (FRC). No Markov chain or lattice map in the table has one. So "NEEDED for C" is not shown for any row except FRC.
- A witness for the state clause under C: H = 0, ρ = (1 + σ_y)/2, A = σ_x, σ_z. Then χ_xz = −χ_zx ≠ 0 with equal parities (check 15).
- Repair: write each verdict only for the results that have a witness, or mark the others UNRESOLVED.

**N3. GAP (P148 F02, FR38 table D).** B holds only up to D. So Π = T𝒮 "at equal times, using A03" holds only when C(t₁) = G, and approximately when C(t₁) ≈ G. In smooth dynamics with relaxation it is never exact. Say "up to the error D". State B = 0 for D in the case page table, and in the P148 "Equal times" section.

**N4. WORDING (CLO, SLO).** SLO speaks of "that law", so it has no meaning without CLO. The CLO countermodel cannot "keep" SLO unless t₁ = 0 is meant. Say so. X(t) is also undefined on the page: it is the same function X(α) taken at α(t).

**N5. GAP and WORDING (short answer).** It is much clearer. Remaining:
- It omits that the start differs from rest only through the chosen quantities. The table marks this NEEDED.
- It never says "equal". "Mirror each other" should read "are equal, or equal and opposite".
- "Cross effect" and "push" have no example. "The start" has no event: say that the system is displaced slightly and let go.
- It omits that the equal-time rule is approximate unless the law holds from the start.
- "Resting state ... unchanged, up to a sign" reads as if the state may change sign.

Suggested text: "A temperature difference drives particles, and a voltage drives heat. The two coefficients are equal (or equal and opposite, for quantities that change sign when motion is reversed) if the motion can be run backwards, the resting state looks the same when it is, and a small initial disturbance involves only the quantities studied. The rule links the flux at a later time to the push at the start. It applies to flux and push at the same moment only if the quantities also obey a simple relaxation law and change very little before it sets in." Then keep the two sentences on temperature and field.

**N6. ERROR, minor (key collision).** Rename STA (for example STN) in F01, RUN-001 and P148 before the key goes into premises.json.

**N7. WORDING (FR38 section 5, F05).** "Tests ... the premises of B together" says too much. Agreement is consistent with them; it does not test them one by one or at all if they are not necessary. The run also does not derive J = LX for a continuum thermopile held in a steady state. Say "tests Π = T𝒮; the run does not derive the law for this device". The heading "The separating experiment" fits neither experiment well.

**N8. WORDING.** F04 "a missing parity basis" should be "a basis without single signs". RUN-001 still says in its first part that the paper is not written and no review was made; the last section corrects this.

### Verdicts after the corrections

For result A every row is accepted, and so are the thermal rows, the redundancy rows and the second law. For B and C the NEEDED entries are shown only as listed in N2. CONDITIONAL remains right.

**Weakest step.** The verdict table for results B and C (N2). After that, the existence of a relaxation law for a real system, which the run marks UNRESOLVED.

## Third check (2026-12-24)

Scope: the rejection of the second-round witness, and the B and C witnesses in F04.md and F04.py. Checks 15 and 18–20 of [review_independent.py](review_independent.py).

**1. The rejection is right.** θ = σ_zK is an involution. It keeps ρ = (1+σ_y)/2, reverses H = 0, sends σ_x to −σ_x and keeps σ_z. So χ_xz = −χ_zx is the Casimir rule, and nothing fails. The second-round witness is withdrawn (N2, third bullet). I had taken the signs from complex conjugation, which does not keep ρ. The rest of N2 has been met: B and C now have their own models.

**2. The new witnesses.**

| result, removed | verdict of this check |
|---|---|
| B motion | sound: θ = identity keeps state and variables, the law is closed from n = 0, MG has unequal cross entries |
| B state | sound. The written reversal condition holds with the unequal weights, θ₀ keeps the span, and no weight-keeping reversal exists |
| B span | sound. Equal weights force a sheet swap, which leaves the span |
| B stationary | needs one repair (T1) |
| B start | sound. The law is closed for the replaced starts, which is the reading of CLO once LES is dropped; for the LES starts of this model it sets in only at n = 1 |
| B flux–force, linear order | sound. ∂J/∂X = MG at α, not symmetric away from the uniform point |
| C motion | sound. No reversal of H keeps the span, θ₀ keeps ρ, A, B and is the only source of signs, both +, and χ_AB ≠ χ_BA |
| C state | sound. An antiunitary keeping A and B exists (built in check 18); it does not keep ρ |
| C span | premises right, failure not fully shown (T2) |
| C stationary, linear order | sound |
| C read variable (FRC) | sound, as before |

**T1. GAP (F04, B table, stationary row).** F01 writes the reversal condition of a chain with ρ₀: P(x,y)ρ₀(x) = P(θy,θx)ρ₀(y). With θρ₀ = ρ₀, summing over x gives ρ₀P = ρ₀. So in this form stationarity follows from the joint premise, and the relaxing-reference chain breaks both. The model works only if reversal is taken with respect to another, invariant, measure (here the uniform one). Either say that, or use a deterministic model: the 3-cycle x → x+1, θx = −x, ρ₀ = (1/2,1/4,1/4), variables δ₀, δ₁. It reverses, keeps ρ₀ and the span, has an exact closed law from n = 0 and a flux at zero force (check 19). The NEEDED verdict stands. F01 should also say that for chains the stationarity premise is not independent in its written form.

**T2. GAP (F04, C table, span row).** With H = diag(0,2,3) the author's A, B give χ_AB = −χ_BA, also away from t = π/2. So χ_ij = ε_iε_jχ_ji holds with signs (+,−). No reversal supplies those signs, but "χ_AB ≠ χ_BA" does not show that the ± rule fails. The A-result span row excludes both signs; this row should too. Repair: keep H and ρ, take A = [[1,1,1],[1,−1,0],[1,0,0]], B = [[0,i,1],[−i,1,0],[1,0,−1]]. No reversal keeps the span, by the same argument, and at t = π/2 χ_AB = −1, χ_BA = −1/3 (check 18). The NEEDED verdict then stands.

No verdict changes. With T1 and T2 repaired, every NEEDED row of B and C has a sound witness.
