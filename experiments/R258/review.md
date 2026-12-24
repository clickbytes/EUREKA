# R258 review · FR37

2026-12-24. Separate worker. The derivation in part 1 was written after reading only PLAN.md, then compared with the notes. Checks: [review_independent.py](review_independent.py) (own code, no author imports).

## 1. Own derivation

**F01.** Linear, time-invariant response p = K*f. Cause before effect: K = 0 for τ < 0. Then χ(ω) = ∫₀^∞ K e^{iωτ} dτ. If ∫|K|e^{−στ} < ∞ for every σ > 0, χ is analytic in Im ω > 0. Integrability at σ = 0 is stronger and gives χ → 0 on the closed half plane (Riemann–Lebesgue). Growth e^{γτ} gives only Im ω > γ. A kernel that starts at τ = 0 with a finite jump or slope gives χ → ik₀/ω − k₁/ω². Passivity gives cause before effect: take f = f₀ + λf₁ with f₀ = 0 before T. Passivity up to every T forces ∫^T f₁ṗ₀ = 0 for every f₁, so p₀ is constant before T, and a quiet past makes it zero.

**F02.** Close χ(z)/(z − ω) over a large half circle. The relations with a constant c hold exactly when the arc average of χ tends to c (χ bounded and continuous up to the axis, regular at ω). A dc conductivity is a pole iσ/(ε₀(ω + i0)). It drops out of the relation for Re χ and adds σ/(ε₀ω) to the relation for Im χ. A δ(τ) part is a free constant. A δ″(τ) part gives −aω², also without absorption. Passivity makes ωχ Herglotz. Inertia gives the sum rule.

**F03.** For square integrable χ the relations say (1 − sgn τ)K = 0, so they imply cause before effect. They are blind to anything supported at ω = 0 if they are read only at ω ≠ 0. A front bound needs only large Im ω: with n² → ε_∞ > 0 there, the front moves at most at c/√ε_∞. Signals then stay below c if ε_∞ ≥ 1 and the medium does not itself carry influence faster than c. Locality is one way to secure that. It is not the only one.

**F04.** Time dependence: relations hold for each kernel slice or harmonic, but one probe sees a mixture shifted in frequency, with the probe spectrum as weight. Nonlinearity: the amplitude-dependent response need not be analytic. Gain: stable gain keeps the relations. Spatial dispersion: relations at fixed k hold for the response to the free drive (longitudinal: 1/ε), not necessarily for ε.

The notes agree with this on the structure of all four targets. The differences are listed below.

## 2. Findings

1. **ERROR (F04, "Time-dependent medium").** With K = Σ K_m(τ)e^{−imΩt}, the factor e^{−imΩt} shifts the spectrum to ω − mΩ. The output is P(ω) = Σ_m χ_m(ω − mΩ)F(ω − mΩ). The note has ω + mΩ in both displays (the ratio X and the approximation X ≈ Σ χ_m). Leshchenko et al., Eq. (1), also has the minus sign. The cos Ωt countermodel is symmetric in ±m, so P(i) = −11/125 and the verdict stand. Exact check in the script.

2. **ERROR (case page, short answer and section 4; F02 heading).** "An instantaneous part leaves one constant free" is false for the premise as defined (NIP excludes δ and its derivatives). K + aδ″ gives χ − aω² for real a. It is causal, has the same absorption on the real axis, and differs by a non-constant. So two constants, or more, can be free. δ′ is different: it shows up in absorption. Say "a δ(t) part leaves one constant free; derivatives of δ(t) need more subtractions". For passive media the claim of one constant is right.

3. **ERROR (case page, short answer).** "The absence of signals faster than light needs ... a response local in space" is false. The author's own drifting medium with v < c is not local, has characteristic speeds ±c and v, and carries nothing faster than c. A general kernel supported inside the light cone is expected to keep the bound too, but the run does not prove it. What the v > c witness shows is that some limit on spatial reach is needed and that locality is sufficient. The table row is correct only as "NEEDED among the listed premises". The premise to name is relativistic causality of the kernel (K = 0 for |x| > cτ); the front theorem for that class is unresolved in this run.

4. **ERROR (F01, after Theorem 1).** "With DEC and NIP, σ = 0: the upper half plane. This is the exact condition at large times." DEC (integrable kernel) is sufficient, not exact. K = τ (free carrier) and K → σ/ε₀ (conductor) are not integrable and give χ analytic in Im ω > 0; F02 uses both. The exact condition for an absolutely convergent transform in the whole upper half plane is ∫|K|e^{−στ} < ∞ for every σ > 0. Theorem 1 itself is correct. The plan asked for the exact condition, so state this one and say what DEC adds (boundedness and decay up to the real axis).

