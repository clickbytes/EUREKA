# R300 · independent review (field D2)

2026-12-24. Reviewer: separate worker. [Plan](PLAN.md) · [Notes](NOTES.md) · [Cards](../../translation/D2.json) · [Check](check.py).

**Independence.** The five responses were derived from the brief and the plan before `D2.json` and `NOTES.md` were opened. The task text had already named the weak points (adiabatic Kepler, redshift sign, double counting, F r², E9/E9b), so this is not a blind derivation. `check.py` prints `PASS R300`.

## Own derivation, compared

| Card | Quantity | (v, Λ, M) | Author |
|---|---|---|---|
| F01 | F r² = G m1 m2 | (2fp, 2−2fp, −2) | same |
| F02 | GM/r, r in Bohr radii | (1+fp, 1−fp, −2) | same |
| F03 | θ; delay in ticks | (1+fp, 1−fp, −2) | same |
| F04 | a/a_B at fixed J | (1−3fp, −3+3fp, 2) | same |
| F04 | ωT at fixed J | (1−5fp, −5+5fp, 4) | same |
| F05 | ωt of fall | (−(1+fp)/2, −(1−fp)/2, 1) | same |
| F05 | η at fixed β | (1−fA−fB, −(1−fA−fB), 0) | same |

All sum rules hold.

## Findings

**OK · Adiabatic Kepler.** The invariant is the relative angular momentum μ r² Ω with the reduced mass. Both bodies and G M_tot enter r = J²/(G μ² M_tot). Both bodies are nucleon matter with one fp, so the mass ratio is constant and the centre of mass stays at rest. Rods (−1,0,0) and ticks (1,0,0) are applied correctly. The row (ωT)²/(r/a_B)³ = 4π²/(G M_tot m_e) is the content of the third law and does not depend on the choice of J. It alone gives RESPONDS.

**OK · F r² as a response.** In ħ = c = 1, F r²/(ħc) is a pure number. Its reference is ħc and no length unit is needed. It is legitimate with α, Yukawas, fp, N1 and N2 held. It assumes the exponent 2.

**OK · Redshift sign.** m(U) = m0(1+sU) with U > 0 toward the source gives fall with (1−s)∇U (L12, S3) and z = (1−s)U. So α_k = −(s_u + K_k β) is consistent with S3 and L12. z_opt − z_Cs = (1−fp+kg)βU is correct.

**ERROR 1 · F03 status.** θ and the delay in ticks move under the held list, (1+fp, 1−fp, −2). The status precedence then gives RESPONDS. REWRITTEN contradicts it, and the note says so itself. Fix: `"status": "RESPONDS"`. Keep E8 and E8c in `why`: they restate the γ law. In NOTES F03 and RUN-001 change the status and delete the sentence "The status is REWRITTEN although θ also moves...".

**ERROR 2 · F05 status.** The fall time in ticks moves with the scales, and η moves at fixed β ≠ 0. The precedence gives RESPONDS. Fix: `"status": "RESPONDS"` with S3 and L12 kept in `why`; same change in NOTES F05 and RUN-001. Add to the card: "The fall-time response is the strength of gravity (F01), not new content. At β = 0, which all quoted bounds allow, η = 0 and its response is not defined."

**GAP 3 · F02 reference for α_k.** α_k is defined against a U that the card does not name. U = GM_s/r is measured by the fall of some body, which itself falls with (1 − s_u − f_B β). Against that measured potential the universal part drops out: α_k = −(K_k − f_B)β. As written, `z_k=(1+α_k)ΔU` with α_k containing s_u suggests that a universal variation gives a redshift anomaly, against E2 and against the F03 identity θb/(zR) = 4(1−f). Fix in `objective`: "For clocks of kind k, against the potential U_B read from the fall of a body B: z_k = (1 + α_k) U_B, α_k = −(K_k − f_B)β to first order. z_j − z_k = −(K_j − K_k)βU." In NOTES F02 step 4 add: "U here is the metric part N = 1 − U. It is not the potential read by free fall. s_u is not an anomaly." Add `s_u` to `held`.