5. **GAP (F03, converse for a conductor; case page).** The relations with the dc term, read at ω ≠ 0 as written, do not imply cause before effect. K = (σ/2ε₀) sgn τ has χ = iσ/(ε₀ω) for ω ≠ 0 (principal value). It gives Re χ = 0 and Im χ = σ/(ε₀ω), so both conductor relations hold, and K = −σ/2ε₀ for τ < 0. The converse needs the extra statement that the pole is 1/(ω + i0), that is, the term πσ/ε₀ δ(ω) in Re χ. "The converse is applied to χ − iσ/(ε₀ω)" hides this choice. Also, the case page has no statement or row for the converse at all, which was the question of F03; only the history paragraph mentions an equivalence, "from memory".

6. **GAP (sum rule and passivity).** "REDUNDANT if x Im χ is absolutely integrable" trades one premise for another, so it is not a redundancy proof under the plan's rule. The extra condition is not needed. Under INR (with K, K′, K″ integrable) two integrations give χ = −(ω_p² + ∫K″e^{iωτ}dτ)/ω², hence x Im χ = −∫K″ sin(xτ)/x dτ and

   $$\int_0^X x\,\mathrm{Im}\,\chi\,dx=-\int_0^\infty K''(\tau)\,\mathrm{Si}(X\tau)\,d\tau\;\to\;-\frac\pi2\int_0^\infty K''=\frac\pi2\,\omega_p^2,$$

   by dominated convergence, since Si is bounded. So passivity is plainly REDUNDANT for the sum rule read as an improper integral. The case page should say so and drop the qualifier. It should also note that the sum rule uses cause before effect, decay and no instantaneous part.

7. **GAP (premise keys).** The case page says "LRS, LOC and CAN exist". In premises.json, LOC means "The field equations are local". R258 uses LOC for "the polarization at x depends on E at x only". These are different premises; the drifting medium has local field equations and fails only the second. Propose a new key. (LRS there is "to first order in the force", which fits.)

8. **GAP (F02, n subtractions).** "χ is then fixed by them up to a polynomial" refers to relations for h, which mix Re χ, Im χ and the unknown Taylor polynomial. It does not show that absorption fixes χ up to a polynomial. A short proof: let χ₁, χ₂ have the same Im on the axis and both grow slower than ωⁿ. Their difference is analytic above, real on the axis, so it reflects to an entire function of polynomial growth: a real polynomial of degree below n.

9. **GAP (case page, short answer, sufficiency).** The short answer lists what "the absence of signals faster than light needs" as cause before effect, locality and χ_∞ ≥ 0. The proof also uses linearity, constancy in time, no magnetism and a regular kernel. The table rightly marks these UNRESOLVED, but a reader of the answer alone takes three premises to be enough. Say "for a linear, time-independent, nonmagnetic medium with a regular kernel". The same holds for the sum rule ("needs inertia").

10. **GAP (F05, experiment).** Two statements go beyond the source as I read it (PDF text). (a) "a condition on the probe, met here": the authors argue that it holds approximately (harmonics three to four times wider than the resonances, similar shapes). (b) "a regime where the predicted violation was too small to be seen": the paper does not predict a small violation; it argues from the probe condition that none is expected, and its simulation also shows agreement. Also "It separates causal physics from relations for the measured ratio" is too strong: no violating case was measured, so the experiment does not separate the two. The quoted agreement, the 0.25 TW/cm² example, the intensities and delays, and the word "perfect" match the source. I did not retrieve the Stenner abstract text; the Nimtz summary matches a search result. The Baranov sentence matches the PDF.

11. **GAP (F03, CAU witness for the front).** The witness is only "to first order in α", and an acausal medium has no initial-value solution from the large-s contour. Close it: |χ| ≤ α < 1 on the real axis, so the real-axis Fourier solution is analytic in α; its derivative at α = 0 is nonzero ahead of the light front, so the solution is nonzero there for small α. The same remark completes the drift witness.

12. **WORDING (case table).** "causality", "passive medium" and "no growth at high frequency" are not clear results or premises. Name the result (for example "unsubtracted relations for a passive medium"), and say "no growth along rays", since lines make χ unbounded near the axis. For "REDUNDANT (stable gain)", "(weak gain)" the proof is that the theorem never uses the premise; the example only shows that the dropped case is not empty. Say that.

13. **WORDING (case page, readability).** The "two-sentence answer" is two very long sentences with "susceptibility", "instantaneous susceptibility", "σ/ε₀ω" and "analytic index" undefined. A reader from outside cannot follow it. Cut it to the main statement and move exceptions below.

14. **WORDING (smaller).** (a) "Inertia gives χ_∞ = 0 and front speed c": the theorem gives an upper bound only. (b) The positivity step in F01 also needs a real kernel (REA). (c) Pointwise relations need regularity at the point (Hölder), which the case page omits. (d) "relations at fixed k for 1/ε" is the longitudinal case.

15. **WORDING (case page).** "Internal review by a separate worker is recorded in the run." RUN-001.md records none yet. Update it with the adjudication.

## 3. Verdict table

"Holds" means the witness keeps every other listed premise, or the proof is complete.

| row on the case page | author | reviewer | note |
|---|---|---|---|
| relations / linear | NEEDED | holds | p = (h∗f)³, D has a pole at i |
| one-probe ratio / constant in time | NEEDED | holds | fix sign in X (1); countermodel unaffected |
| instant or harmonic / constant in time | REDUNDANT | holds | harmonics need periodicity and an integrable bound |
| relations / cause before effect | NEEDED | holds | |
| relations / dies away | NEEDED | holds | inverted oscillator; exact condition wording (4) |
| unsubtracted / no instantaneous part | NEEDED | holds | |
| x > 0 forms / real response | NEEDED | holds | |
| Im from Re / no dc conductivity | NEEDED | holds | |
| Re from Im / no dc conductivity | REDUNDANT | holds | |
| fixed k / locality | REDUNDANT | holds | needs ∫∫\|K\| finite, as stated in F04 |
| relations / passivity | REDUNDANT | holds | proof is Theorems 1 and 3 |
| relations / equilibrium | REDUNDANT | holds | not used |
| causality / linearity | NEEDED | holds | |
| causality / passivity | NEEDED | holds | |
| causality / quiet past | NEEDED | holds | |
| causality / constant in time | REDUNDANT | holds | |
| passive / causality separate | REDUNDANT | holds | |
| passive / no growth | REDUNDANT | holds, imported | reword (12) |
| passive / no instantaneous part | NEEDED | holds | name the result (12) |
| n / ε zero-free | NEEDED | holds | simple zero at i; material stable and decaying |
| n / passivity | REDUNDANT | holds | by the theorem, not by one example |
| n / no growing waves | REDUNDANT | holds | Routh column rechecked |
| front / cause before effect | NEEDED | holds after (11) | |
| front / locality | NEEDED | witness holds; premise too strong | (3) |
| front / χ_∞ ≥ 0 | NEEDED | holds | |
| front / analytic n, stability, passivity | REDUNDANT | holds | only large Im ω is used |
| front / linearity, time, magnetism, regularity | UNRESOLVED | agree | |
| sum rule / inertia | NEEDED | holds | |
| sum rule / passivity | REDUNDANT if integrable | REDUNDANT, no condition | (6) |
| converse (missing row) | PROVEN in F03 | holds for square integrable χ; conductor case needs i0 | (5) |

The front theorem was rechecked: the bound on ω(n − √ε_∞), the uniform bound on ∫|f̃| and the limit s → ∞ are right. Theorem 2 (passivity gives causality) and Theorem 3 (arc average) are right.

**Weakest step:** the reading of the converse and of the premises in the case page. The relations at ω ≠ 0 do not see the kernel's static part (5), and the short answer states premises for the front that are neither necessary (3) nor shown sufficient (9).

**Outcome:** CONDITIONAL is right. Fix findings 1 to 4 before the case page is used.

## Second round (2026-12-24)

The author applied the first-round findings, added a series argument and wrote P147. This round read the revised notes, the case page, the paper, its final page and registry. `experiments/R258/check.py` passes. The script has new checks.

### The new series argument (nonlocal kernels inside the light cone)

**It holds. The row stays REDUNDANT for that class.**

- Sign and form. (∂ₓ² − c⁻²∂ₜ²)G = δ gives G = −(c/2)θ(ct − |x|). With K = ∂_τK = 0 at τ = 0 and zero fields in the past, ∂ₜ²(K∗∗E) = (∂_τ²K)∗∗E. So E = E₀ + c⁻²H∗∗E with H = G∗∗∂_τ²K.
- Convergence. H lives in |x| ≤ ct, and ∫|H|dx ≤ c²C∫₀ᵗ(t−s)e^{σs}ds, bounded by some M on [0,T]. The n-th term is at most (Mt/c²)ⁿ sup|E₀|/n!. The series converges on every finite interval. The same estimate on the backward cone gives uniqueness among locally bounded solutions.
- Support. E₀ lives in the causal future of the source. Cones add: |x₁| ≤ ct₁ and |x₂| ≤ ct₂ give |x₁+x₂| ≤ c(t₁+t₂). So every term, and the sum, stays in that future.
- The class is not empty and not local, for example (c²τ² − x²)³e^{−τ} inside the cone.