**GAP 4 · F03 identity condition.** θb/(zR) = 4(1−f) holds only for β = 0, or for z read by clocks that scale like the matter that measures GM. Otherwise it is 4(1−f)/(1+α_k). Fix: add this to `objective` or `held`.

**GAP 5 · Held radius (F02, F03, F05 fall time).** A radius that is a fixed number of Bohr radii holds for a solid body with weak self-gravity. The radius of a star (the Sun in the Cassini bound) is set by gravity against pressure and need not follow a_B under a drift. Fix, in Limits of F02, F03, F05: "These responses compare configurations with fixed N and fixed size in rods. They are not the drift law of a self-gravitating body; F04 does use a drift law for its orbit."

**GAP 6 · Double counting of free fall and redshift.** D2-02 and D2-05 share one parameter β. S3 says so: "Clocks and free fall test the same number." They are not two independent tests. Also z, θ and ωΔt are one number (U in rods), and the F05 fall time equals the F04 fixed-radius row up to sign and halves. Fix: add to Observations "D2-02 anomaly and D2-05 η are two readings of one β. With the same β, |z_j − z_k| ≤ |K_j − K_k| × 2.5·10⁻¹² × U (N2, quoted from STO)."

**WORDING 7 · E9 and E9b.** Opened: theory.md, rows E9 and E9b, the reach bullet, and correspondence.md rows for E9. None states a condition on v/Λ. But "they need v/Λ constant" is too strong, and the note's "for one species with fixed masses" is not what E9 says (E9 is a static perfect fluid). If the fluid is one species, or all its masses scale alike, the dependence is a metric for that matter (E2), and the balance holds with N the rate read by clocks that scale like the fluid. A clock of another kind reads an extra factor (v/Λ)^(K_k − f). A mixture with different f has no single such N. Fix the last Observation to: "E9 and E9b state no condition on v/Λ. They hold as written when v/Λ is constant. Otherwise d ln N = −dP/(ε+P) is the rate of clocks that scale like the fluid's mass, one common scaling assumed; other clock kinds read an additional (v/Λ)^(K_k−f), and a mixture with different f is not covered. Scope note for the author of STO; not a proved contradiction." This is a reviewer argument from E2, not a full derivation.

**WORDING 8 · F04 held list.** Eccentricity is not held by hand. It follows from the conserved J and the adiabatic radial action. Fix `held`: "... angular momentum J and radial action (so the eccentricity is constant) ...". The eccentricity assert in `check.py` is an algebraic identity and does not test invariance.

Not checked: the L8 against L12 sign remark in Observations, the measured bounds beyond the STO text.

## Final status and silent_on

| Card | Status | `silent_on` |
|---|---|---|
| D2-01 | RESPONDS | STO gives no premise for the exponent 2, flux conservation in three dimensions, or the value of G. |
| D2-02 | RESPONDS | STO gives no premise for the field equation that fixes U = GM/r. |
| D2-03 | RESPONDS | STO gives no premise for the source law GM/b or for the general-relativistic form of the non-universal part of the metric; E8 takes both as input. |
| D2-04 | RESPONDS | STO gives no premise for the inverse-square force or for orbital dynamics; L12 takes the Newtonian force as input. |
| D2-05 | RESPONDS | STO gives no premise for universal free fall itself (β = 0, m_g = m_i) or for the source law; S3 and L12 state the departure. |

The field `silent_on` is missing from all five cards. Add the texts above.

## Verdicts

| Card | Pass 1 | Pass 2 |
|---|---|---|
| D2-01 | accept after silent_on | accept |
| D2-02 | accept after fix 3 and silent_on | accept after fixes 3, 5, 6 |
| D2-03 | accept after fix 1 and silent_on | accept after fixes 4, 5 |
| D2-04 | accept after silent_on | accept after fix 8 |
| D2-05 | accept after fix 2 and silent_on | accept after fixes 2, 5, 6 |

**Weakest step.** The held sizes in F02 and F03 (fix 5), which decide all their exponents.