Its scope is an unbounded homogeneous medium with an external source of compact support. The local front theorem is for a half space driven at its face. The two are different problems, and the notes should not be read as one half-space theorem for nonlocal media.

### Other items checked

- **Front theorem and witnesses.** The CAU witness is now exact: |ωχ| ≤ α bounds the exponent, and ∂E/∂α = −(x/2c)∂ₜg is nonzero ahead of the front. The drift witness is fine. See R1 for the premise list.
- **Conductor converse.** Right. With the pole 1/(ω + i0) removed, a square integrable remainder that obeys the relations has a causal kernel, and (σ/ε₀)θ is causal. The sgn kernel is the right witness for the need of the statement.
- **Sum rule.** The proof without passivity is right. The new witnesses are right: the advanced tail changes the integral by bπ/2, the grown kernel gives 0 for the continued χ, and δ′ makes it diverge.
- **Exact large-time condition.** Right.
- **Experiment text.** Now matches the source.

### First-round findings

| # | status |
|---|---|
| 1 | resolved |
| 2 | resolved on the case page and in F02; F05.md, alternative 1, still says "Instantaneous part: relations up to one constant" |
| 3 | resolved; the new premise needs R1 |
| 4 | resolved |
| 5 | resolved |
| 6 | resolved |
| 7 | resolved |
| 8 | resolved |
| 9 | resolved on the case page; the paper abstract has a new omission (R2) |
| 10 | resolved |
| 11 | resolved |
| 12 | resolved |
| 13 | much better; see R3 |
| 14 | resolved, except that F03 still says "with front speed c" for the gain medium (a bound) |
| 15 | resolved |

### Remaining items

- **R1. ERROR (front rows: case page, paper F03 and table).** CNE, "K(x,τ) = 0 for |x| > cτ", already contains cause before effect: for τ < 0 every x has |x| > cτ. So as written CAU is implied by CNE, and the advanced-kernel witness drops both. It does not keep "all other listed premises". Fix: state CNE as "for τ ≥ 0, K = 0 for |x| > cτ". The advanced local kernel then keeps CNE, and both NEEDED verdicts hold.
- **R2. ERROR (paper abstract; README).** (a) The front sentence lists "linear, time-independent, local, nonmagnetic ... regular kernel and non-negative instantaneous susceptibility" and omits cause before effect, which the table marks NEEDED. (b) "Passivity with a quiet remote past implies causality" omits linearity, also NEEDED (the gain chosen by the whole signal). Add both words. The README has the same two sentences.
- **R3. GAP (case page, short answer).** The main statement is about the susceptibility but calls its real part "the slowing part", which an outsider reads as the refractive index. For the index the statement is false without the zero-free condition, and the third bullet then reads as a contradiction. Name it "the in-step part of the material's reaction" (and the other "the energy-taking part"). The main statement also excludes conductors through "dies away"; say that getting the in-step part from absorption still works for a conductor. The converse bullet should say that the link does imply cause before effect (for square integrable response, given that treatment).
- **R4. GAP (paper, "Locality is sufficient").** E₀ is not defined, ∗ changes meaning to a space-time convolution, and the setting (unbounded medium, source of compact support) is not stated. The preceding theorem is for a half space. One sentence fixes this.
- **R5. WORDING (stale text).** The paper says the series argument "has not been reviewed"; RUN-001 says the same and calls it the weakest step; RUN-001 also says P147 is not written. The case row may keep "added after review" or cite this round.
- **R6. WORDING (paper).** The phase formula for Ω = 2ω uses b without giving the kernel (1 + b cos Ωt)K₀. The sum-rule paragraph should name cause before effect and "no derivative of δ" as premises, and say "continued χ" for K = sinh τ. The headings on the final page for relations and front omit "linear" (and the front one "constant in time").
- **R7. WORDING (case page).** The arc-average condition is exact for χ analytic above, bounded and continuous to the axis; say so. "For square integrable χ − χ_∞ the relations are equivalent ... (for a conductor, with the line)" should say "with the dc pole removed".
- **R8. Optional.** (a) "Sum rule, real response: UNRESOLVED" can be NEEDED. K = ib τ²e^{−τ} keeps K(0⁺) = K′(0⁺) = 0 and changes ∫₀^∞x Im χ dx by −b. (b) The sum-rule proof uses only K′ and K″ integrable, not K. Saying so covers the conductor, which F02.py already tests with a Drude example outside the stated premises.

### Outcome

CONDITIONAL is right. The mathematics added since round one is correct. R1 and R2 are short corrections that should be made before release.

**Weakest step now:** the premise bookkeeping of the front result (R1), then the imported representation of passive media.
